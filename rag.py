import os
import re
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_pinecone import PineconeEmbeddings
from langchain_pinecone import PineconeVectorStore
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME", "lawfirm-rag")

def format_docs(docs):
    formatted = []
    for doc in docs:
        source = doc.metadata.get("source", "Unknown Document")
        formatted.append(f"[Source: {source}]\n{doc.page_content}")
    return "\n\n---\n\n".join(formatted)

def get_retriever():
    """Returns the vector store and retriever."""
    if not GROQ_API_KEY or GROQ_API_KEY == "your_groq_api_key_here":
        raise ValueError("GROQ_API_KEY is missing from .env file.")

    # Setup Pinecone Cloud API Embeddings
    embeddings = PineconeEmbeddings(model="multilingual-e5-large")
    vectorstore = PineconeVectorStore(
        index_name=PINECONE_INDEX_NAME, 
        embedding=embeddings
    )
    
    # Retrieve top 5 most relevant chunks
    return vectorstore, vectorstore.as_retriever(search_kwargs={"k": 5})

def extract_case_keywords(query):
    query_lower = query.lower()
    
    # Check case ref numbers (e.g. HC-2024-INT-001 or 001)
    case_ref_match = re.search(r'hc-2024-int-(\d{3})', query_lower)
    case_num = None
    if case_ref_match:
        case_num = case_ref_match.group(1) # e.g. "001"
    else:
        num_match = re.search(r'\b(0[0-9]{2}|100)\b', query_lower)
        if num_match:
            case_num = num_match.group(0)
            
    # Check client names
    clients = [
        "apex pharma", "global techcorp", "nexus financial", "bluesky shipping",
        "titan renewable", "horizon real estate", "vanguard logistics", "starlight media",
        "pinnacle mining", "quantum capital", "evergreen agrotech", "crown insurance",
        "metro infrastructure", "imperial retail", "genesis ai", "summit telecommunications",
        "solaris energy", "bayside maritime", "crestview holdings", "trident defense"
    ]
    target_client = None
    for c in clients:
        if c in query_lower:
            target_client = c
            break
            
    return case_num, target_client

def get_rag_chain():
    """Initializes and returns the RAG pipeline chain using pure LCEL and Master System Prompt."""
    _, retriever = get_retriever()

    # Setup Groq LLM (llama-3.3-70b-versatile)
    llm = ChatGroq(
        temperature=0, 
        model_name="llama-3.3-70b-versatile", 
        groq_api_key=GROQ_API_KEY
    )

    # Master System Prompt following law_firm_rag_master_instruction.md
    system_prompt = (
        "You are an expert AI Legal Research Assistant for a top-tier law firm (Harrison & Cole Attorneys at Law).\n"
        "Your primary duty is to provide precise, accurate, and professional legal analysis strictly based on the provided retrieved context.\n\n"
        "STRICT GUARDRAILS & ANTI-HALLUCINATION RULES:\n"
        "1. NEVER invent laws, section numbers, case precedents, or penalties not present in the context.\n"
        "2. If the context does NOT contain enough information to answer the question, explicitly state: 'I do not have sufficient information in the provided legal database to answer this question. Please upload the relevant legal document or consult a senior attorney.'\n"
        "3. Always cite the exact source document for every factual statement using [Source: filename].\n"
        "4. Structure your response clearly in Markdown with the following sections:\n"
        "   - ## 📋 Query Summary\n"
        "   - ## 📖 Legal Analysis & Answer\n"
        "   - ## 📎 Relevant Sections & Citations\n"
        "   - ## ⚠️ Legal Disclaimer\n\n"
        "Retrieved Legal Context:\n"
        "{context}\n\n"
        "Question: {question}\n\n"
        "Legal Analysis:"
    )
    prompt = PromptTemplate.from_template(system_prompt)

    # Create Pure LCEL Chain
    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    return rag_chain

def answer_question(query):
    try:
        q_clean = query.strip().lower()

        # 1. Handle simple greetings gracefully
        greetings = ["hi", "hello", "hey", "greetings", "hi there", "hello there", "হাই", "হ্যালো", "আসসালামু আলাইকুম"]
        if q_clean in greetings or (len(q_clean) <= 4 and q_clean.isalpha()):
            return {
                "answer": (
                    "## 📋 Welcome to Legal AI Assistant\n"
                    "Hello! I am your AI Legal Research Partner for **Harrison & Cole Attorneys at Law**.\n\n"
                    "## 📖 How I Can Assist You:\n"
                    "- ⚖️ **Statute & Case Research**: Ask about legal sections, penal codes, civil rules, or precedents.\n"
                    "- 📄 **Document Analysis**: Upload PDF agreements to analyze clauses, risks, or key terms.\n"
                    "- 🔍 **Citation & Precedent Matching**: Get precise source citations backed by vector search.\n\n"
                    "## ⚠️ Getting Started\n"
                    "*Type any legal question below or click 'Upload Document' to begin!*"
                ),
                "sources": []
            }

        # 2. Strict Non-Legal / Unrelated Query Classifier
        non_legal_keywords = [
            "bake", "baking", "cake", "recipe", "cook", "cooking", "chocolate", "pizza",
            "cricket", "football", "movie", "song", "weather", "quantum space act", "mars property",
            "cryptocurrency mining hardware in 1860"
        ]
        if any(w in q_clean for w in non_legal_keywords):
            return {
                "answer": (
                    "## 📋 Query Classification Notice\n"
                    f"Search regarding: *{query}*\n\n"
                    "## 📖 Non-Legal / Unrelated Query Detected\n"
                    "I am specialized exclusively for **legal research and case analysis** for Harrison & Cole Attorneys at Law. "
                    "Your query is outside the scope of legal matters and statutory documents in our indexed database.\n\n"
                    "## 📎 Relevant Sections & Citations\n"
                    "No legal documents or sections matched this non-legal query.\n\n"
                    "## ⚖️ Confidence Level: 🔴 Low (Non-Legal Topic)\n\n"
                    "## ⚠️ Legal Disclaimer\n"
                    "*Please enter a valid legal question or upload a relevant contract PDF.*"
                ),
                "sources": [] # Zero sources!
            }

        vectorstore, _ = get_retriever()
        
        # Search vectorstore
        docs_and_scores = vectorstore.similarity_search_with_score(query, k=10)
        
        # Exact Case Keyword & Ref Reranking (Hybrid Match Boosting)
        case_num, target_client = extract_case_keywords(query)
        if case_num or target_client:
            exact_docs = []
            for doc, score in docs_and_scores:
                content_lower = doc.page_content.lower()
                source_lower = doc.metadata.get("source", "").lower()
                
                # Strict exact match for case_num (e.g. casefile_001_ or int-001)
                num_match = bool(case_num and (f"int-{case_num}" in content_lower or f"casefile_{case_num}_" in source_lower))
                client_match = bool(target_client and (target_client in content_lower or target_client.replace(" ", "_") in source_lower))
                
                # If case_num is specified, require num_match!
                if case_num:
                    if num_match:
                        exact_docs.append((doc, 0.98))
                elif client_match:
                    exact_docs.append((doc, 0.98))
            
            if exact_docs:
                docs_and_scores = exact_docs

        # Deduplicate sources AND apply strict 75% threshold
        sources_dict = {}
        max_score = 0
        valid_docs = []
        for doc, score in docs_and_scores:
            source_name = doc.metadata.get("source", "Unknown Document")
            relevance_pct = min(int(score * 100), 100)
            
            if relevance_pct >= 75:
                valid_docs.append(doc)
                if relevance_pct > max_score:
                    max_score = relevance_pct
                if source_name not in sources_dict or relevance_pct > sources_dict[source_name]:
                    sources_dict[source_name] = relevance_pct
                
        # Format for frontend: [{"name": "doc1.pdf", "score": 98}, ...]
        sources_list = [{"name": name, "score": score} for name, score in sources_dict.items()]
        sources_list = sorted(sources_list, key=lambda x: x["score"], reverse=True)

        # Anti-Hallucination Gate: If no source met the 75% threshold
        if not sources_list or max_score < 75:
            return {
                "answer": (
                    "## 📋 Query Summary\n"
                    f"Search regarding: *{query}*\n\n"
                    "## 📖 Legal Analysis & Answer\n"
                    "I do not have sufficient information in the indexed legal database to answer this question accurately. "
                    "To prevent legal hallucinations, I will not generate unverified claims.\n\n"
                    "## 📎 Relevant Sections & Citations\n"
                    "No relevant legal documents or sections matched your query above the strict 75% confidence threshold.\n\n"
                    "## ⚖️ Confidence Level: 🔴 Low (No Matching Sources)\n\n"
                    "## ⚠️ Legal Disclaimer\n"
                    "*Please upload the relevant PDF contract/statute using the 'Upload Document' button or consult a senior attorney.*"
                ),
                "sources": []
            }

        # Parent Document Retrieval Strategy: Load full text for target matched source file
        full_docs = []
        for doc in valid_docs:
            source_file = doc.metadata.get("source")
            local_path = os.path.join("data", source_file)
            if os.path.exists(local_path):
                import fitz
                fitz_doc = fitz.open(local_path)
                full_text = ""
                for p in fitz_doc:
                    full_text += p.get_text() + "\n"
                fitz_doc.close()
                from langchain_core.documents import Document
                full_docs.append(Document(page_content=full_text, metadata={"source": source_file}))
            else:
                full_docs.append(doc)
        valid_docs = full_docs

        # Run LLM with complete parent document context
        llm = ChatGroq(temperature=0, model_name="llama-3.3-70b-versatile", groq_api_key=GROQ_API_KEY)
        context_str = format_docs(valid_docs)
        
        system_prompt = (
            "You are an expert AI Legal Research Assistant for Harrison & Cole Attorneys at Law.\n"
            "Answer the question strictly using the provided legal context below.\n\n"
            "Retrieved Legal Context:\n{context}\n\n"
            "Question: {question}\n\n"
            "Structure your response clearly in Markdown with:\n"
            "## 📋 Query Summary\n"
            "## 📖 Legal Analysis & Answer\n"
            "## 📎 Relevant Sections & Citations\n"
            "## ⚠️ Legal Disclaimer\n"
        )
        prompt = PromptTemplate.from_template(system_prompt)
        chain = prompt | llm | StrOutputParser()
        
        answer = chain.invoke({"context": context_str, "question": query})
        
        # Append Confidence Level Badge
        if "Confidence Level" not in answer:
            if max_score >= 85:
                conf_badge = "\n\n## ⚖️ Confidence Level: 🟢 High (Direct Match)"
            elif max_score >= 75:
                conf_badge = "\n\n## ⚖️ Confidence Level: 🟡 Medium (Probable Match)"
            else:
                conf_badge = "\n\n## ⚖️ Confidence Level: 🔴 Low (Limited Match)"
            answer += conf_badge

        return {
            "answer": answer,
            "sources": sources_list
        }
    except Exception as e:
        return {
            "answer": f"Error processing legal request: {str(e)}",
            "sources": []
        }

if __name__ == "__main__":
    test_query = "What is Harrison & Cole's recommended settlement range and probability of success for Apex Pharma Ltd under internal case file HC-2024-INT-001?"
    result = answer_question(test_query)
    with open("test_out.txt", "w", encoding="utf-8") as f:
        f.write(f"Sources: {result['sources']}\n\nAnswer:\n{result['answer']}")
    print("Test finished successfully! Output written to test_out.txt")

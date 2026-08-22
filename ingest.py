import os
import glob
import fitz  # PyMuPDF
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_pinecone import PineconeEmbeddings
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone, ServerlessSpec

# Load environment variables
load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME", "lawfirm-rag")

def extract_text_from_pdf(pdf_path):
    text = ""
    doc = fitz.open(pdf_path)
    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        text += f"\n--- Page {page_num + 1} ---\n"
        text += page.get_text()
    return text

def process_pdf(pdf_path):
    if not PINECONE_API_KEY or PINECONE_API_KEY == "your_pinecone_api_key_here":
        raise ValueError("PINECONE_API_KEY not set")

    print(f"Processing single PDF: {pdf_path}")
    text = extract_text_from_pdf(pdf_path)
    
    from langchain_core.documents import Document
    doc = Document(page_content=text, metadata={"source": os.path.basename(pdf_path)})
    
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents([doc])
    
    embeddings = PineconeEmbeddings(model="multilingual-e5-large")
    
    # Push to Pinecone directly
    PineconeVectorStore.from_documents(
        documents=chunks,
        embedding=embeddings,
        index_name=PINECONE_INDEX_NAME
    )
    print(f"Successfully processed and ingested {len(chunks)} chunks.")

def main():
    if not PINECONE_API_KEY or PINECONE_API_KEY == "your_pinecone_api_key_here":
        print("Error: PINECONE_API_KEY not set in .env file.")
        return

    data_dir = "data"
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        print(f"Created '{data_dir}' folder.")
        return

    pdf_files = glob.glob(os.path.join(data_dir, "*.pdf"))
    if not pdf_files:
        print(f"No PDF files found in '{data_dir}' folder.")
        return

    print(f"Parsing {len(pdf_files)} PDF files...")
    documents = []
    for idx, pdf_file in enumerate(pdf_files, 1):
        if idx % 20 == 0 or idx == len(pdf_files):
            print(f"Parsing [{idx}/{len(pdf_files)}]: {os.path.basename(pdf_file)}")
        text = extract_text_from_pdf(pdf_file)
        
        from langchain_core.documents import Document
        doc = Document(page_content=text, metadata={"source": os.path.basename(pdf_file)})
        documents.append(doc)

    # Chunking
    print("Chunking documents...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(documents)
    print(f"Total chunks created: {len(chunks)}")

    # Embeddings & Pinecone
    print("Loading Pinecone Cloud Embeddings API...")
    embeddings = PineconeEmbeddings(model="multilingual-e5-large")

    print("Connecting to Pinecone...")
    pc = Pinecone(api_key=PINECONE_API_KEY)
    
    existing_indexes = [index_info["name"] for index_info in pc.list_indexes()]
    if PINECONE_INDEX_NAME not in existing_indexes:
        print(f"Creating Pinecone index '{PINECONE_INDEX_NAME}' with dim 1024...")
        pc.create_index(
            name=PINECONE_INDEX_NAME,
            dimension=1024,
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1")
        )

    # Batch upload chunks in batches of 50 chunks for stability
    batch_size = 50
    print(f"Pushing {len(chunks)} chunks to Pinecone in batches of {batch_size}...")
    for i in range(0, len(chunks), batch_size):
        batch = chunks[i:i + batch_size]
        print(f"Ingesting batch {i//batch_size + 1}/{(len(chunks) + batch_size - 1)//batch_size} ({len(batch)} chunks)...")
        PineconeVectorStore.from_documents(
            documents=batch,
            embedding=embeddings,
            index_name=PINECONE_INDEX_NAME
        )

    print("SUCCESS: Data ingestion of 100 internal law firm case files completed.")

if __name__ == "__main__":
    main()

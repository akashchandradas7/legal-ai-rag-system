import os
import glob
import json
import time
import fitz  # PyMuPDF
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_pinecone import PineconeEmbeddings
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone, ServerlessSpec
from langchain_core.documents import Document

# Load environment variables
load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME", "lawfirm-rag")
TRACKER_FILE = "processed_files.json"

def load_processed_files():
    if os.path.exists(TRACKER_FILE):
        with open(TRACKER_FILE, "r") as f:
            return json.load(f)
    return []

def save_processed_file(filename):
    processed = load_processed_files()
    if filename not in processed:
        processed.append(filename)
        with open(TRACKER_FILE, "w") as f:
            json.dump(processed, f)

def extract_text_from_pdf(pdf_path):
    text = ""
    try:
        doc = fitz.open(pdf_path)
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            text += f"\n--- Page {page_num + 1} ---\n"
            text += page.get_text()
    except Exception as e:
        print(f"Error reading {pdf_path}: {e}")
    return text

def main():
    if not PINECONE_API_KEY or PINECONE_API_KEY == "your_pinecone_api_key_here":
        print("Error: PINECONE_API_KEY not set in .env file.")
        return

    data_dir = "data_bulk"
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        print(f"Created '{data_dir}' folder. Please place your 2-5GB PDF files here.")
        return

    pdf_files = glob.glob(os.path.join(data_dir, "*.pdf"))
    if not pdf_files:
        print(f"No PDF files found in '{data_dir}'.")
        return

    processed_files = load_processed_files()
    pending_files = [f for f in pdf_files if os.path.basename(f) not in processed_files]

    if not pending_files:
        print("All files in the directory have already been processed.")
        return

    print(f"Found {len(pending_files)} new files to process.")

    # Initialize Pinecone
    print("Connecting to Pinecone...")
    pc = Pinecone(api_key=PINECONE_API_KEY)
    existing_indexes = [index_info["name"] for index_info in pc.list_indexes()]
    if PINECONE_INDEX_NAME not in existing_indexes:
        print(f"Creating Pinecone index '{PINECONE_INDEX_NAME}'...")
        pc.create_index(
            name=PINECONE_INDEX_NAME,
            dimension=1024,
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1")
        )

    print("Loading Embeddings API...")
    embeddings = PineconeEmbeddings(model="multilingual-e5-large")
    
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)

    # Process file by file to save memory and handle crashes
    for pdf_file in pending_files:
        filename = os.path.basename(pdf_file)
        print(f"\nProcessing: {filename}")
        
        text = extract_text_from_pdf(pdf_file)
        if not text.strip():
            print(f"Skipping empty or unreadable file: {filename}")
            save_processed_file(filename)
            continue
            
        doc = Document(page_content=text, metadata={"source": filename})
        chunks = text_splitter.split_documents([doc])
        print(f"Created {len(chunks)} chunks for {filename}.")
        
        # Batch upload to avoid rate limits
        batch_size = 50
        for i in range(0, len(chunks), batch_size):
            batch = chunks[i:i + batch_size]
            try:
                PineconeVectorStore.from_documents(
                    documents=batch,
                    embedding=embeddings,
                    index_name=PINECONE_INDEX_NAME
                )
                print(f"Uploaded batch {i//batch_size + 1} ({len(batch)} chunks)")
                time.sleep(2) # Prevent API Rate Limit
            except Exception as e:
                print(f"Failed to upload batch. Error: {e}")
                print("Exiting to prevent data corruption. Restart the script to resume.")
                return
                
        # Mark as completed
        save_processed_file(filename)
        print(f"Successfully completed and tracked: {filename}")

    print("\nBulk ingestion finished successfully.")

if __name__ == "__main__":
    main()

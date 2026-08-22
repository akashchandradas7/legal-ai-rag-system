import os
import shutil
from fastapi import FastAPI, Request, File, UploadFile
from fastapi.responses import JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from rag import answer_question
from ingest import process_pdf
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="LawFirm AI API")

# Setup CORS for local React development & Vercel
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Determine writable directory for uploads (Vercel uses /tmp)
IS_VERCEL = bool(os.environ.get("VERCEL"))
DATA_DIR = "/tmp/data" if IS_VERCEL else "data"

class ChatRequest(BaseModel):
    query: str

@app.post("/api/chat")
async def chat_endpoint(req: ChatRequest):
    try:
        response = answer_question(req.query)
        return {
            "answer": response.get("answer", "No answer found."),
            "sources": response.get("sources", [])
        }
    except Exception as e:
        return JSONResponse(
            status_code=500, 
            content={"answer": f"Error processing legal query: {str(e)}", "sources": []}
        )

@app.post("/api/upload")
async def upload_document(file: UploadFile = File(...)):
    try:
        os.makedirs(DATA_DIR, exist_ok=True)
        file_location = os.path.join(DATA_DIR, file.filename)
        
        with open(file_location, "wb+") as file_object:
            shutil.copyfileobj(file.file, file_object)
        
        # Process and ingest the PDF into Pinecone Vector DB
        process_pdf(file_location)
        
        return {"message": f"{file.filename} uploaded and ingested successfully.", "success": True}
    except Exception as e:
        return JSONResponse(
            status_code=500, 
            content={"error": f"Upload failed: {str(e)}", "success": False}
        )

@app.get("/api/documents")
async def list_documents():
    try:
        files = []
        seen = set()

        # Check both local data/ directory and writable DATA_DIR
        for folder in ["data", DATA_DIR]:
            if os.path.exists(folder) and os.path.isdir(folder):
                for filename in os.listdir(folder):
                    if filename.endswith(".pdf") and filename not in seen:
                        seen.add(filename)
                        filepath = os.path.join(folder, filename)
                        stat = os.stat(filepath)
                        size_mb = round(stat.st_size / (1024 * 1024), 2)
                        size_str = f"{size_mb} MB" if size_mb >= 0.1 else f"{round(stat.st_size / 1024, 1)} KB"
                        files.append({
                            "name": filename,
                            "size": size_str,
                            "mod_time": int(stat.st_mtime * 1000)
                        })
                        
        files.sort(key=lambda x: x["mod_time"], reverse=True)
        return {"documents": files}
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e), "documents": []})

@app.delete("/api/documents/{filename}")
async def delete_document(filename: str):
    try:
        deleted = False
        for folder in ["data", DATA_DIR]:
            filepath = os.path.join(folder, filename)
            if os.path.exists(filepath):
                os.remove(filepath)
                deleted = True
                
        if deleted:
            return {"success": True, "message": f"{filename} deleted successfully"}
        return JSONResponse(status_code=404, content={"success": False, "error": "File not found"})
    except Exception as e:
        return JSONResponse(status_code=500, content={"success": False, "error": str(e)})

@app.get("/api/health")
async def health_check():
    return {"status": "ok", "service": "LawFirm AI RAG API"}

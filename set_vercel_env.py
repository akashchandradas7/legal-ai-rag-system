import os
import subprocess
from dotenv import load_dotenv

load_dotenv()

keys = {
    "GROQ_API_KEY": os.environ.get("GROQ_API_KEY", ""),
    "PINECONE_API_KEY": os.environ.get("PINECONE_API_KEY", ""),
    "PINECONE_INDEX_NAME": os.environ.get("PINECONE_INDEX_NAME", "lawfirm-rag")
}

scope = "akash-bd-automation-agent"

for key, value in keys.items():
    if value:
        print(f"Adding {key}...")
        cmd = f'echo "{value}" | vercel env add {key} production --scope {scope}'
        subprocess.run(["powershell", "-Command", cmd])

print("Done setting environment variables.")

import asyncio
import os
import edge_tts

VOICE = "en-US-GuyNeural"
OUTPUT_DIR = r"e:\Antrigrabity\Rag system develop\Rag reserch\Video creatin file"

TEXT_SCENE_03 = (
    "Let me show you how it works. I'll ask: 'According to Harrison and Cole's internal brief HC-2024-INT-010 for Quantum Capital Ltd, "
    "who is the lead attorney and what is the recommended settlement target?' "
    "Watch, the system searches through the firm's internal documents, retrieves the most relevant passages, "
    "and generates a comprehensive answer, with exact citations from source documents. "
    "The response time? Seconds. And every single claim is backed by a verifiable reference that a lawyer can check. "
    "This is data that no ChatGPT or Claude can access, because it lives inside YOUR infrastructure."
)

async def main():
    mp3_path = os.path.join(OUTPUT_DIR, "scene_03_solutionUpdate.mp3")
    srt_path = os.path.join(OUTPUT_DIR, "scene_03_solutionUpdate.srt")
    print(f"Regenerating scene_03_solutionUpdate.mp3 with voice {VOICE}...")
    
    communicate = edge_tts.Communicate(TEXT_SCENE_03, VOICE)
    submaker = edge_tts.SubMaker()
    
    with open(mp3_path, "wb") as file:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                file.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                submaker.feed(chunk)
                
    with open(srt_path, "w", encoding="utf-8") as file:
        file.write(submaker.get_srt())
        
    print(f"Successfully saved {mp3_path}")

if __name__ == "__main__":
    asyncio.run(main())

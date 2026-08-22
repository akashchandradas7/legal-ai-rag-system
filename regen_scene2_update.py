import asyncio
import os
import edge_tts

VOICE = "en-US-GuyNeural"
OUTPUT_DIR = r"e:\Antrigrabity\Rag system develop\Rag reserch\Video creatin file"

# Using lowercase 'rag' so the TTS reads it as a word ('rag') instead of spelling it ('R-A-G')
TEXT_SCENE_02 = (
    "I built a custom rag powered legal research assistant. "
    "It connects directly to your firm's internal case files, contracts, and legal memos, "
    "and retrieves answers with verifiable citations from YOUR data. Not the internet. YOUR documents."
)

async def main():
    mp3_path = os.path.join(OUTPUT_DIR, "scene_02_solutionUpdate.mp3")
    srt_path = os.path.join(OUTPUT_DIR, "scene_02_solutionUpdate.srt")
    print(f"Regenerating scene_02_solutionUpdate.mp3 with voice {VOICE}...")
    
    communicate = edge_tts.Communicate(TEXT_SCENE_02, VOICE)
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

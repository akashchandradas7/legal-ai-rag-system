import asyncio
import os
import edge_tts

VOICE = "en-US-GuyNeural"
OUTPUT_DIR = r"e:\Antrigrabity\Rag system develop\Rag reserch\Video creatin file"

SCENES = {
    "scene_01_hook": (
        "What happens when you ask a generic AI model a question about your company's internal contracts? "
        "It guesses. No source. No citation. Just a confident answer that could be completely wrong. "
        "But what if you had a system trained on YOUR firm's own data — that retrieves the exact clause, and cites the exact document?"
    ),
    "scene_02_solution": (
        "I built a custom RAG-powered legal research assistant. It connects directly to your firm's internal case files, "
        "contracts, and legal memos — and retrieves answers with verifiable citations from YOUR data. Not the internet. YOUR documents."
    ),
    "scene_03_demo": (
        "Let me show you how it works. I'll ask: 'What are the termination clauses across our vendor contracts that require 90-day notice?' "
        "Watch — the system searches through the firm's internal documents, retrieves the most relevant passages, and generates a comprehensive answer — "
        "with exact citations from source documents. The response time? Seconds. And every single claim is backed by a verifiable reference that a lawyer can check. "
        "This is data that no ChatGPT or Claude can access — because it lives inside YOUR infrastructure."
    ),
    "scene_04_trust": (
        "This isn't just a demo — it's measured. I evaluate every build against industry-standard metrics. Faithfulness, context precision, answer relevance — "
        "all tracked and verified. Your data never leaves your infrastructure. The system is designed for on-premise deployment, fully compatible with GDPR and data protection requirements. "
        "And most importantly — AI assists, lawyers decide. This system augments your legal team's capability. It doesn't replace their judgment."
    ),
    "scene_05_cta": (
        "If your firm is spending hours searching through contracts and case files for the right clause — this is what that search could look like instead. "
        "Accurate, sourced, and fast. Let's discuss building this for your team."
    )
}

async def generate_all():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name, text in SCENES.items():
        mp3_path = os.path.join(OUTPUT_DIR, f"{name}.mp3")
        srt_path = os.path.join(OUTPUT_DIR, f"{name}.srt")
        print(f"Generating {name}...")
        communicate = edge_tts.Communicate(text, VOICE)
        submaker = edge_tts.SubMaker()
        
        with open(mp3_path, "wb") as file:
            async for chunk in communicate.stream():
                if chunk["type"] == "audio":
                    file.write(chunk["data"])
                elif chunk["type"] == "WordBoundary":
                    submaker.feed(chunk)
                    
        with open(srt_path, "w", encoding="utf-8") as file:
            file.write(submaker.get_srt())
            
        print(f"Saved {mp3_path} and {srt_path}")

if __name__ == "__main__":
    asyncio.run(generate_all())

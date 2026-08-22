# Small Law Firm RAG - Visual & HTML Mockup

এই ফাইলে সম্পূর্ণ ফ্রি RAG সিস্টেমটির ভিজ্যুয়াল ফ্লোচার্ট (Mermaid) এবং ইউজার ইন্টারফেস (UI) কেমন হবে তার একটি এইচটিএমএল (HTML) কোড ডেমো দেওয়া হলো। 

## ১. আর্কিটেকচার ফ্লোচার্ট (System Workflow)

কীভাবে ডাটা প্রসেস হয়ে ইউজারের কাছে উত্তর যাবে তার ফ্লোচার্ট:

```mermaid
graph TD
    subgraph Data Preparation
        A[PDF Documents <br> 1-2 GB] --> B[PyMuPDF / LlamaIndex <br> Text Extractor]
        B --> C[Text Splitter <br> 1000 tokens/chunk]
    end

    subgraph Local Vector Database
        C --> D(HuggingFace Embeddings <br> BAAI/bge-m3)
        D --> E[(ChromaDB <br> Local Storage)]
    end

    subgraph RAG Pipeline
        F[Lawyer Asks Question] --> G(HuggingFace Embeddings)
        G -->|Search Vectors| E
        E -->|Top 3-5 Chunks| H{Prompt Builder <br> with Context}
    end

    subgraph Local LLM Generation
        H --> I((Ollama <br> Llama 3 / Mistral))
        I -->|Strict Answer + Citations| J[Streamlit Chat UI]
    end

    style A fill:#3b82f6,stroke:#2563eb,color:#fff
    style E fill:#10b981,stroke:#047857,color:#fff
    style I fill:#f59e0b,stroke:#d97706,color:#fff
    style J fill:#8b5cf6,stroke:#7c3aed,color:#fff
```

---

## ২. ডেমো ইউআই (HTML Code Format)

নিচে একটি কমপ্লিট এইচটিএমএল এবং সিএসএস (HTML & CSS) কোড দেওয়া হলো। এই কোডটি কপি করে `index.html` নামে সেভ করে ব্রাউজারে ওপেন করলে দেখতে পাবেন সিস্টেমটির ড্যাশবোর্ড কেমন হবে। এটি একটি মকআপ যা Streamlit বা কাস্টম ওয়েব অ্যাপের ডিজাইন কেমন হতে পারে তা বোঝায়।

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>LawFirm AI - Local RAG</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
        body { background-color: #1e1e2f; color: #e0e0e0; display: flex; height: 100vh; overflow: hidden; }
        
        /* Sidebar */
        .sidebar { width: 300px; background-color: #2a2a40; padding: 20px; border-right: 1px solid #3f3f5a; }
        .sidebar h2 { color: #6c5ce7; margin-bottom: 20px; font-size: 22px; }
        .upload-box { border: 2px dashed #6c5ce7; padding: 30px 10px; text-align: center; border-radius: 8px; margin-bottom: 20px; cursor: pointer; transition: 0.3s; }
        .upload-box:hover { background-color: #3f3f5a; }
        .db-status { background-color: #10b981; color: white; padding: 10px; text-align: center; border-radius: 5px; font-size: 14px; font-weight: bold; }
        
        /* Main Chat Area */
        .main-chat { flex-grow: 1; display: flex; flex-direction: column; background-color: #1e1e2f; }
        .chat-header { padding: 20px; background-color: #2a2a40; border-bottom: 1px solid #3f3f5a; display: flex; justify-content: space-between; align-items: center; }
        .badge { background-color: #6c5ce7; padding: 5px 10px; border-radius: 20px; font-size: 12px; }
        
        /* Chat Messages */
        .chat-container { flex-grow: 1; padding: 30px; overflow-y: auto; display: flex; flex-direction: column; gap: 20px; }
        .message { max-width: 70%; padding: 15px 20px; border-radius: 8px; line-height: 1.5; }
        .user-msg { background-color: #3f3f5a; align-self: flex-end; border-bottom-right-radius: 0; }
        .ai-msg { background-color: #2a2a40; align-self: flex-start; border-bottom-left-radius: 0; border: 1px solid #6c5ce7; }
        
        /* Citations */
        .citation { margin-top: 10px; padding: 10px; background-color: #1e1e2f; border-left: 3px solid #10b981; font-size: 13px; color: #a0a0a0; border-radius: 4px; }
        .citation span { color: #10b981; font-weight: bold; }
        
        /* Input Area */
        .input-area { padding: 20px 30px; background-color: #2a2a40; border-top: 1px solid #3f3f5a; display: flex; gap: 15px; }
        .input-area input { flex-grow: 1; padding: 15px; border-radius: 8px; border: 1px solid #3f3f5a; background-color: #1e1e2f; color: white; font-size: 16px; outline: none; }
        .input-area input:focus { border-color: #6c5ce7; }
        .input-area button { padding: 15px 30px; background-color: #6c5ce7; color: white; border: none; border-radius: 8px; cursor: pointer; font-size: 16px; font-weight: bold; transition: 0.3s; }
        .input-area button:hover { background-color: #5a4bcf; }
    </style>
</head>
<body>

    <!-- Sidebar (Document Management) -->
    <div class="sidebar">
        <h2>⚖️ LawFirm AI</h2>
        <p style="margin-bottom: 10px; color: #a0a0a0; font-size: 14px;">Local Storage: 1.2 GB PDF</p>
        
        <div class="upload-box">
            <p>📁 Drop PDF Files Here</p>
            <p style="font-size: 12px; color: #a0a0a0; margin-top: 5px;">Auto-syncs to ChromaDB</p>
        </div>
        
        <div class="db-status">
            🟢 ChromaDB Vector Store Active
        </div>
        
        <div style="margin-top: 30px;">
            <p style="color: #a0a0a0; font-size: 14px; margin-bottom: 10px;">Models in Use:</p>
            <p style="font-size: 13px; padding: 5px; background: #3f3f5a; border-radius: 4px; margin-bottom: 5px;">🧠 LLM: Ollama (Llama 3)</p>
            <p style="font-size: 13px; padding: 5px; background: #3f3f5a; border-radius: 4px;">🔍 Embedding: bge-m3</p>
        </div>
    </div>

    <!-- Main Chat Interface -->
    <div class="main-chat">
        <div class="chat-header">
            <h3>Case File Assistant (100% Offline)</h3>
            <span class="badge">Zero Hallucination Mode</span>
        </div>
        
        <div class="chat-container">
            <!-- User Question -->
            <div class="message user-msg">
                According to the recent NDA, what is the penalty for sharing the source code with third parties?
            </div>
            
            <!-- AI Response -->
            <div class="message ai-msg">
                Based on the provided documents, sharing the source code with third parties will result in an immediate termination of the contract and a financial penalty of $500,000.
                
                <div class="citation">
                    <span>Source:</span> TechCorp_NDA_2023.pdf (Page 4, Section 3.2 - Confidentiality Breach)
                </div>
            </div>
        </div>
        
        <!-- Input Field -->
        <div class="input-area">
            <input type="text" placeholder="Ask a question about your legal documents...">
            <button>Ask AI</button>
        </div>
    </div>

</body>
</html>
```

---
**নির্দেশনা:** উপরের HTML কোডটি একটি `.html` ফাইল হিসেবে সেভ করে যেকোনো ব্রাউজারে (Chrome/Edge) ওপেন করলেই আপনি লোকাল ও ফ্রি সিস্টেমটির ইউজার ইন্টারফেসের একটি সুন্দর ডিজাইন দেখতে পাবেন।

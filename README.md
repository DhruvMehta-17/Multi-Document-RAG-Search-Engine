# ⚡ Hybrid RAG Search Engine — Multi-Document + Real-Time Web Intelligence

**An AI-powered search assistant that blends private documents with live web knowledge to produce grounded, citation-aware answers.**

---

## 🚀 What This Project Does

This project implements a **Hybrid Retrieval-Augmented Generation (RAG) System** that can:

* 🧾 Understand and search across **multiple uploaded documents**
* 🌍 Fetch **real-time information from the web** using Tavily
* 🧠 Decide automatically whether a query needs:

  * Document search
  * Web search
  * Or a Hybrid response
* 🧩 Combine contexts intelligently and generate **grounded, cited answers**
* 💬 Provide an **interactive chatbot interface** using Streamlit

Think of it as a **personal AI research assistant** that can learn from your files and the internet at the same time.

---

## 🎯 Why This Project Matters

Hybrid RAG systems are increasingly used in:

* Enterprise AI copilots
* Knowledge management tools
* Research assistants
* Internal AI chat platforms

This project demonstrates **how to fuse private knowledge bases with live information responsibly and transparently**.

---

## 🧠 System Flow (High-Level)

```
User Query
   │
   ▼
Query Classifier ──► (Document / Web / Hybrid)
   │
   ├── Local Vector Search (FAISS)
   ├── Tavily Web Search
   ▼
Context Assembly
   ▼
LLM via Groq + LangChain
   ▼
Answer + Source Citations
   ▼
Streamlit Chat UI
```

---

## 🛠 Tech Stack

| Module       | Technology            |
| ------------ | --------------------- |
| Programming  | Python                |
| Framework    | LangChain             |
| LLM Backend  | Groq                  |
| Embeddings   | Sentence-Transformers |
| Vector Store | FAISS                 |
| Web Search   | Tavily API            |
| UI           | Streamlit             |

---

## 📁 Folder Structure

```
Hybrid_RAG_Search_Engine/
│
├── app.py              # Streamlit UI
├── rag_pipeline.py     # Hybrid RAG workflow
├── vectorstore.py      # FAISS indexing
├── web_search.py       # Tavily integration
├── loaders.py          # PDF / TXT loaders
├── text_utils.py       # Chunking + cleaning
├── config.py           # Keys & constants
├── requirements.txt
├── .env
│
└── data/
   ├── documents/
   └── faiss_index/
```

---

## ✨ Core Features

### 🔹 Multi-Document Knowledge Base

* Upload PDFs and text files
* Automatic chunking + metadata tracking

### 🔹 Semantic Vector Search

* FAISS similarity retrieval
* Overlap-based recursive chunking

### 🔹 Hybrid Reasoning Mode

* Routes query to:

  * 📄 Local documents
  * 🌐 Web
  * 🔀 Both (Hybrid)

### 🔹 Citation-Friendly Responses

Sources are labeled as:

* `[Doc]` — Local document reference
* `[Web]` — Tavily search source

### 🔹 Streamlit Chat Interface

* Upload → Index → Ask
* Toggle web mode ON/OFF
* Separate Answer & Sources panel

---

## 🛡 Grounded Response Policy

When **Web Search = OFF**:

> The system answers **only from uploaded documents**
> If info is missing, it responds:
>
> **“The answer is not available in the provided documents.”**

This prevents hallucinations and enforces **strict knowledge grounding**.

---

## 🧪 Test Scenarios

| Query Type           | Expected Behavior          |
| -------------------- | -------------------------- |
| Document-based fact  | Retrieved from local files |
| Real-time question   | Retrieved from web         |
| Mixed / context-rich | Hybrid retrieval           |

---

## 🚧 Current Limitations

* Rule-based query classifier
* No cross-encoder re-ranking
* No conversation memory yet

### 🛠 Planned Enhancements

* ML-based query classification
* Reranking with cross-encoders
* Document summarization mode
* Secure authentication options

---

### Screenshot

<img width="1916" height="1006" alt="image" src="https://github.com/user-attachments/assets/ad1fa616-9b4f-4613-b54b-3437f72e4903" />

---

## ⚙️ Installation & Setup

### 1️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Add API Keys to `.env`

```
GROQ_API_KEY=your_groq_key
TAVILY_API_KEY=your_tavily_key
```

### 4️⃣ Run Application

```bash
streamlit run app.py
```

---

## 🏁 Learning Outcomes

✔ Practical understanding of **Hybrid RAG pipelines**
✔ Experience with **FAISS, LangChain & Groq**
✔ Real-time web search integration
✔ Building **grounded & citation-aware responses**
✔ Deployment-ready **Streamlit chatbot interface**

---

## 👤 Author

**Dhruv Mehta**
AI & Data Science Enthusiast

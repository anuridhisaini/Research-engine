# 🔬 ResearchFind — Semantic Research Paper Search Engine

A full-stack AI-powered research paper search engine built with NLP and semantic search. Instead of simple keyword matching, ResearchFind understands the **meaning** of your query and finds the most relevant papers — just like a knowledgeable research assistant.

---

## 🚀 Live Demo
> Coming soon on Hugging Face Spaces

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔍 Semantic Search | Search 3500+ papers by meaning, not just keywords |
| 🤖 AI Q&A | Ask questions and get answers synthesized from real papers |
| 📄 Paper Recommendations | Find similar papers to any result with one click |
| ⚡ Fast Search | Vector similarity search using Pinecone cloud database |
| 🌙 Dark UI | Clean, responsive dark-themed web interface |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | HTML, CSS, JavaScript |
| **Backend** | FastAPI (Python) |
| **NLP Model** | Sentence-BERT (all-MiniLM-L6-v2) |
| **Vector Database** | Pinecone (cloud) + ChromaDB (local) |
| **AI Q&A** | Groq API (LLaMA 3.3 70B) |
| **Data Source** | Semantic Scholar API |
| **Deployment** | Hugging Face Spaces + Docker |

---

## 📊 Dataset

| Metric | Value |
|---|---|
| Total Papers | 3,587 |
| Topics Covered | 10 |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Dimensions | 384 |
| Similarity Metric | Cosine Similarity |

### Topics Covered:
- Machine Learning
- Natural Language Processing
- Computer Vision
- Deep Learning
- Reinforcement Learning
- Transformer Neural Networks
- Graph Neural Networks
- Generative Adversarial Networks
- Object Detection
- Text Classification

---

## 🏗️ Project Structure

```
research-engine/
├── api.py                  ← FastAPI backend
├── index.html              ← Frontend UI
├── Dockerfile              ← Docker config for deployment
├── Procfile                ← Process file for deployment
├── requirements.txt        ← Python dependencies
├── collector/
│   ├── fetch_papers.py     ← Fetch papers from Semantic Scholar
│   ├── fetch_bulk.py       ← Bulk fetch across multiple topics
│   ├── clean_papers.py     ← Clean and filter raw data
│   ├── clean_bulk.py       ← Clean bulk data
│   ├── embed_papers.py     ← Generate embeddings
│   ├── embed_bulk.py       ← Bulk embedding generation
│   ├── search_test.py      ← Test semantic search locally
│   └── upload_to_pinecone.py ← Upload vectors to Pinecone
└── data/
    ├── papers.json         ← Raw fetched papers
    ├── papers_clean.csv    ← Cleaned papers
    ├── papers_bulk.json    ← Bulk raw papers
    ├── papers_bulk_clean.csv ← Bulk cleaned papers
    └── chroma_db_bulk/     ← Local vector database
```

---

## ⚙️ How It Works

```
User Query
    ↓
Sentence-BERT encodes query into 384-dim vector
    ↓
Pinecone finds top-k most similar paper vectors
    ↓
Results returned with title, authors, year, citations
    ↓
(Optional) LLaMA 3.3 reads abstracts and answers questions
```

---

## 🔌 API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Health check |
| `/search?query=...&n=5` | GET | Semantic search |
| `/qa?question=...` | GET | AI Q&A over papers |
| `/recommend?title=...` | GET | Find similar papers |
| `/stats` | GET | Database statistics |

---

## 🚀 Running Locally

### 1. Clone the repository
```bash
git clone https://github.com/anuridhisaini/research-engine.git
cd research-engine
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

### 3. Install dependencies
```bash
python -m pip install -r requirements.txt
```

### 4. Set up environment variables
Create a `.env` file:
```
S2_API_KEY=your_semantic_scholar_key
GROQ_API_KEY=your_groq_key
PINECONE_API_KEY=your_pinecone_key
```

### 5. Start the API
```bash
python -m uvicorn api:app --host 127.0.0.1 --port 8000
```

### 6. Open the UI
Open `index.html` in your browser.

---

## 📦 Dependencies

| Library | Purpose |
|---|---|
| `fastapi` | REST API framework |
| `uvicorn` | ASGI server |
| `sentence-transformers` | Generate text embeddings |
| `pinecone` | Cloud vector database |
| `chromadb` | Local vector database |
| `groq` | LLaMA AI API |
| `pandas` | Data processing |
| `requests` | HTTP requests |
| `python-dotenv` | Environment variables |

---

## 🎓 About

Built as a 3rd year computer science project to demonstrate the practical application of:
- **Natural Language Processing (NLP)**
- **Semantic Search & Vector Embeddings**
- **Retrieval Augmented Generation (RAG)**
- **Full Stack Development**
- **Cloud Database Integration**

---

## 👩‍💻 Author

**Anuridhi Saini**
- GitHub: [@anuridhisaini](https://github.com/anuridhisaini)
- Project: [research-engine](https://github.com/anuridhisaini/research-engine)

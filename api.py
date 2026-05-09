from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from sentence_transformers import SentenceTransformer
import chromadb
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from sentence_transformers import SentenceTransformer
import chromadb
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

# Setup Groq
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

app = FastAPI(title="Research Paper Search Engine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model and database once on startup
print("Loading model...")
model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.PersistentClient(path="data/chroma_db_bulk")
collection = client.get_or_create_collection("papers")
print("Ready!")


@app.get("/")
def home():
    return {"message": "Research Paper Search Engine is running!"}


@app.get("/search")
def search(
    query: str = Query(..., description="Search query"),
    n: int = Query(5, description="Number of results")
):
    embedding = model.encode(query).tolist()
    results = collection.query(
        query_embeddings=[embedding],
        n_results=n
    )
    papers = []
    for i, meta in enumerate(results["metadatas"][0]):
        papers.append({
            "rank": i + 1,
            "title": meta["title"],
            "authors": meta["authors"],
            "year": meta["year"],
            "citationCount": meta["citationCount"],
            "abstract": results["documents"][0][i][:300] + "..."
        })
    return {
        "query": query,
        "total_results": len(papers),
        "papers": papers
    }


@app.get("/stats")
def stats():
    return {
        "total_papers": collection.count(),
        "model": "all-MiniLM-L6-v2",
        "database": "ChromaDB"
    }


@app.get("/qa")
def qa(question: str = Query(..., description="Your question")):
    embedding = model.encode(question).tolist()
    results = collection.query(
        query_embeddings=[embedding],
        n_results=5
    )
    context = ""
    sources = []
    for i, (doc, meta) in enumerate(zip(
        results["documents"][0],
        results["metadatas"][0]
    )):
        context += f"Paper {i+1}: {meta['title']}\n{doc}\n\n"
        sources.append({
            "title": meta["title"],
            "authors": meta["authors"],
            "year": meta["year"],
            "citationCount": meta["citationCount"]
        })

    prompt = f"""You are a research assistant. Based on the following paper abstracts, answer the question clearly and concisely.

Question: {question}

Paper abstracts:
{context}

Give a direct helpful answer based only on the provided papers. Mention which papers support your answer."""

    chat = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return {
        "question": question,
        "answer": chat.choices[0].message.content,
        "sources": sources
    }


@app.get("/recommend")
def recommend(title: str = Query(..., description="Paper title to find similar papers")):
    # Find the paper by title
    results = collection.get(where={"title": title})

    if not results["documents"]:
        return {"error": "Paper not found"}

    # Use its abstract to find similar papers
    abstract = results["documents"][0]
    embedding = model.encode(abstract).tolist()

    similar = collection.query(
        query_embeddings=[embedding],
        n_results=6
    )

    papers = []
    for i, meta in enumerate(similar["metadatas"][0]):
        if meta["title"] == title:
            continue  # skip the paper itself
        papers.append({
            "rank": i + 1,
            "title": meta["title"],
            "authors": meta["authors"],
            "year": meta["year"],
            "citationCount": meta["citationCount"],
            "abstract": similar["documents"][0][i][:300] + "..."
        })

    return {
        "based_on": title,
        "recommendations": papers[:5]
    }


app = FastAPI(title="Research Paper Search Engine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model and database once on startup
print("Loading model...")
model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.PersistentClient(path="data/chroma_db_bulk")
collection = client.get_or_create_collection("papers")
print("Ready!")


@app.get("/")
def home():
    return {"message": "Research Paper Search Engine is running!"}


@app.get("/search")
def search(
    query: str = Query(..., description="Search query"),
    n: int = Query(5, description="Number of results")
):
    embedding = model.encode(query).tolist()
    results = collection.query(
        query_embeddings=[embedding],
        n_results=n
    )
    papers = []
    for i, meta in enumerate(results["metadatas"][0]):
        papers.append({
            "rank": i + 1,
            "title": meta["title"],
            "authors": meta["authors"],
            "year": meta["year"],
            "citationCount": meta["citationCount"],
            "abstract": results["documents"][0][i][:300] + "..."
        })
    return {
        "query": query,
        "total_results": len(papers),
        "papers": papers
    }


@app.get("/stats")
def stats():
    return {
        "total_papers": collection.count(),
        "model": "all-MiniLM-L6-v2",
        "database": "ChromaDB"
    }


@app.get("/qa")
def qa(question: str = Query(..., description="Your question")):
    # Step 1: Find relevant papers
    embedding = model.encode(question).tolist()
    results = collection.query(
        query_embeddings=[embedding],
        n_results=5
    )

    # Step 2: Build context from abstracts
    context = ""
    sources = []
    for i, (doc, meta) in enumerate(zip(
        results["documents"][0],
        results["metadatas"][0]
    )):
        context += f"Paper {i+1}: {meta['title']}\n{doc}\n\n"
        sources.append({
            "title": meta["title"],
            "authors": meta["authors"],
            "year": meta["year"],
            "citationCount": meta["citationCount"]
        })

    # Step 3: Ask Gemini
    prompt = f"""You are a research assistant. Based on the following paper abstracts, answer the question clearly and concisely.

Question: {question}

Paper abstracts:
{context}

Give a direct helpful answer based only on the provided papers. Mention which papers support your answer."""

    chat = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return {
        "question": question,
        "answer": chat.choices[0].message.content,
        "sources": sources
    }

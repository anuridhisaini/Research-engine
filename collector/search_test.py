import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.PersistentClient(path="data/chroma_db")
collection = client.get_or_create_collection("papers")

def search(query, n=5):
    embedding = model.encode(query).tolist()
    results = collection.query(
        query_embeddings=[embedding],
        n_results=n
    )
    print(f"\nTop {n} results for: '{query}'\n")
    for i, meta in enumerate(results["metadatas"][0]):
        print(f"{i+1}. {meta['title']}")
        print(f"   Year: {meta['year']} | Citations: {meta['citationCount']}")
        print()

search("neural networks for image recognition")
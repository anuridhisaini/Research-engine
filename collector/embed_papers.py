import pandas as pd
import chromadb
from sentence_transformers import SentenceTransformer
from tqdm import tqdm

# Load clean papers
df = pd.read_csv("data/papers_clean.csv")
print(f"Loaded {len(df)} papers")

# Load the embedding model
print("Loading model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

# Setup ChromaDB
client = chromadb.PersistentClient(path="data/chroma_db")
collection = client.get_or_create_collection("papers")

# Generate embeddings and store them
print("Generating embeddings...")
for i, row in tqdm(df.iterrows(), total=len(df)):
    abstract = str(row["abstract"])
    embedding = model.encode(abstract).tolist()
    collection.add(
        ids=[str(i)],
        embeddings=[embedding],
        documents=[abstract],
        metadatas=[{
            "title": str(row["title"]),
            "authors": str(row["authors"]),
            "year": str(row["year"]),
            "citationCount": str(row["citationCount"])
        }]
    )

print(f"Done! {collection.count()} papers embedded and stored.")
import pandas as pd
import chromadb
from sentence_transformers import SentenceTransformer
from tqdm import tqdm

df = pd.read_csv("data/papers_bulk_clean.csv")
print(f"Embedding {len(df)} papers...")

model = SentenceTransformer("all-MiniLM-L6-v2")

# Fresh ChromaDB collection
client = chromadb.PersistentClient(path="data/chroma_db_bulk")
collection = client.get_or_create_collection("papers")

BATCH_SIZE = 64
for start in tqdm(range(0, len(df), BATCH_SIZE)):
    batch = df.iloc[start:start+BATCH_SIZE]
    embeddings = model.encode(batch["abstract"].tolist()).tolist()
    collection.add(
        ids=[str(i) for i in batch.index],
        embeddings=embeddings,
        documents=batch["abstract"].tolist(),
        metadatas=[{
            "title": str(row["title"]),
            "authors": str(row["authors"]),
            "year": str(row["year"]),
            "citationCount": str(row["citationCount"])
        } for _, row in batch.iterrows()]
    )

print(f"Done! {collection.count()} papers embedded.")
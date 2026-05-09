import json
import pandas as pd

with open("data/papers_bulk.json") as f:
    raw = json.load(f)

df = pd.DataFrame(raw)
print(f"Raw papers: {len(df)}")

df = df.dropna(subset=["title", "abstract"])
df = df[df["abstract"].str.len() > 100]
df = df[df["year"].notna()]

df["authors"] = df["authors"].apply(
    lambda a: ", ".join([x["name"] for x in a]) if isinstance(a, list) else ""
)

df = df.reset_index(drop=True)
df.to_csv("data/papers_bulk_clean.csv", index=False)
print(f"Clean papers: {len(df)}")
print(df[["title", "year", "citationCount"]].head())
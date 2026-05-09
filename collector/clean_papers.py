import json
import pandas as pd

with open("data/papers.json") as f:
    raw = json.load(f)

df = pd.DataFrame(raw)

print(f"Raw papers: {len(df)}")

# Drop rows with missing critical fields
df = df.dropna(subset=["title", "abstract"])
df = df[df["abstract"].str.len() > 100]
df = df[df["year"].notna()]

# Flatten authors list to a string
df["authors"] = df["authors"].apply(
    lambda a: ", ".join([x["name"] for x in a]) if isinstance(a, list) else ""
)

df = df.reset_index(drop=True)
df.to_csv("data/papers_clean.csv", index=False)

print(f"Clean papers: {len(df)}")
print(df[["title", "year", "citationCount"]].head())
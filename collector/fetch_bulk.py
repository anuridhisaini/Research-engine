import requests, json, time, os
from tqdm import tqdm
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("S2_API_KEY")
HEADERS = {"x-api-key": API_KEY} if API_KEY else {}

TOPICS = [
    "machine learning",
    "natural language processing",
    "computer vision",
    "deep learning",
    "reinforcement learning",
    "transformer neural network",
    "graph neural network",
    "generative adversarial network",
    "object detection",
    "text classification"
]

def fetch_papers(query, total=500):
    papers = []
    limit = 100
    for offset in tqdm(range(0, total, limit), desc=query):
        url = "https://api.semanticscholar.org/graph/v1/paper/search"
        params = {
            "query": query,
            "fields": "title,abstract,authors,year,externalIds,citationCount",
            "limit": limit,
            "offset": offset
        }
        try:
            res = requests.get(url, params=params, headers=HEADERS, timeout=30)
            if res.status_code == 429:
                print(f"Rate limited! Waiting 60 seconds...")
                time.sleep(60)
                continue
            if res.status_code != 200:
                print(f"Error {res.status_code} for {query}")
                break
            data = res.json().get("data", [])
            if not data:
                break
            papers.extend(data)
        except Exception as e:
            print(f"Request failed: {e}, skipping...")
        time.sleep(3)
    return papers

# Load existing data if any
all_papers = []
seen = set()
if os.path.exists("data/papers_bulk.json"):
    with open("data/papers_bulk.json") as f:
        all_papers = json.load(f)
        seen = {p.get("paperId") for p in all_papers}
    print(f"Loaded {len(all_papers)} existing papers")

# Fetch all topics
for topic in TOPICS:
    print(f"\nFetching: {topic}")
    papers = fetch_papers(topic, total=500)

    # Deduplicate and add
    new = 0
    for p in papers:
        pid = p.get("paperId")
        if pid and pid not in seen:
            seen.add(pid)
            all_papers.append(p)
            new += 1

    # Save after every topic
    with open("data/papers_bulk.json", "w") as f:
        json.dump(all_papers, f, indent=2)

    print(f"Got {new} new papers | Total so far: {len(all_papers)} | Saved ✅")
    time.sleep(5)

print(f"\nDone! Total unique papers: {len(all_papers)}")
import requests, json, time
from tqdm import tqdm
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("S2_API_KEY")
HEADERS = {"x-api-key": API_KEY} if API_KEY else {}

def fetch_papers(query, total=1000):
    papers = []
    limit = 100
    for offset in tqdm(range(0, total, limit)):
        url = "https://api.semanticscholar.org/graph/v1/paper/search"
        params = {
            "query": query,
            "fields": "title,abstract,authors,year,externalIds,citationCount",
            "limit": limit,
            "offset": offset
        }
        res = requests.get(url, params=params, headers=HEADERS)
        if res.status_code != 200:
            print(f"Error: {res.status_code}")
            break
        data = res.json().get("data", [])
        papers.extend(data)
        time.sleep(3)
    return papers

papers = fetch_papers("machine learning", total=500)

with open("data/papers.json", "w") as f:
    json.dump(papers, f, indent=2)

print(f"Collected {len(papers)} papers")
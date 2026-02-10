import os
import requests

SERPER_API_KEY = "6aa5e70dbb7af67dace60b9abd246ace4cc1fa89"
SERPER_URL = "https://google.serper.dev/search"


def search_web(query, max_results=10):
    payload = {
        "q": query,
        "num": max_results
    }

    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json"
    }

    resp = requests.post(
        SERPER_URL,
        json=payload,
        headers=headers,
        timeout=15
    )
    resp.raise_for_status()

    data = resp.json()

    urls = []
    for item in data.get("organic", []):
        urls.append(item["link"])

    return urls

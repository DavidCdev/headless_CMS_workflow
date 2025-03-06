"""Simulate Admin Panel / Client interactions with the backend API."""
import requests

BASE = "http://127.0.0.1:8000"

# quick helper using API Key (adminkey123) or JWT
API_KEY = "adminkey123"

def ingest_with_apikey():
    headers = {"X-API-Key": API_KEY}
    payload = {"title": "Hello World", "body": "Ingested body", "locale": "en"}
    r = requests.post(f"{BASE}/content/ingest", json=payload, headers=headers)
    print("Ingest response:", r.status_code, r.json())
    return r.json()

def upload_media_with_apikey(filepath="sample.txt"):
    headers = {"X-API-Key": API_KEY}
    with open(filepath, "wb") as f:
        f.write(b"sample media file")
    files = {"file": open(filepath, "rb")}
    r = requests.post(f"{BASE}/media/upload", files=files, headers=headers)
    print("Upload response:", r.status_code, r.json())
    return r.json()

if __name__ == "__main__":
    print("-- Simulating Admin interactions using API Key --")
    ingest_with_apikey()
    upload_media_with_apikey()
    print("Done")


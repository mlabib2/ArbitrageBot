# core/datasource.py
import os
import requests
from dotenv import load_dotenv

load_dotenv()  # ensure .env is read even when running this file directly

API_KEY = os.getenv("BPTF_API_KEY")
if not API_KEY:
    raise RuntimeError("Missing BPTF_API_KEY in .env")

url = f"https://backpack.tf/api/IGetPrices/v4?key={API_KEY}"
resp = requests.get(url, timeout=20)
resp.raise_for_status()
data = resp.json()
print("success:", data["response"]["success"])
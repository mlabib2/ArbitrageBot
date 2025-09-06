# main.py
import os
from dotenv import load_dotenv

# load .env from project root
load_dotenv()  # looks for a .env file in the CWD / parents

API_KEY = os.getenv("BPTF_API_KEY")
if not API_KEY:
    raise RuntimeError("BPTF_API_KEY not set. Add it to your .env")

print("API key loaded (first 6 chars):", API_KEY[:6] + "...")
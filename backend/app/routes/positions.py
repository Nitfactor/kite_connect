import os 
from dotenv import load_dotenv
from kiteconnect import KiteConnect
from pathlib import Path

env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=env_path)

API_KEY = os.getenv("KITE_API_KEY")
ACCESS_TOKEN = os.getenv("KITE_ACCESS_TOKEN")

def show_positions(kite: KiteConnect):
    try:
        positions = kite.positions()
        # all_positions = positions["equity"]
        print(f"Your position status: {positions}")
    except Exception as e:
        print(f"\nError: {e}\n")

if __name__ == "__main__":  
    if not API_KEY or not ACCESS_TOKEN:
        print("Error: Could not load KITE_API_KEY or KITE_ACCESS_TOKEN from .env")
        print(f"Attempted loading .env from: {env_path}")
    else:
        kite = KiteConnect(api_key=API_KEY)
        kite.set_access_token(ACCESS_TOKEN)
        show_positions(kite)
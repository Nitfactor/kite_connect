import os
from dotenv import load_dotenv
from kiteconnect import KiteConnect
from pathlib import Path

env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=env_path)

API_KEY = os.getenv("KITE_API_KEY")
ACCESS_TOKEN = os.getenv("KITE_ACCESS_TOKEN")

def show_margins(kite: KiteConnect):
    try:
        margins = kite.margins()
        live_balance = margins["equity"]["available"]["live_balance"]
        print(f"Available cash to use: {live_balance}")
    except Exception as e:
        print(f"\nError: {e}\n")

def show_positions(kite: KiteConnect):
    try:
        positions = kite.positions()
        print(f"Positions: {positions}")
    except Exception as e:
        print(f"\nError: {e}\n\n\n")

if __name__ == "__main__":  
    if not API_KEY or not ACCESS_TOKEN:
        print("Error: Could not load KITE_API_KEY or KITE_ACCESS_TOKEN from .env")
        print(f"Attempted loading .env from: {env_path}")
    else:
        kite = KiteConnect(api_key=API_KEY)
        kite.set_access_token(ACCESS_TOKEN)
        show_margins(kite)
        show_positions(kite)
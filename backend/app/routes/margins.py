import os
from dotenv import load_dotenv
from kiteconnect import KiteConnect

load_dotenv()

API_KEY = os.getenv("KITE_API_KEY")
ACCESS_TOKEN = os.getenv("KITE_ACCESS_TOKEN")

def show_margins(kite: KiteConnect):
    try:
        margins = kite.margins()
        live_balance = margins["equity"]["available"]["live_balance"]
        print(f"Available cash to use: {live_balance}")
    except Exception as e:
        print(f"Error: {e}")

# Self-executing entry point when running this file directly
if __name__ == "__main__":
    # Initialize the client using your saved .env token
    kite = KiteConnect(api_key=API_KEY)
    kite.set_access_token(ACCESS_TOKEN)
    
    # Run the function
    show_margins(kite)
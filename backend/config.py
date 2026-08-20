import os
from kiteconnect import KiteConnect
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("KITE_API_KEY")
ACCESS_TOKEN = os.getenv("KITE_ACCESS_TOKEN")

def get_kite_client(access_token: str = None) -> KiteConnect:
    if not API_KEY or not ACCESS_TOKEN:
        raise ValueError("Missing KITE_API_KEY or KITE_ACCESS_TOKEN in .env file")

    kite = KiteConnect(api_key=API_KEY)
    kite.set_access_token(ACCESS_TOKEN)
    return kite
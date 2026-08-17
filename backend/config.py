import os
from kiteconnect import KiteConnect
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("KITE_API_KEY")

def get_kite_client(access_token: str) -> KiteConnect:
    kite = KiteConnect(api_key=API_KEY)
    kite.set_access_token(access_token)
    return kite
import os
from kiteconnect import KiteConnect
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("KITE_API_KEY")
API_SECRET = os.getenv("KITE_SECRET_KEY")
ACCESS_TOKEN = os.getenv("KITE_API_SECRET")

def get_kite_client(access_token: str) -> KiteConnect:
    kite = KiteConnect(api_key=API_KEY)
    kite.set_access_token(access_token)
    return kite
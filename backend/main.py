import os
from fastapi import APIRouter
from fastapi.responses import RedirectResponse
from kiteconnect import KiteConnect
from dotenv import load_dotenv
from app.routes.margins import show_margins

load_dotenv()

#/broker/zerodha/login 
#routing through the app's login link to get back a response with the access token for the day
# main.py generates the access token -> Get's stored in the config.py then showed to all

api_key = os.getenv("KITE_API_KEY")
api_secret = os.getenv("KITE_API_SECRET")
kite = KiteConnect(api_key=api_key)

print("1. Login here to get your request token:", kite.login_url())

request_token = input("2. Enter the request_token from the URL: ") 
data = kite.generate_session(request_token, api_secret=api_secret)

access_token = data["access_token"]
kite.set_access_token(access_token)

print(f"\n---> YOUR ACCESS TOKEN FOR TODAY IS:\n{access_token}\n")


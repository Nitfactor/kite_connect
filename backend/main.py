import os
from fastapi import APIRouter
from fastapi.responses import RedirectResponse
from kiteconnect import KiteConnect
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()

#/broker/zerodha/login 
#routing through the app's login link to get back a response
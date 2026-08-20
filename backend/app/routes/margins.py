import os
import sys
from pathlib import Path

backend_dir = Path(__file__).resolve().parents[2]
if str(backend_dir) not in sys.path:
    sys.path.append(str(backend_dir))

from config import get_kite_client

def show_margins():

    kite = get_kite_client()

    try:
        margins = kite.margins()
        live_balance = margins["equity"]["available"]["live_balance"]
        print(f"Available cash to use: {live_balance}")
    except Exception as e:
        print(f"\nError: {e}\n")

if __name__ == "__main__":
    show_margins()
"""
Stock Price Lookup Tool
-----------------------

This script is a simple command-line utility that retrieves the latest stock
price for a given ticker symbol using the Massive (Polygon) Market Data API.

Main Features
-------------
1. Loads an API key from a `.env` file using python-dotenv.
2. Sends HTTP requests to the Massive snapshot endpoint.
3. Extracts the most recent trade price (`lastTrade.p`) from the API response.
4. Allows the user to continuously enter stock symbols in the terminal.
5. Prints the latest price for the requested symbol.
6. Handles API errors gracefully.

Workflow
--------
User Input Symbol
      ↓
Send API Request
      ↓
Parse JSON Response
      ↓
Extract Last Trade Price
      ↓
Display Price in Terminal

Usage
-----
1. Create a `.env` file containing:

   API_KEY=your_massive_api_key_here

2. Install dependencies:

   pip install requests python-dotenv

3. Run the script:

   python stock_price_tool.py

4. Enter stock symbols such as:

   AAPL
   TSLA
   NVDA

5. Type `q`, `quit`, or `exit` to stop the program.

Example Output
--------------
Enter stock symbol (or q to quit): AAPL
Current price of AAPL: 182.34

Enter stock symbol (or q to quit): TSLA
Current price of TSLA: 219.55
"""



from __future__ import annotations

import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise RuntimeError("Missing API_KEY in .env")

BASE_URL = "https://api.massive.com/v2/snapshot/locale/us/markets/stocks/tickers"
HTTP = requests.Session()
#ET = ZoneInfo("America/New_York")


def get_stock_price(symbol):
    symbol = symbol.upper()

    try:
        url = f"https://api.massive.com/v2/snapshot/locale/us/markets/stocks/tickers/{symbol}"

        params = {
            "apiKey": API_KEY
        }

        r = HTTP.get(url, params=params, timeout = 10)
        r.raise_for_status()

        data = r.json()

        ticker = data.get("ticker", {})

        last_trade = ticker.get("lastTrade",{})
        price = last_trade.get("p")

        print(f"Current price of {symbol}: {price}")

        return price
    except Exception as e:
        print("API error: ", e)
        return None





if __name__ == "__main__":
    while True:
        symbol = input("Enter stock symbol (or q to quit): ").strip()

        if not symbol:
            print("Please enter a symbol.")
            continue

        if symbol.lower() in {"q", "quit", "exit"}:
            print("Goodbye!")
            break

        get_stock_price(symbol)

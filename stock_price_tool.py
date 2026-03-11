from __future__ import annotations

import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise RuntimeError("Missing API_KEY in .env")

HTTP = requests.Session()

def get_stock_snapshot(symbol: str) -> dict | None:
    symbol = symbol.upper().strip()

    url = f"https://api.massive.com/v2/snapshot/locale/us/markets/stocks/tickers/{symbol}"
    params = {"apiKey": API_KEY}

    try:
        r = HTTP.get(url, params=params, timeout=10)
        r.raise_for_status()
        data = r.json()

        ticker = data.get("ticker")
        if not ticker:
            print(f"Stock not found: {symbol}")
            return None

        return ticker

    except requests.exceptions.RequestException as e:
        print(f"API error: {e}")
        return None
    except Exception as r:
        print(f"Error: {r}")
        return None

def format_number(value):
    if value is None:
        return "N/A"
    try:
        return f"{value:,}"
    except Exception: return str(value)

def format_price(value):
    if value is None:
        return "N/A"
    try:
        return f"${value:.2f}"
    except Exception:
        return str(value)

def show_stock_info(symbol: str):
    ticker = get_stock_snapshot(symbol)
    if not ticker:
        return

    symbol = ticker.get("ticker", symbol.upper())

    last_trade = ticker.get("lastTrade", {}) or {}
    day = ticker.get("day", {}) or {}
    prev_day = ticker.get("prevDay", {}) or {}

    price = last_trade.get("p")
    open_price = day.get("o")
    high_price = day.get("h")
    low_price = day.get("l")
    close_price = day.get("c")
    volume = day.get("v")
    prev_close = prev_day.get("c")

    change = None
    change_pct = None
    if price is not None and prev_close not in (None, 0):
        change = price - prev_close
        change_pct = (change / prev_close) * 100

    print("\n" + "=" * 40)
    print("          STOCK TERMINAL")
    print("=" * 40)
    print(f"Symbol           : {symbol}")
    print(f"Current Price    : {format_price(price)}")
    print(f"Open             : {format_price(open_price)}")
    print(f"High             : {format_price(high_price)}")
    print(f"Low              : {format_price(low_price)}")
    print(f"Close / Last     : {format_price(close_price)}")
    print(f"Volume           : {format_number(volume)}")

    if change is not None and change_pct is not None:
        sign = "+" if change >= 0 else ""
        print(f"Change           : {sign}{change:.2f}")
        print(f"Change Percent   : {sign}{change_pct:.2f}%")
    else:
        print("Change           : N/A")
        print("Change Percent   : N/A")

    print("=" * 40 + "\n")

def main():
    print("=" * 40)
    print("        Welcome to Stock Terminal")
    print("   Enter a stock symbol (e.g., AAPL / TSLA)")
    print("          Type 'q' to quit")
    print("=" * 40)

    while True:
        symbol = input("Enter stock symbol: ").strip()

        if not symbol:
            print("Please enter a valid symbol.")
            continue

        if symbol.lower() in {"q", "quit", "exit"}:
            print("Goodbye!")
            break

        show_stock_info(symbol)


if __name__ == "__main__":
    main()
# etf_utils.py

import yfinance as yf

def get_latest_price(etf_symbol):
    etf = yf.Ticker(etf_symbol)
    hist = etf.history(period="5d")
    return hist["Close"].iloc[-1]

def get_history(etf_symbol, period="3mo"):
    etf = yf.Ticker(etf_symbol)
    return etf.history(period=period)

def get_pe_ratio(etf_symbol):
    try:
        etf = yf.Ticker(etf_symbol)
        info = etf.info
        return info.get("trailingPE", "N/A")
    except Exception as e:
        print(f"⚠️ Failed to fetch P/E ratio for {etf_symbol}: {e}")
        return "N/A"

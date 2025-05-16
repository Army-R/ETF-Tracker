# etf_utils.py

import yfinance as yf

# Get price
def get_latest_price(etf_symbol):
    etf = yf.Ticker(etf_symbol)
    hist = etf.history(period="5d")
    return hist["Close"].iloc[-1]

# Get price history for RSI index
def get_history(etf_symbol, period="3mo"):
    etf = yf.Ticker(etf_symbol)
    return etf.history(period=period)

# Get PE Ratio
def get_pe_ratio(etf_symbol):
    try:
        etf = yf.Ticker(etf_symbol)
        info = etf.info
        return info.get("trailingPE", "N/A")
    except Exception as e:
        print(f"⚠️ Failed to fetch P/E ratio for {etf_symbol}: {e}")
        return "N/A"

# Get Beta
def get_beta(etf_symbol):
    try:
        etf = yf.Ticker(etf_symbol)
        info = etf.info

        if "beta" in info and isinstance(info["beta"], (int, float)):
            return info["beta"], "standard"
        elif "beta5Year" in info and isinstance(info["beta5Year"], (int, float)):
            return info["beta5Year"], "5Y"
        elif "beta3Year" in info and isinstance(info["beta3Year"], (int, float)):
            return info["beta3Year"], "3Y"
        else:
            return "N/A", None
    except Exception as e:
        print(f"⚠️ Failed to fetch Beta for {etf_symbol}: {e}")
        return "N/A", None
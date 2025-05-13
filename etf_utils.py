# etf_utils.py

import yfinance as yf
import pandas as pd

def get_latest_price(etf_symbol):
    etf = yf.Ticker(etf_symbol)
    hist = etf.history(period="5d")
    return hist["Close"].iloc[-1]

def get_history(etf_symbol, period="3mo"):
    etf = yf.Ticker(etf_symbol)
    return etf.history(period=period)

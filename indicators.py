# indicators.py

import pandas_ta as ta

def compute_rsi(dataframe, length=14):
    rsi_series = ta.rsi(dataframe["Close"], length=length)
    return rsi_series

import yfinance as yf
import pandas as pd
import datetime as dt

def get_technical_indicators(etf_symbol):
    etf = yf.Ticker(etf_symbol)

    # Set the date range (last 1 year)
    end_date = dt.datetime.today()
    start_date = end_date - dt.timedelta(days=365)

    try:
        # Fetch historical data
        hist = etf.history(start=start_date, end=end_date)

        # Calculate simple moving averages
        hist['20d_SMA'] = hist['Close'].rolling(window=20).mean()
        hist['50d_SMA'] = hist['Close'].rolling(window=50).mean()
        hist['200d_SMA'] = hist['Close'].rolling(window=200).mean()

        # Get latest row
        latest = hist.iloc[-1]

        print(f"\n📊 Technical Indicators for {etf_symbol}\n")
        print(f"️️▪️ Close Price: ${latest['Close']:.2f}")
        print(f"▪️ 20-Day SMA: ${latest['20d_SMA']:.2f}")
        print(f"▪️ 50-Day SMA: ${latest['50d_SMA']:.2f}")
        print(f"▪️ 200-Day SMA: ${latest['200d_SMA']:.2f}")

    except Exception as e:
        print(f"⚠️ Failed to fetch technical indicators for {etf_symbol}: {e}")

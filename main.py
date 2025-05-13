# main.py

from config import ETF_LIST, BUY_ZONES
from etf_utils import get_latest_price, get_history
from indicators import compute_rsi
from news import get_energy_news

def analyze_etf(etf_symbol):
    print(f"\n=== {etf_symbol} ===")
    hist = get_history(etf_symbol)
    rsi = compute_rsi(hist)
    latest_price = hist["Close"].iloc[-1]
    latest_rsi = rsi.iloc[-1]

    # Default thresholds
    thresholds = BUY_ZONES.get(etf_symbol)

    print(f"Latest Price: ${latest_price:.2f}")
    print(f"Relative Strength Index (14): {latest_rsi:.2f}")

    # Buy zone analysis
    if latest_price <= thresholds["strong_buy"]:
        print(">>> 🟢🟢 Strong Buy Zone! Price deeply discounted.")
    elif latest_price <= thresholds["attractive"]:
        print(">>> 🟢 Attractive Buy Zone – potential opportunity.")
    elif latest_price <= thresholds["neutral"]:
        print(">>> ⚪ Neutral Zone – consider holding or small buys.")
    else:
        print(">>> 🔴 Price is high – consider waiting.")

    if latest_rsi < 30:
        print("🟢 Potential Buy Signal (RSI < 30)")
    elif latest_rsi > 70:
        print("🔴 Potential Sell Signal (RSI > 70)")

def main():
    print("📈 ETF Tracker\n")
    for symbol in ETF_LIST:
        analyze_etf(symbol)

    get_energy_news()

if __name__ == "__main__":
    main()

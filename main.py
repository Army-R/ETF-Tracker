# main.py

from config import ETF_LIST, OIL_ETF
from etf_utils import get_latest_price, get_history
from indicators import compute_rsi
from news import get_energy_news

def analyze_etf(etf_symbol):
    print(f"\n=== {etf_symbol} ===")
    hist = get_history(etf_symbol)
    rsi = compute_rsi(hist)
    latest_price = hist["Close"].iloc[-1]
    latest_rsi = rsi.iloc[-1]

    print(f"Latest Price: ${latest_price:.2f}")
    print(f"RSI (14): {latest_rsi:.2f}")

    if latest_rsi < 30:
        print("🟢 Potential Buy Signal (RSI < 30)")
    elif latest_rsi > 70:
        print("🔴 Potential Sell Signal (RSI > 70)")
    else:
        print("⚪ Neutral RSI")

def main():
    print("📈 ETF Tracker\n")
    for symbol in ETF_LIST:
        analyze_etf(symbol)

    try:
        uso_price = get_latest_price(OIL_ETF)
        print(f"\n🛢️ Oil ETF ({OIL_ETF}) Price: ${uso_price:.2f}")
    except:
        print("\n🛢️ Oil ETF price not available.")

    get_energy_news()

if __name__ == "__main__":
    main()

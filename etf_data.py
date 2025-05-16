# etf_data.py

from etf_utils import get_history, get_pe_ratio, get_beta
from indicators import compute_rsi
from prices import get_price_thresholds
from beta import interpret_beta

def analyze_etf(etf_symbol):
    thresholds = get_price_thresholds().get(etf_symbol)
    if not thresholds:
        print("⚠️ No thresholds found for this ETF.")
        return

    print(f"\n=== {etf_symbol} Analysis ===")

    hist = get_history(etf_symbol)
    if hist.empty:
        print("⚠️ No historical data available for this ETF.")
        return

    rsi = compute_rsi(hist)
    if rsi.empty:
        print("⚠️ Unable to compute RSI – not enough data.")
        return

    # Print latest price
    latest_price = hist["Close"].iloc[-1]
    print(f"💲 Latest Price: ${latest_price:.2f}")
    # Buy zone analysis
    if latest_price <= thresholds["strong_buy"]:
        print(">>> ⬅️⬅️  Strong Buy Zone! Price deeply discounted.")
    elif latest_price <= thresholds["attractive"]:
        print(">>> ⬅️  Attractive Buy Zone – potential opportunity.")
    elif latest_price <= thresholds["neutral"]:
        print(">>> ↔️  Neutral Zone – consider sell or small buys.")
    else:
        print(">>> ➡️  Attractive Sell Zone  – Price is high.")

    # Print Beta
    beta_value, beta_range = get_beta(etf_symbol)
    if beta_value != "N/A":
        label = f" ({beta_range})" if beta_range else ""
        print(f"Beta{label}: {beta_value:.2f}")
    interpret_beta(beta_value)

    # Print RSI Index
    latest_rsi = rsi.iloc[-1]
    print(f"Relative Strength Index (14 days): {latest_rsi:.2f}")
    if latest_rsi < 30:
        print("🟢 Potential Buy Signal (RSI < 30)")
    elif latest_rsi > 70:
        print("🔴 Potential Sell Signal (RSI > 70)")

    # Print PE Ratio
    latest_pe = get_pe_ratio(etf_symbol)
    print(f"PE Ratio (TTM): {latest_pe:.2f}")
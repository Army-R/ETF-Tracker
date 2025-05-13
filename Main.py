import yfinance as yf
import requests
from bs4 import BeautifulSoup
import pandas_ta as ta

# --- Define Buy Zones ---
BUY_ZONES = {
    "strong_buy": 70,
    "attractive": 77,
    "neutral": 88,
    "overbought": 92
}

# --- 1. Get XLE Price, Check Buy Zone, and RSI ---
def get_xle_status():
    xle = yf.Ticker("XLE")
    hist = xle.history(period="6mo")
    latest_price = hist["Close"].iloc[-1]

    # Calculate RSI (14-day)
    hist["RSI"] = ta.rsi(hist["Close"], length=14)
    latest_rsi = hist["RSI"].dropna().iloc[-1]

    # Display price info
    print(f"\nCurrent XLE Price: ${latest_price:.2f}")
    print(f"Relative Strength Index (14-day): {latest_rsi:.2f}")

    # Buy zone analysis
    if latest_price < BUY_ZONES["strong_buy"]:
        print(">>> Strong Buy Zone! Price deeply discounted.")
    elif latest_price < BUY_ZONES["attractive"]:
        print(">>> Attractive Buy Zone – potential opportunity.")
    elif latest_price < BUY_ZONES["neutral"]:
        print(">>> Neutral Zone – consider holding or small buys.")
    else:
        print(">>> Price is high – consider waiting.")

    if latest_rsi < 30:
        print(">>> RSI indicates OVERSOLD condition (good timing).")
    elif latest_rsi > 70:
        print(">>> RSI indicates OVERBOUGHT – caution advised.")

# --- 2. Get Crude Oil Price (via USO ETF) ---
def get_oil_price():
    uso = yf.Ticker("USO")
    oil_price = uso.history(period="1d")["Close"].iloc[-1]
    print(f"WTI Crude Proxy (USO): ${oil_price:.2f}")

# --- 3. Get Energy News Headlines ---
def get_energy_news():
    url = "https://finance.yahoo.com/sector/energy"
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.content, "html.parser")
        # Yahoo Finance articles are within 'li' tags with class 'js-stream-content'
        articles = soup.find_all("li", class_="js-stream-content")

        print("\nRecent Energy News Headlines:")
        count = 0
        for article in articles:
            link = article.find("a")
            if link and link.text:
                title = link.text.strip()
                href = link['href']
                if href.startswith("/"):
                    href = "https://finance.yahoo.com" + href
                print(f" - {title}\n   {href}")
                count += 1
            if count >= 5:
                break

    except Exception as e:
        print("Error fetching news:", e)

# --- Run the script ---
if __name__ == "__main__":
    print("=== XLE Tracker ===")
    get_xle_status()
    get_oil_price()
    get_energy_news()

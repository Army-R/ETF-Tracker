# config.py

ETF_LIST = [
    "XLE",  # The Energy Select Sector SPDR Fund
    "IHE", # iShares U.S. Pharmaceuticals ETF
    "IHAK", # iShares Cybersecurity and Tech ETF
]

# --- Define Buy Zones ---
BUY_ZONES = {
    "XLE": {
        "strong_buy": 70,
        "attractive": 77,
        "neutral": 88,
        "overbought": 92
    },
    "IHE": {
        "strong_buy": 63,
        "attractive": 67,
        "neutral": 71,
        "overbought": 74
    },
    "IHAK": {
        "strong_buy": 44,
        "attractive": 47,
        "neutral": 51,
        "overbought": 53
    }
}
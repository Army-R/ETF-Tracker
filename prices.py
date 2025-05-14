# prices.py

# --- Define Prices ---
def get_price_thresholds():
    return {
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

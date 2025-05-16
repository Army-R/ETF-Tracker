# related_data.py

from etf_utils import  get_latest_price
from etf_list import ETF_RELATED

def get_related_info(etf_symbol):
    # Link which extra data applies to which ETF
    related_map = {
        "XLE":[
            "CL=F",
            "NG=F",
            "DX=F",
            "XOM",
            "CVX",
            "COP"
        ],
        "IHE":[
            "^IXV",
            "XLV",
            "LLY",
            "JNJ"
        ],
        "IHAK":[
            "OKTA",
            "4704.T",
        ]
    }

    related = related_map.get(etf_symbol, [])
    if not related:
        return  # No related info

    for symbol in related:
        label = ETF_RELATED.get(symbol, symbol)
        try:
            price = get_latest_price(symbol)
            print(f"▪️ {label} ({symbol}) Price: ${price:.2f}")
        except Exception as e:
            print(f"⚠️ Failed to retrieve {label} ({symbol}) price: {e}")

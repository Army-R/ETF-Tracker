# news_router.py

from energy_news import get_energy_news
from pharma_news import get_pharma_news
from cybersecurity_news import get_cybersecurity_news

def get_related_news(etf_symbol):
    related_news = {
        "XLE": get_energy_news,
        "IHE": get_pharma_news,
        "IHAK": get_cybersecurity_news
    }

    news = related_news.get(etf_symbol)
    if not news:
        return
    if news:
        print("\n📰 Sector News")
        news()
    else:
        print("No news source configured for this ETF.")

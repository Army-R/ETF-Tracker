# energy_news.py

import requests
from bs4 import BeautifulSoup

def get_energy_news():
    url = "https://finance.yahoo.com/sector/energy"
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.content, "html.parser")
        articles = soup.find_all("li", class_="js-stream-content")

        print("Recent Energy News Headlines:")
        count = 0
        for article in articles:
            link = article.find("a")
            if link and link.text:
                title = link.text.strip()
                href = link["href"]
                if href.startswith("/"):
                    href = "https://finance.yahoo.com" + href
                print(f" - {title}\n   {href}")
                count += 1
            if count >= 5:
                break

    except Exception as e:
        print("Error fetching news:", e)

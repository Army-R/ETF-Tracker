# cybersecurity_news.py

import requests
from bs4 import BeautifulSoup

def get_cybersecurity_news():  # for IHAK
    url = "https://finance.yahoo.com/quote/HACK"  # Or another cyber ETF
    print("Recent Cybersecurity News Headlines:")


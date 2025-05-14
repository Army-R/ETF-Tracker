# pharma_new.py

import requests
from bs4 import BeautifulSoup

def get_pharma_news():  # for IHE
    url = "https://finance.yahoo.com/sector/healthcare"
    print("Recent Pharmaceutical News Headlines:")

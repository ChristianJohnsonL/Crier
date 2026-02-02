import json
import requests
from dotenv import load_dotenv
import os

def getHeadlines(url):
    try:

        response = requests.get(url)

        response.raise_for_status()

        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        print(f"An error occured: {e}")
        return None

load_dotenv()
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWS_API_KEY}"
headlines = getHeadlines(url)

titles = []
descriptions = []

titles = [a["title"] for a in headlines["articles"]]
descriptions = [a["description"] for a in headlines["articles"]]

print(titles)
print(descriptions)

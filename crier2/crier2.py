import requests
from dotenv import load_dotenv
import os
import json

def getHeadlines(url):
    try:

        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        titles = []
        descriptions = []

        
        titles = [a["title"] for a in data["articles"]]
        descriptions = [a["description"] for a in data["articles"]]

        return titles, descriptions
    
    except requests.exceptions.RequestException as e:
        print(f"an error occured: {e}")
        return None

def filterHeadlines(titles, descriptions, targets):

    targets = [t.lower() for t in targets]
    filteredTitles = []
    filteredDescriptions = []

    for title, desc in zip(titles,descriptions):
        title_lc = title.lower()

        if any(t in title_lc for t in targets):
            continue
        filteredTitles.append(title)
        filteredDescriptions.append(desc)

    return filteredTitles, filteredDescriptions

load_dotenv()
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWS_API_KEY}"
targets = ["tmz", "basketball"] 

titles, descriptions = getHeadlines(url)

print(titles, "\n")
print(descriptions, "\n")

filteredTitles, filteredDescriptions = filterHeadlines(titles, descriptions, targets)
print(filteredTitles, "\n")
print(filteredDescriptions, "\n")





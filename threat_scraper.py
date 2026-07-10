import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

URL = "https://thehackernews.com/"

print("=" * 50)
print(" THREAT INTELLIGENCE WEB SCRAPER ")
print("=" * 50)

try:
    response = requests.get(URL, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    headlines = []

    # Current Hacker News article titles
    for article in soup.find_all("h2")[:10]:
        title = article.get_text(strip=True)
        if title:
            headlines.append(title)

    if not headlines:
        print("No headlines found. The website layout may have changed.")
    else:
        print("\nLatest Security Headlines\n")

        for i, title in enumerate(headlines, 1):
            print(f"{i}. {title}")

        df = pd.DataFrame({
            "Headline": headlines,
            "Date": [datetime.now()] * len(headlines)
        })

        df.to_csv("results.csv", index=False)

        print("\nResults saved to results.csv")

except requests.RequestException as e:
    print("Network Error:", e)

except Exception as e:
    print("Error:", e)
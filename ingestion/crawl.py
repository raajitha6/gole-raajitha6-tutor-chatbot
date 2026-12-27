import requests
import time
import json
from bs4 import BeautifulSoup
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser

URLS = [
    "https://www.esetu.in/gole-knowledge-base/fundamentals-of-the-gole-number-system",
    "https://www.esetu.in/gole-knowledge-base/how-to-pronounce-gole-numbers",
    "https://www.esetu.in/gole-knowledge-base/how-to-write-gole-numbers",
    "https://www.esetu.in/gole-knowledge-base/mathematical-foundations-of-gole",
    "https://www.esetu.in/gole-knowledge-base/gole-for-students",
]

BASE_URL = "https://www.esetu.in"
USER_AGENT = "GoleTutorResearchBot/1.0"

# Check the site's crawling rules.
robots = RobotFileParser()
robots.set_url(f"{BASE_URL}/robots.txt")
robots.read()

session = requests.Session()
session.headers.update({"User-Agent": USER_AGENT})

pages = []

for url in URLS:
    if not robots.can_fetch(USER_AGENT, url):
        print("Blocked by robots.txt:", url)
        continue

    try:
        response = session.get(url, timeout=30)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "lxml")
        article = soup.select_one("article.kb-article")

        if not article:
            print("Article not found:", url)
            continue

        title = (
            article.find("h1").get_text(" ", strip=True)
            if article.find("h1")
            else soup.title.get_text(" ", strip=True)
        )

        # Remove elements that aren't part of the article text.
        for element in article.select("script, style, nav, button"):
            element.decompose()

        content = article.get_text("\n", strip=True)

        pages.append({
            "url": url,
            "title": title,
            "content": content
        })

        print(f"Collected: {title} | {len(content)} characters")

    except requests.RequestException as error:
        print(f"Failed: {url} | {error}")

    time.sleep(1.5)

# Save extracted pages.
with open("data/raw_pages.json", "w", encoding="utf-8") as file:
    json.dump(pages, file, indent=2, ensure_ascii=False)

print(f"\nTotal pages collected: {len(pages)}")
print("Saved to data/raw_pages.json")

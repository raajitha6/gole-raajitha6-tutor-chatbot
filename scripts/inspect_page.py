import requests
from bs4 import BeautifulSoup

url = "https://www.esetu.in/gole-knowledge-base/fundamentals-of-the-gole-number-system"

response = requests.get(
    url,
    headers={"User-Agent": "GoleTutorResearchBot/1.0"},
    timeout=20
)

print("Status:", response.status_code)

soup = BeautifulSoup(response.text, "lxml")

print("\nTitle:", soup.title.get_text(strip=True) if soup.title else "Not found")

print("\nMain content candidates:")
for tag in soup.find_all(["main", "article"]):
    print(tag.name, tag.get("class"), tag.get("id"))

print("\nHeadings:")
for heading in soup.find_all(["h1", "h2", "h3"]):
    print(heading.name, heading.get_text(" ", strip=True))

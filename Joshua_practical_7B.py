import requests
from bs4 import BeautifulSoup

print("Name : Joshua")
print("Roll no : S072")

url = "https://en.wikipedia.org/wiki/Neymar"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
}
response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

print("\n--- First 3 Paragraphs ---")
paragraphs = soup.find_all("p")
valid_paragraphs = [p.get_text(strip=True) for p in paragraphs if p.get_text(strip=True)]
for i, text in enumerate(valid_paragraphs[:3], 1):
    print(f"{i}. {text}")

print("\n--- Image URLs ---")
for img in soup.find_all("img"):
    src = img.get("src")
    if src:
        if src.startswith("//"):
            src = "https:" + src
        print("Image Src:", src)

all_links = soup.find_all("a")
print(f"\nTotal number of links (<a>): {len(all_links)}")

print("\n--- Headings (h1, h2, h3) ---")
headings = soup.find_all(["h1", "h2", "h3"])
for h in headings:
    print(f"[{h.name.upper()}] {h.get_text(strip=True)}")

print("\n--- Available Languages ---")
lang_items = soup.find_all("li", class_=lambda x: x and "interlanguage-link" in x)
if lang_items:
    languages = [li.get_text(strip=True) for li in lang_items]
    print(", ".join(languages))
else:
    print("No language elements found with default selector.")

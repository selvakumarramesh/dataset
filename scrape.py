import requests
from bs4 import BeautifulSoup
import json

url = "http://www.sangathamizh.com/10paddu/10paddu-thirumurugatrupadai-%E0%AE%A4%E0%AE%BF%E0%AE%B0%E0%AF%81%E0%AE%AE%E0%AF%81%E0%AE%B0%E0%AF%81%E0%AE%95%E0%AE%BE%E0%AE%B1%E0%AF%8D%E0%AE%B1%E0%AF%81%E0%AE%AA%E0%AF%8D%E0%AE%AA%E0%AE%9F%E0%AF%88.html"

response = requests.get(url)
response.encoding = "utf-8"   # ensure Tamil text is read properly

soup = BeautifulSoup(response.text, "html.parser")

data = []

# loop through all centerContent divs
for div in soup.select("div#centerSection div#centerContent"):
    sub_header = div.select_one("div#sub-header")
    if not sub_header:
        continue

    # title
    sub_header = div.select_one("div#sub-header")
    if sub_header:
        # remove <a> if present
        for a in sub_header.find_all("a"):
            a.decompose()
        title = sub_header.get_text(strip=True)
    else:
        title = ""

    # content
    content_div = div.select_one("div#p1")
    if content_div:
        # Replace <br> with newlines
        content = content_div.get_text(" ", strip=True)
        
    else:
        content = ""

    # explanation
    explanation = ""
    porulurai_h4 = div.find("h4", string="பொருளுரை:")
    if porulurai_h4:
        p_tag = porulurai_h4.find_next("p")
        if p_tag:
            explanation = p_tag.get_text(" ", strip=True)

    if title or content or explanation:
        data.append({
            "title": title,
            "content": content,
            "explanation": explanation
        })

# save to json
with open("output.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Scraping complete! Data saved to output.json")

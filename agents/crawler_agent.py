import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

def crawl_urls(urls, max_pages=15):
    visited = set()
    pages = []

    for base_url in urls:
        domain = urlparse(base_url).netloc
        queue = [base_url]

        while queue and len(pages) < max_pages:
            current_url = queue.pop(0)

            if current_url in visited:
                continue

            try:
                response = requests.get(current_url, timeout=10)
                if response.status_code != 200:
                    continue

                soup = BeautifulSoup(response.text, "lxml")

                # Remove scripts & styles
                for tag in soup(["script", "style", "nav", "footer", "header"]):
                    tag.decompose()

                text = soup.get_text(separator=" ", strip=True)

                pages.append({
                    "url": current_url,
                    "content": text
                })

                visited.add(current_url)

                # Collect internal links
                for link in soup.find_all("a", href=True):
                    full_url = urljoin(current_url, link["href"])
                    if domain in full_url and full_url not in visited:
                        queue.append(full_url)

            except Exception:
                continue

    return pages

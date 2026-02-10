from bs4 import BeautifulSoup

UNWANTED_TAGS = [
    "script", "style", "noscript", "svg",
    "header", "footer", "nav"
]

UNWANTED_KEYWORDS = [
    "related", "recommended", "you may also",
    "similar products", "other models",
    "compare", "carousel"
]


def prune_html(html: str) -> str:
    soup = BeautifulSoup(html, "lxml")

    # Remove unwanted tags
    for tag in UNWANTED_TAGS:
        for el in soup.find_all(tag):
            el.decompose()

    # Remove sections containing unwanted keywords
    for el in soup.find_all(["section", "div"]):
        text = el.get_text(" ", strip=True).lower()
        if any(k in text for k in UNWANTED_KEYWORDS):
            el.decompose()

    # Heuristic: keep only the main content area if possible
    main = soup.find("main")
    if main:
        soup = main

    return str(soup)

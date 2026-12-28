"""Shared text extraction. verses(html) -> list of text blocks from a vedic.study / generic page."""
from bs4 import BeautifulSoup
def blocks(html, drop=("script","style","nav","header","footer","noscript","svg")):
    s=BeautifulSoup(html,"lxml")
    for t in s(list(drop)): t.decompose()
    m=s.find("main") or s.body or s
    return [l.strip() for l in m.get_text("\n").split("\n") if l.strip()]

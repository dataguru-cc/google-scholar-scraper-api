"""Google Scholar scraper API: DataGuru Python SDK example.

Runs DataGuru's Google Scholar APIs and prints the JSON they return:
  - Google Scholar Article Search: $0.006 per successful request ($6.00 per 1,000)
  - Google Scholar Author Details: $0.0053 per successful request ($5.30 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py googlescholar-article-search
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def googlescholar_article_search(dg):
    """Google Scholar Article Search: Search Google Scholar by keyword and get matching articles, books and citations with authors and their profile ids, publication venue, year, snippet, citation count, related and version links, and full-text PDF/HTML links."""
    return dg.call(
        "googlescholar-article-search",
        query="attention is all you need",
    )


def googlescholar_author_details(dg):
    """Google Scholar Author Details: Get a researcher's Google Scholar profile, including affiliation, verified email domain, homepage, research interests, citation count, h-index and i10-index, citations per year, co-authors and publications with citation counts."""
    return dg.call(
        "googlescholar-author-details",
        author_url="https://scholar.google.com/citations?user=JicYPdAAAAAJ",
    )


EXAMPLES = {
    "googlescholar-article-search": googlescholar_article_search,
    "googlescholar-author-details": googlescholar_author_details,
}
DEFAULT = ['googlescholar-article-search', 'googlescholar-author-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")

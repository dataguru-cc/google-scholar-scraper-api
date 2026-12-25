# Google Scholar Scraper API

Scrape Google Scholar with a JSON API. This repo has working Python examples for DataGuru's Google Scholar scraper APIs: Google Scholar Article Search and Google Scholar Author Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0053 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Google Scholar APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Google Scholar Article Search](#google-scholar-article-search) | Search Google Scholar by keyword and get matching articles, books and citations with authors and their profile ids, publication venue, year, snippet, citation count, related and version links, and full-text PDF/HTML links. | $0.006 | [https://dataguru.cc/apis/googlescholar-article-search/](https://dataguru.cc/apis/googlescholar-article-search/) |
| [Google Scholar Author Details](#google-scholar-author-details) | Get a researcher's Google Scholar profile, including affiliation, verified email domain, homepage, research interests, citation count, h-index and i10-index, citations per year, co-authors and publications with citation counts. | $0.0053 | [https://dataguru.cc/apis/googlescholar-author-details/](https://dataguru.cc/apis/googlescholar-author-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/google-scholar-scraper-api.git
cd google-scholar-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py googlescholar-article-search
```

## Examples

Every example covers all 2 Google Scholar APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O google-scholar.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Google Scholar Article Search

Search Google Scholar by keyword and get matching articles, books and citations with authors and their profile ids, publication venue, year, snippet, citation count, related and version links, and full-text PDF/HTML links.

- Endpoint: `POST https://api.dataguru.cc/api/v1/googlescholar/articles/search`
- Price: $0.006 per successful request ($6.00 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/googlescholar-article-search/
- Documentation: https://dataguru.cc/documentation/googlescholar-article-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of results to return (1-20). Default: `10`. |
| `page` | integer | no | Results page (each page holds up to `limit` results). Default: `1`. |
| `query` | string | yes | Search keywords, a title or an author, e.g. "attention is all you need". |
| `year_from` | integer | no | Only return works published in or after this year, e.g. 2020. |
| `year_to` | integer | no | Only return works published in or before this year, e.g. 2024. |

**Response fields:** `query`, `page`, `year_from`, `year_to`, `search_url`, `total_results`, `has_next_page`, `result_count`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/googlescholar/articles/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "attention is all you need"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "attention is all you need",
  "page": 1,
  "year_from": 2017,
  "year_to": 2024,
  "search_url": "https://scholar.google.com/scholar?hl=en&q=attention+is+all+you+need&num=10&as_ylo=2017&as_yhi=2024",
  "total_results": 17000,
  "has_next_page": true,
  "result_count": 10,
  "results": [
    {
      "position": 1,
      "result_id": "5Gohgn6QFikJ",
      "title": "Attention is all you need",
      "url": "https://proceedings.neurips.cc/paper_files/paper/7181-attention-is",
      "type": null,
      "authors": [
        {
          "name": "A Vaswani",
          "author_id": "oR9sCGYAAAAJ",
          "profile_url": "https://scholar.google.com/citations?user=oR9sCGYAAAAJ&hl=en"
        },
        {
          "name": "N Shazeer",
          "author_id": "wsGvgA8AAAAJ",
          "profile_url": "https://scholar.google.com/citations?user=wsGvgA8AAAAJ&hl=en"
        }
      ],
      "byline": "A Vaswani, N Shazeer, N Parmar… - Advances in neural …, 2017 - proceedings.neurips.cc",
      "publication": "Advances in neural …",
      "year": 2017,
      "source": "proceedings.neurips.cc",
      "snippet": "… to attend to all positions in the decoder up to and including that position. We need to prevent … We implement this inside of scaled dot-product attention by masking out (setting to −∞)",
      "cited_by_count": 289497,
      "cited_by_url": "https://scholar.google.com/scholar?cites=2960712678066186980&as_sdt=2005&sciodt=0,5&hl=en",
      "cites_id": "2960712678066186980",
      "cluster_id": "2960712678066186980",
      "related_articles_url": "https://scholar.google.com/scholar?q=related:5Gohgn6QFikJ:scholar.google.com/&scioq=attention+is+all+you+need&hl=en&as_sdt=0,5&as_ylo=2017&as_yhi=2024",
      "versions_count": 26,
      "versions_url": "https://scholar.google.com/scholar?cluster=2960712678066186980&hl=en&as_sdt=0,5&as_ylo=2017&as_yhi=2024",
      "resources": [
        {
          "file_format": "PDF",
          "domain": "neurips.cc",
          "url": "https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf?src_trk=em66c5166b7bad47.12959706424423622"
        }
      ]
    },
    {
      "position": 3,
      "result_id": "D1xX6ZDIyDIJ",
      "title": "Hopfield networks is all you need",
      "url": "https://arxiv.org/abs/2008.02217",
      "type": null,
      "authors": [
        {
          "name": "H Ramsauer",
          "author_id": "N9fjFCUAAAAJ",
          "profile_url": "https://scholar.google.com/citations?user=N9fjFCUAAAAJ&hl=en"
        },
        {
          "name": "B Schäfl",
          "author_id": "v-p4TbEAAAAJ",
          "profile_url": "https://scholar.google.com/citations?user=v-p4TbEAAAAJ&hl=en"
        }
      ],
      "byline": "H Ramsauer, B Schäfl, J Lehner, P Seidl… - arXiv preprint arXiv …, 2020 - arxiv.org",
      "publication": "arXiv preprint arXiv …",
      "year": 2020,
      "source": "arxiv.org",
      "snippet": "… We first define what we mean by storing and retrieving patterns using a modern Hopfield … In contrast to the these binary modern Hopfield networks, we focus on modern Hopfield",
      "cited_by_count": 1379,
      "cited_by_url": "https://scholar.google.com/scholar?cites=3659395221954190351&as_sdt=2005&sciodt=0,5&hl=en",
      "cites_id": "3659395221954190351",
      "cluster_id": "3659395221954190351",
      "related_articles_url": "https://scholar.google.com/scholar?q=related:D1xX6ZDIyDIJ:scholar.google.com/&scioq=attention+is+all+you+need&hl=en&as_sdt=0,5&as_ylo=2017&as_yhi=2024",
      "versions_count": 7,
      "versions_url": "https://scholar.google.com/scholar?cluster=3659395221954190351&hl=en&as_sdt=0,5&as_ylo=2017&as_yhi=2024",
      "resources": [
        {
          "file_format": "PDF",
          "domain": "arxiv.org",
          "url": "https://arxiv.org/pdf/2008.02217"
        }
      ]
    },
    {
      "position": 9,
      "result_id": "XgA0_X3oveMJ",
      "title": "Attention is all you need study notes",
      "url": null,
      "type": "CITATION][C",
      "authors": [
        {
          "name": "A Vaswani",
          "author_id": "oR9sCGYAAAAJ",
          "profile_url": "https://scholar.google.com/citations?user=oR9sCGYAAAAJ&hl=en"
        },
        {
          "name": "N Shazeer",
          "author_id": "wsGvgA8AAAAJ",
          "profile_url": "https://scholar.google.com/citations?user=wsGvgA8AAAAJ&hl=en"
        }
      ],
      "byline": "A Vaswani, N Shazeer, N Parmar, J Uszkoreit, L Jones… - Attention Is All You Need …, 2023",
      "publication": "Attention Is All You Need …",
      "year": 2023,
      "source": null,
      "snippet": null,
      "cited_by_count": 10,
      "cited_by_url": "https://scholar.google.com/scholar?cites=16410528245024555102&as_sdt=2005&sciodt=0,5&hl=en",
      "cites_id": "16410528245024555102",
      "cluster_id": "16410528245024555102",
      "related_articles_url": "https://scholar.google.com/scholar?q=related:XgA0_X3oveMJ:scholar.google.com/&scioq=attention+is+all+you+need&hl=en&as_sdt=0,5&as_ylo=2017&as_yhi=2024",
      "versions_count": null,
      "versions_url": null,
      "resources": []
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Scholar Article Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Google Scholar Author Details

Get a researcher's Google Scholar profile, including affiliation, verified email domain, homepage, research interests, citation count, h-index and i10-index, citations per year, co-authors and publications with citation counts.

- Endpoint: `POST https://api.dataguru.cc/api/v1/googlescholar/authors/details`
- Price: $0.0053 per successful request ($5.30 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/googlescholar-author-details/
- Documentation: https://dataguru.cc/documentation/googlescholar-author-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `author_url` | string | yes | Google Scholar profile URL (e.g. https://scholar.google.com/citations?user=JicYPdAAAAAJ) or the 12-character author id. |
| `limit` | integer | no | Maximum number of publications to return (1-100). Default: `20`. |
| `sort` | string | no | Publication order - cited (most cited first), year (newest first) or title. Default: `cited`. Allowed: `cited`, `year`, `title`. |

**Response fields:** `author_id`, `name`, `profile_url`, `affiliation`, `organization`, `email_domain`, `homepage`, `photo`, `interests`, `metrics`, `citations_per_year`, `co_authors`, `sort`, `publication_count`, `publications`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/googlescholar/authors/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"author_url": "https://scholar.google.com/citations?user=JicYPdAAAAAJ"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "author_id": "JicYPdAAAAAJ",
  "name": "Geoffrey Hinton",
  "profile_url": "https://scholar.google.com/citations?user=JicYPdAAAAAJ&hl=en",
  "affiliation": "Emeritus Prof. Computer Science, University of Toronto",
  "organization": {
    "name": "University of Toronto",
    "org_id": "8515235176732148308",
    "url": "https://scholar.google.com/citations?view_op=view_org&hl=en&org=8515235176732148308"
  },
  "email_domain": "cs.toronto.edu",
  "homepage": "http://www.cs.toronto.edu/~hinton",
  "photo": "https://scholar.googleusercontent.com/citations?view_op=medium_photo&user=JicYPdAAAAAJ&citpid=2",
  "interests": [
    {
      "name": "machine learning",
      "url": "https://scholar.google.com/citations?view_op=search_authors&hl=en&mauthors=label:machine_learning"
    },
    {
      "name": "psychology",
      "url": "https://scholar.google.com/citations?view_op=search_authors&hl=en&mauthors=label:psychology"
    },
    {
      "name": "artificial intelligence",
      "url": "https://scholar.google.com/citations?view_op=search_authors&hl=en&mauthors=label:artificial_intelligence"
    }
  ],
  "metrics": {
    "recent_since_year": 2021,
    "citations": {
      "all": 1125746,
      "recent": 657768
    },
    "h_index": {
      "all": 197,
      "recent": 134
    },
    "i10_index": {
      "all": 559,
      "recent": 410
    }
  },
  "citations_per_year": [
    {
      "year": 1990,
      "citations": 3494
    },
    {
      "year": 1991,
      "citations": 3780
    },
    {
      "year": 1992,
      "citations": 4161
    }
  ],
  "co_authors": [
    {
      "name": "Terrence Sejnowski",
      "author_id": "m1qAiOUAAAAJ",
      "affiliation": "Francis Crick Professor, Salk Institute, Distingished Professor, UC San Diego",
      "email_domain": "salk.edu",
      "profile_url": "https://scholar.google.com/citations?user=m1qAiOUAAAAJ&hl=en"
    },
    {
      "name": "George E. Dahl",
      "author_id": "ghbWy-0AAAAJ",
      "affiliation": "Google Inc.",
      "email_domain": "google.com",
      "profile_url": "https://scholar.google.com/citations?user=ghbWy-0AAAAJ&hl=en"
    },
    {
      "name": "Vinod Nair",
      "author_id": "RnoIxUwAAAAJ",
      "affiliation": "Research Scientist, DeepMind",
      "email_domain": "google.com",
      "profile_url": "https://scholar.google.com/citations?user=RnoIxUwAAAAJ&hl=en"
    }
  ],
  "publications": [
    {
      "position": 1,
      "title": "Imagenet classification with deep convolutional neural networks",
      "citation_id": "JicYPdAAAAAJ:VN7nJs4JPk0C",
      "url": "https://scholar.google.com/citations?view_op=view_citation&hl=en&user=JicYPdAAAAAJ&citation_for_view=JicYPdAAAAAJ%3AVN7nJs4JPk0C",
      "authors": "A Krizhevsky, I Sutskever, GE Hinton",
      "publication": "Advances in neural information processing systems 25",
      "year": 2012,
      "cited_by_count": 204442,
      "cited_by_url": "https://scholar.google.com/scholar?oi=bibs&hl=en&cites=2071317309766942398,1036029811429977192,13351982974043817797,1245391189097672202"
    },
    {
      "position": 2,
      "title": "Deep learning",
      "citation_id": "JicYPdAAAAAJ:C-SEpTPhZ1wC",
      "url": "https://scholar.google.com/citations?view_op=view_citation&hl=en&user=JicYPdAAAAAJ&citation_for_view=JicYPdAAAAAJ%3AC-SEpTPhZ1wC",
      "authors": "Y LeCun, Y Bengio, G Hinton",
      "publication": "Nature 521 (7553), 436-44",
      "year": 2015,
      "cited_by_count": 125850,
      "cited_by_url": "https://scholar.google.com/scholar?oi=bibs&hl=en&cites=5362332738201102290"
    },
    {
      "position": 3,
      "title": "Visualizing data using t-SNE",
      "citation_id": "JicYPdAAAAAJ:ZeXyd9-uunAC",
      "url": "https://scholar.google.com/citations?view_op=view_citation&hl=en&user=JicYPdAAAAAJ&citation_for_view=JicYPdAAAAAJ%3AZeXyd9-uunAC",
      "authors": "L van der Maaten, G Hinton",
      "publication": "Journal of Machine Learning Research 9 (Nov), 2579-2605",
      "year": 2008,
      "cited_by_count": 74349,
      "cited_by_url": "https://scholar.google.com/scholar?oi=bibs&hl=en&cites=487516874590466294,14270678001885118036,14096551975606545794,2979844096647099108,3174238712392571589,2839634327124015288"
    }
  ],
  "sort": "cited",
  "publication_count": 20,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Scholar Author Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).

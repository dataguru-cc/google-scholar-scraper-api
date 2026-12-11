# Google Scholar Scraper API

Scrape Google Scholar with a JSON API. This repo has working Python examples for DataGuru's Google Scholar scraper APIs: Google Scholar Article Search and Google Scholar Author Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.02 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Google Scholar APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Google Scholar Article Search](#google-scholar-article-search) | Search Google Scholar by keyword and get matching articles, books and citations with authors and their profile ids, publication venue, year, snippet, citation count, related and version links, and full-text PDF/HTML links. | $0.02 | [https://dataguru.cc/apis/googlescholar-article-search/](https://dataguru.cc/apis/googlescholar-article-search/) |
| [Google Scholar Author Details](#google-scholar-author-details) | Get a researcher's Google Scholar profile, including affiliation, verified email domain, homepage, research interests, citation count, h-index and i10-index, citations per year, co-authors and publications with citation counts. | $0.02 | [https://dataguru.cc/apis/googlescholar-author-details/](https://dataguru.cc/apis/googlescholar-author-details/) |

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
- Price: $0.02 per successful request ($20.00 per 1,000)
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
  "query": "string",
  "page": 0,
  "year_from": 0,
  "year_to": 0,
  "search_url": "https://example.com/...",
  "total_results": 0,
  "has_next_page": false,
  "result_count": 0,
  "results": [
    {
      "position": 0,
      "result_id": "1234567890",
      "title": "string",
      "url": "https://example.com/...",
      "type": "string",
      "authors": [
        {
          "name": "string",
          "author_id": "1234567890",
          "profile_url": "https://example.com/..."
        }
      ],
      "byline": "string",
      "publication": "string",
      "year": 0,
      "source": "string",
      "snippet": "string",
      "cited_by_count": 0,
      "cited_by_url": "https://example.com/...",
      "cites_id": "1234567890",
      "cluster_id": "1234567890",
      "related_articles_url": "https://example.com/...",
      "versions_count": 0,
      "versions_url": "https://example.com/...",
      "resources": [
        {
          "file_format": "string",
          "domain": "string",
          "url": "https://example.com/..."
        }
      ]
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
- Price: $0.02 per successful request ($20.00 per 1,000)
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
  "author_id": "1234567890",
  "name": "string",
  "profile_url": "https://example.com/...",
  "affiliation": "string",
  "organization": {
    "name": "string",
    "org_id": "1234567890",
    "url": "https://example.com/..."
  },
  "email_domain": "user@example.com",
  "homepage": "string",
  "photo": "string",
  "interests": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "metrics": {
    "recent_since_year": 0,
    "citations": {
      "all": 0,
      "recent": 0
    },
    "h_index": {
      "all": 0,
      "recent": 0
    },
    "i10_index": {
      "all": 0,
      "recent": 0
    }
  },
  "citations_per_year": [
    {
      "year": 0,
      "citations": 0
    }
  ],
  "co_authors": [
    {
      "name": "string",
      "author_id": "1234567890",
      "affiliation": "string",
      "email_domain": "user@example.com",
      "profile_url": "https://example.com/..."
    }
  ],
  "sort": "cited",
  "publication_count": 0,
  "publications": [
    {
      "position": 0,
      "title": "string",
      "citation_id": "1234567890",
      "url": "https://example.com/...",
      "authors": "string",
      "publication": "string",
      "year": 0,
      "cited_by_count": 0,
      "cited_by_url": "https://example.com/..."
    }
  ],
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).

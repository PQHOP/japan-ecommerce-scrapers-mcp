---
title: "How to Extract BOOTH.pm VRChat 3D Avatars & DLsite Exact Unit Sales Data via Python & MCP (2026)"
published: true
tags: python, webscraping, mcp, gamedev
canonical_url: https://jpdata-api.pages.dev/guides/booth-pm-dlsite-creator-data
---

If you build tools for **VRChat creators**, **VTuber studios**, **indie game publishers**, or **3D asset analytics**, two Japanese marketplaces dominate the entire global creator economy:

1. **BOOTH.pm** (by Pixiv) — the #1 marketplace for VRChat 3D avatars, clothing, shaders, Live2D models, and indie creator goods.
2. **DLsite (`dlsite.com`)** — Japan's largest indie game, voice/ASMR, and doujin digital store — uniquely exposing **exact unit download counts (`dl_count`)** and **wishlist counts**.

Scraping both platforms cleanly used to mean wrestling with Japanese character encodings, Vue/React embedded JSON props on `*.booth.pm` shop subdomains, batch AJAX endpoints on DLsite, and rate limits.

In this guide, I'll show you how to query structured JSON data from **both BOOTH.pm and DLsite in under 8 seconds** using Python or a **Model Context Protocol (MCP)** server inside Claude Desktop / Cursor — with **zero headless browser overhead** and **no monthly subscription fees**.

---

## 1. Extracting BOOTH.pm VRChat 3D Avatars, Creator Shops & Wishlist Counts

You can query BOOTH.pm by keyword, category, **creator shop subdomain (`https://<shop>.booth.pm/`)**, or direct item URL using [`dot888/booth-pm-japan-scraper`](https://apify.com/dot888/booth-pm-japan-scraper).

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("dot888/booth-pm-japan-scraper").call(run_input={
    "queries": ["vrchat"],
    "maxItemsPerQuery": 60,
    "sortBy": "wish_lists",   # "popular", "new", "wish_lists", "price_asc", "price_desc"
    "language": "en",         # "en" or "ja"
    "includeDetails": True,   # Adds wishListsCount, publishedAt, tags & variations
})

for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(f"¥{item['priceJpy']:,} | ♥ {item.get('wishListsCount')} | {item['name']} — {item['shopName']}")
```

### Real Output Sample
```json
{
  "itemId": "6106863",
  "name": "オリジナル3Dモデル「しなの」",
  "url": "https://booth.pm/en/items/6106863",
  "priceJpy": 6000,
  "wishListsCount": 54071,
  "category": "3D Characters",
  "shopName": "ポンデロニウム研究所",
  "eventName": "VRChat即売会",
  "badges": ["VRChat"]
}
```

---

## 2. Tracking Exact Indie Game & ASMR Sales Revenue on DLsite

Unlike Steam (where sales numbers must be estimated from review counts), **DLsite exposes exact unit sales (`dlCount`) and wishlist counts** via its native batch JSON endpoint.

With [`dot888/dlsite-japan-scraper`](https://apify.com/dot888/dlsite-japan-scraper), you can pull **100 works per page** along with automatically calculated `estimatedGrossRevenueJpy` and a full market `SUMMARY`:

```python
run = client.actor("dot888/dlsite-japan-scraper").call(run_input={
    "queries": ["RPG", "ASMR"],
    "site": "home",           # "home", "eng", "girls", "soft", "comic"
    "sortBy": "dl_d",         # Best-selling first
    "maxItemsPerQuery": 100,
})

summary = client.key_value_store(run["defaultKeyValueStoreId"]).get_record("SUMMARY")["value"]
print("Total Observed Downloads:", f"{summary['totalDownloadsObserved']:,}")
print("Total Estimated Market Gross (JPY):", f"¥{summary['totalEstimatedGrossRevenueJpy']:,}")
```

In a live test of just 100 works for `"RPG"` on `home`, this returned **1,278,260 observed downloads** and **¥1.78 billion JPY** in estimated gross sales in **8 seconds**.

---

## 3. Connect BOOTH.pm & DLsite Directly to Claude Desktop / Cursor (MCP)

Both scrapers work out of the box with the official Apify MCP server:

```json
{
  "mcpServers": {
    "japan-creator-data": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "dot888/booth-pm-japan-scraper,dot888/dlsite-japan-scraper"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

---

## Open-Source Starter Kit & Interactive Code Generator
- **GitHub Starter Kit (Python, Node.js, MCP):** https://github.com/PQHOP/japan-ecommerce-scrapers-mcp
- **Interactive API & MCP Code Generator:** https://jpdata-api.pages.dev/
- **BOOTH.pm Actor:** https://apify.com/dot888/booth-pm-japan-scraper
- **DLsite Actor:** https://apify.com/dot888/dlsite-japan-scraper

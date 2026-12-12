---
title: "Automating Japan Retro Tech, Vintage Guitar & Collectibles Arbitrage (HardOff, Digimart, Mercari & Yahoo! Auctions API)"
published: true
tags: python, ecommerce, webscraping, api
canonical_url: https://jpdata-api.pages.dev/guides/japan-retro-tech-guitar-arbitrage
---

With the yen still historically attractive for international buyers, **cross-border Japan arbitrage** has exploded across four major verticals:

1. **Retro Games, Cameras & Audio:** **HardOff NetMall (`netmall.hardoff.co.jp`)** — 900+ stores across Japan grading every item (`N`, `S`, `A`, `B`, `C`, `JUNK`).
2. **Vintage Guitars, Pedals & Synths:** **Digimart (`digimart.net`)** — Fender Japan, Gibson Custom Shop, Ibanez, Roland, Korg & Boss dealers nationwide.
3. **Pokémon TCG, Watches & Streetwear:** **Mercari Japan (`jp.mercari.com`)** & **Yahoo! Auctions Japan (`auctions.yahoo.co.jp`)** — both live listings AND real **sold-out price comps**.

Manually refreshing four Japanese sites every day doesn't scale. Here is how to pull structured JSON across all four platforms in Python — **100% browserless**, pay-per-event only (from **\$1.50/1,000**), with automatic median/percentile price analytics.

---

## 1. Monitor HardOff NetMall Used Tech & Retro Games (`N/S/A/B/C/JUNK`)

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("dot888/hardoff-netmall-japan-scraper").call(run_input={
    "queries": ["nintendo", "sony walkman"],
    "maxItemsPerQuery": 60,
    "sortBy": "new",
    "excludeJunk": True,
})

for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(f"[{item['conditionRank']}] ¥{item['priceJpy']:,} | {item['fullTitle']} — {item['url']}")
```

---

## 2. Scan Digimart Japan for Underpriced Vintage Guitars & Synths

[`dot888/digimart-japan-scraper`](https://apify.com/dot888/digimart-japan-scraper) scrapes **50 instruments per page**, extracting regular vs. sale JPY price, discount %, condition rank (`B+`, `A`, `S`), **manufacture year**, and music shop name:

```python
run = client.actor("dot888/digimart-japan-scraper").call(run_input={
    "queries": ["fender japan", "roland juno"],
    "maxItemsPerQuery": 50,
    "condition": "used",
    "onSaleOnly": True,
})

for g in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(f"¥{g['priceJpy']:,} ({g.get('discountPercent', 0)}% OFF) | {g.get('manufactureYear')} | Rank {g.get('conditionRank')} | {g['title']}")
```

---

## 3. Benchmark Real Sold Comps on Mercari Japan & Yahoo! Auctions

Before buying any item from HardOff or Digimart, compare against real **sold prices** on Mercari Japan (`$1.50/1,000`) and Yahoo! Auctions Japan (`mode: "both"`):

```python
ya = client.actor("dot888/yahoo-auctions-japan-scraper").call(run_input={
    "queries": ["pokemon"],
    "mode": "both",  # Active + Sold closedsearch in one run!
    "maxItemsPerQuery": 100,
})
summary = client.key_value_store(ya["defaultKeyValueStoreId"]).get_record("SUMMARY")["value"]
print("Active Median JPY:", summary["activePriceStats"]["medianJpy"])
print("Sold Median JPY:", summary["soldPriceStats"]["medianJpy"])
```

---

## Try All 9 Japan Marketplace APIs & MCP Configs
- **GitHub Starter Kit:** https://github.com/PQHOP/japan-ecommerce-scrapers-mcp
- **Interactive Code Generator:** https://jpdata-api.pages.dev/
- **HardOff NetMall Scraper:** https://apify.com/dot888/hardoff-netmall-japan-scraper
- **Digimart Japan Scraper:** https://apify.com/dot888/digimart-japan-scraper
- **Mercari Japan Scraper (\$1.50/1k):** https://apify.com/dot888/mercari-japan-scraper
- **Yahoo! Auctions Live+Sold Scraper:** https://apify.com/dot888/yahoo-auctions-japan-scraper

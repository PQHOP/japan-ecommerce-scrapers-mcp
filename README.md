# Japan E-Commerce Scrapers & MCP Server Suite (Mercari, Yahoo! Auctions, Qoo10, Rakuten, Yahoo! Shopping & BOOTH.pm)

[![Apify Store](https://img.shields.io/badge/Apify_Store-dot888-00C2A8?style=for-the-badge)](https://apify.com/dot888)
[![MCP Ready](https://img.shields.io/badge/MCP-Claude_%7C_Cursor_%7C_n8n-6C5CE7?style=for-the-badge)](./claude_desktop_config.json)
[![Browserless](https://img.shields.io/badge/Architecture-100%25_Browserless-FF6B6B?style=for-the-badge)](#marketplace-suite)

Production-ready **Python, Node.js, REST API, and Model Context Protocol (MCP)** starter kit for extracting structured pricing, sold comps, seller ratings, and market analytics across **6 major Japanese e-commerce marketplaces** — powered by fast, browserless Pay-Per-Event Actors on [Apify Store (`dot888`)](https://apify.com/dot888).

**Live Interactive API & Code Generator Hub:** https://jpdata-api.pages.dev/

---

## Marketplace Suite & Pricing

All Actors run **100% browserless** (native JSON/SSR/AJAX extraction — 5x–10x faster than headless Chrome), charge **zero monthly subscription fees** (Pay-per-event only), and automatically generate a `SUMMARY` price-analytics JSON (`min`, `p25`, `median`, `mean`, `p75`, `max` JPY).

| Marketplace | Apify Actor & Free Trial | Speed | Pay-Per-Event Price | Key Exclusive Data |
|---|---|---|---|---|
| **Mercari Japan** (`jp.mercari.com` + Shops) | [dot888/mercari-japan-scraper](https://apify.com/dot888/mercari-japan-scraper) | **120 items / ~4s** | **\$1.50 / 1,000** *(62% cheaper than \$4/1k)* | Live + Sold Out comps, sell-through %, likes, seller star ratings, Mercari Shops |
| **Yahoo! Auctions Japan** (`auctions.yahoo.co.jp`) | [dot888/yahoo-auctions-japan-scraper](https://apify.com/dot888/yahoo-auctions-japan-scraper) | **100 items / ~12s** | **\$2.00 / 1,000** | Active + Sold history (`closedsearch`) + Flea Market, bids, **`watchCount`, `pageViews`, `impressions`**, 47 prefectures |
| **Qoo10 Japan** (`qoo10.jp`) | [dot888/qoo10-japan-scraper](https://apify.com/dot888/qoo10-japan-scraper) | **60 items / ~12s** | **\$0.99 / 1,000** | **Mega-wari (メガ割) prices**, regular/list prices, Power/Official seller badges, `JP`/`KR` origin, Q-points |
| **Rakuten Ichiba** (`search.rakuten.co.jp`) | [dot888/rakuten-ichiba-japan-scraper](https://apify.com/dot888/rakuten-ichiba-japan-scraper) | **45 items / ~9s** | **\$2.00 / 1,000** | Rakuten points, shop ratings, review counts, shipping & coupons |
| **Yahoo! Shopping Japan** (`shopping.yahoo.co.jp`) | [dot888/yahoo-shopping-japan-scraper](https://apify.com/dot888/yahoo-shopping-japan-scraper) | **30 items / ~16s** | **\$2.00 / 1,000** | PayPay point-back %, store info, ratings, JAN/brand signals |
| **BOOTH.pm** (`booth.pm` Pixiv) | [dot888/booth-pm-japan-scraper](https://apify.com/dot888/booth-pm-japan-scraper) | **60 items / ~4s** | **\$2.00 / 1,000** | VRChat 3D avatars, VTuber/Live2D assets, creator shops, events, gallery images |

---

## Quick Start (Python)

```bash
pip install apify-client
export APIFY_TOKEN="apify_api_xxxxxxxxxxxxxxxx"
```

### 1. Cross-Marketplace Japan Price Arbitrage (Mercari vs Yahoo! Auctions vs Rakuten)
Run [`cross_marketplace_compare.py`](./cross_marketplace_compare.py) to compare active & sold median JPY prices for any keyword across multiple Japanese platforms in seconds:

```bash
python cross_marketplace_compare.py "ポケモンカード ピカチュウ"
```

### 2. Mercari Japan Live + Sold Comps & Sell-Through Rate
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("dot888/mercari-japan-scraper").call(run_input={
    "queries": ["pokemon"],
    "status": "all",              # "on_sale", "sold_out", or "all"
    "maxItemsPerQuery": 120,
    "sortBy": "CREATED_TIME_DESC",
    "includeDetails": False,      # Set True for full description, likes & seller ratings
})

summary = client.key_value_store(run["defaultKeyValueStoreId"]).get_record("SUMMARY")["value"]
print("Market Summary:", summary)

for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(f"[{item['status']}] ¥{item['priceJpy']:,} — {item['name']} ({item['url']})")
```

### 3. Yahoo! Auctions Japan Active + Sold History (`closedsearch`)
```python
run = client.actor("dot888/yahoo-auctions-japan-scraper").call(run_input={
    "queries": ["ロレックス サブマリーナ"],
    "mode": "both",               # "active", "sold", or "both"
    "maxItemsPerQuery": 100,
    "sortBy": "bids_desc",
})
summary = client.key_value_store(run["defaultKeyValueStoreId"]).get_record("SUMMARY")["value"]
print("Active Median JPY:", summary["activePriceStats"]["medianJpy"])
print("Sold Median JPY:", summary["soldPriceStats"]["medianJpy"])
```

---

## Quick Start (Node.js)

```bash
npm install apify-client
export APIFY_TOKEN="apify_api_xxxxxxxxxxxxxxxx"
node compare_jp_prices.mjs "Nintendo Switch"
```

---

## Connect to Claude Desktop, Cursor, or AI Agents (MCP Server)

All 6 Actors are natively compatible with the **Apify MCP Server**. Copy [`claude_desktop_config.json`](./claude_desktop_config.json) into your Claude Desktop or Cursor MCP settings:

```json
{
  "mcpServers": {
    "japan-ecommerce-data": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "dot888/mercari-japan-scraper,dot888/yahoo-auctions-japan-scraper,dot888/qoo10-japan-scraper,dot888/rakuten-ichiba-japan-scraper,dot888/yahoo-shopping-japan-scraper,dot888/booth-pm-japan-scraper"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

Then ask your AI agent directly:
> *"Compare sold prices for Pikachu PSA 10 on Mercari Japan and Yahoo! Auctions Japan, and list the top 5 active listings below the sold median."*
> *"Find the top 20 K-beauty serums on Qoo10 Japan with the biggest Mega-wari discount and >4.7 star rating."*

---

## Use Cases
- **Collectibles, TCG & Luxury Reselling:** Price comps & underpriced deal alerts on Mercari Japan and Yahoo! Auctions Japan (Pokémon, Yu-Gi-Oh!, Rolex, Seiko, vintage cameras, designer handbags).
- **Proxy Buying & Cross-Border Sourcing:** Power Buyee / ZenMarket / FromJapan style sourcing monitors and automated spread calculators.
- **K-Beauty & D2C Brand Intelligence:** Track Mega-wari promotions, Q-points, and Power Seller rankings on Qoo10 Japan, Rakuten Ichiba, and Yahoo! Shopping Japan.
- **VRChat / VTuber Creator Analytics:** Monitor trending 3D avatars, Live2D models, and indie creator sales on BOOTH.pm.

---

## License
MIT — Star this repo if it saves you hours of fighting Japanese anti-bot systems!

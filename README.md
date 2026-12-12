# Japan E-Commerce & Creator Scrapers + MCP Server Suite (9 Live APIs)

[![Apify Store](https://img.shields.io/badge/Apify_Store-dot888_9_Actors-00C2A8?style=for-the-badge)](https://apify.com/dot888)
[![MCP Ready](https://img.shields.io/badge/MCP-Claude_%7C_Cursor_%7C_n8n-6C5CE7?style=for-the-badge)](./claude_desktop_config.json)
[![Browserless](https://img.shields.io/badge/Architecture-100%25_Browserless-FF6B6B?style=for-the-badge)](#marketplace-suite)

Production-ready **Python, Node.js, REST API, and Model Context Protocol (MCP)** starter kit for extracting structured pricing, exact sales counts, sold comps, condition grades, and market analytics across **9 major Japanese e-commerce & creator marketplaces** — powered by fast, browserless Pay-Per-Event Actors on [Apify Store (`dot888`)](https://apify.com/dot888).

**Live Interactive API & Code Generator Hub:** https://jpdata-api.pages.dev/

---

## Marketplace Suite & Pricing (9 Live Actors)

All Actors run **100% browserless** (native JSON/SSR/AJAX extraction — 5x–10x faster than headless Chrome), charge **zero monthly subscription fees** (Pay-per-event only), and automatically generate a `SUMMARY` analytics JSON.

| Marketplace | Apify Actor & Free Trial | Speed | Pay-Per-Event Price | Key Exclusive Data |
|---|---|---|---|---|
| **DLsite Japan** (`dlsite.com`) | [dot888/dlsite-japan-scraper](https://apify.com/dot888/dlsite-japan-scraper) | **100 works / ~8s** | **\$2.00 / 1,000** | **Exact unit sales (`dlCount`), wishlists, estimated gross revenue (JPY)**, discounts, ratings, day/week/month rankings |
| **BOOTH.pm** (`booth.pm` Pixiv) | [dot888/booth-pm-japan-scraper](https://apify.com/dot888/booth-pm-japan-scraper) | **60 items / ~2s** | **\$2.00 / 1,000** | VRChat 3D avatars, VTuber/Live2D assets, **creator shop subdomains (`*.booth.pm`)**, direct item JSON, wishlists & variations |
| **HardOff NetMall** (`netmall.hardoff.co.jp`) | [dot888/hardoff-netmall-japan-scraper](https://apify.com/dot888/hardoff-netmall-japan-scraper) | **60 items / ~7s** | **\$2.00 / 1,000** | Used electronics, retro games, cameras & audio with **`N/S/A/B/C/JUNK` condition grades**, model codes & full-res photos |
| **Digimart Japan** (`digimart.net`) | [dot888/digimart-japan-scraper](https://apify.com/dot888/digimart-japan-scraper) | **50 items / ~13s** | **\$2.00 / 1,000** | Electric guitars, basses, pedals, amps & vintage synths with **manufacture year, condition rank, sale discount & music shop** |
| **Mercari Japan** (`jp.mercari.com` + Shops) | [dot888/mercari-japan-scraper](https://apify.com/dot888/mercari-japan-scraper) | **120 items / ~4s** | **\$1.50 / 1,000** *(62% cheaper than \$4/1k)* | Live + Sold Out comps, sell-through %, likes, seller star ratings, Mercari Shops |
| **Yahoo! Auctions Japan** (`auctions.yahoo.co.jp`) | [dot888/yahoo-auctions-japan-scraper](https://apify.com/dot888/yahoo-auctions-japan-scraper) | **100 items / ~12s** | **\$2.00 / 1,000** | Active + Sold history (`closedsearch`) + Flea Market, bids, **`watchCount`, `pageViews`, `impressions`**, 47 prefectures |
| **Qoo10 Japan** (`qoo10.jp`) | [dot888/qoo10-japan-scraper](https://apify.com/dot888/qoo10-japan-scraper) | **60 items / ~12s** | **\$0.99 / 1,000** | **Mega-wari (メガ割) prices**, regular/list prices, Power/Official seller badges, `JP`/`KR` origin, Q-points |
| **Rakuten Ichiba** (`search.rakuten.co.jp`) | [dot888/rakuten-ichiba-japan-scraper](https://apify.com/dot888/rakuten-ichiba-japan-scraper) | **45 items / ~9s** | **\$2.00 / 1,000** | Rakuten points, shop ratings, review counts, shipping & coupons |
| **Yahoo! Shopping Japan** (`shopping.yahoo.co.jp`) | [dot888/yahoo-shopping-japan-scraper](https://apify.com/dot888/yahoo-shopping-japan-scraper) | **30 items / ~16s** | **\$2.00 / 1,000** | PayPay point-back %, store info, ratings, JAN/brand signals |

---

## Quick Start (Python)

```bash
pip install apify-client
export APIFY_TOKEN="apify_api_xxxxxxxxxxxxxxxx"
```

### 1. DLsite Indie Games & ASMR Revenue Tracker
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("dot888/dlsite-japan-scraper").call(run_input={
    "queries": ["RPG", "ASMR"],
    "site": "home",
    "sortBy": "dl_d",
    "maxItemsPerQuery": 100,
})
summary = client.key_value_store(run["defaultKeyValueStoreId"]).get_record("SUMMARY")["value"]
print("Observed Downloads:", summary["totalDownloadsObserved"])
print("Estimated Gross JPY:", summary["totalEstimatedGrossRevenueJpy"])
```

### 2. Cross-Marketplace Japan Price Arbitrage (Mercari vs Yahoo! Auctions vs Rakuten)
Run [`cross_marketplace_compare.py`](./cross_marketplace_compare.py):
```bash
python cross_marketplace_compare.py "ポケモンカード ピカチュウ"
```

### 3. Node.js
```bash
npm install apify-client
APIFY_TOKEN="apify_api_..." node compare_jp_prices.mjs "Nintendo Switch"
```

---

## Connect All 9 Scrapers to Claude Desktop, Cursor, or AI Agents (MCP Server)

Copy [`claude_desktop_config.json`](./claude_desktop_config.json) into your Claude Desktop or Cursor MCP configuration:

```json
{
  "mcpServers": {
    "japan-ecommerce-data": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "dot888/dlsite-japan-scraper,dot888/booth-pm-japan-scraper,dot888/hardoff-netmall-japan-scraper,dot888/digimart-japan-scraper,dot888/mercari-japan-scraper,dot888/yahoo-auctions-japan-scraper,dot888/qoo10-japan-scraper,dot888/rakuten-ichiba-japan-scraper,dot888/yahoo-shopping-japan-scraper"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

---

## License
MIT

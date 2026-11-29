"""Find the steepest Mega-wari (メガ割) discounts on Qoo10 Japan.

Usage:
    pip install apify-client
    export APIFY_TOKEN="apify_api_..."
    python examples/python/qoo10_megawari_deals.py "韓国コスメ"
"""

import os
import sys
from apify_client import ApifyClient

token = os.environ.get("APIFY_TOKEN")
if not token:
    raise SystemExit("Set APIFY_TOKEN first.")

keyword = sys.argv[1] if len(sys.argv) > 1 else "韓国コスメ"
client = ApifyClient(token)

run = client.actor("dot888/qoo10-japan-scraper").call(run_input={
    "queries": [keyword],
    "maxItemsPerQuery": 120,
    "sortBy": "REVIEW_CNT",
    "freeShippingOnly": True,
})

items = client.dataset(run["defaultDatasetId"]).list_items().items
deals = [i for i in items if i.get("megaWariPriceJpy") and (i.get("rating") or 0) >= 4.5]
deals.sort(key=lambda x: x.get("discountPercent") or 0, reverse=True)

print(f"\nTop 10 Mega-wari Deals for '{keyword}' (4.5+ stars, free shipping):")
for d in deals[:10]:
    print(f"- {d.get('discountPercent', 0)}% OFF | ¥{d['megaWariPriceJpy']:,} (was ¥{d.get('salePriceJpy')}) "
          f"| ★{d.get('rating')} ({d.get('reviewCount')}) | {d.get('shopName')} | {d['name'][:50]}")

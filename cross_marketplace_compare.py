"""Compare active & sold JPY prices for any keyword across Mercari Japan,
Yahoo! Auctions Japan, and Rakuten Ichiba using dot888 Apify Actors.

Usage:
    pip install apify-client
    export APIFY_TOKEN="apify_api_..."
    python examples/python/cross_marketplace_compare.py "ポケモンカード ピカチュウ"
"""

import os
import sys
from apify_client import ApifyClient


def main() -> None:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise SystemExit("Please set APIFY_TOKEN (get a free token at https://console.apify.com).")

    keyword = sys.argv[1] if len(sys.argv) > 1 else "pokemon"
    client = ApifyClient(token)

    print(f"\nComparing Japan marketplace prices for: {keyword}\n" + "=" * 60)

    # 1. Mercari Japan (Live + Sold Comps)
    mc_run = client.actor("dot888/mercari-japan-scraper").call(run_input={
        "queries": [keyword],
        "status": "all",
        "maxItemsPerQuery": 120,
    })
    mc_summary = client.key_value_store(mc_run["defaultKeyValueStoreId"]).get_record("SUMMARY")["value"]
    print(f"[Mercari Japan] Scraped: {mc_summary['totalItemsScraped']} | "
          f"Sell-through: {mc_summary['sellThroughRatePercent']}% | "
          f"On-Sale Median: ¥{(mc_summary.get('onSalePriceStats') or {}).get('medianJpy')} | "
          f"Sold Median: ¥{(mc_summary.get('soldOutPriceStats') or {}).get('medianJpy')}")

    # 2. Yahoo! Auctions Japan (Active + Sold Comps)
    ya_run = client.actor("dot888/yahoo-auctions-japan-scraper").call(run_input={
        "queries": [keyword],
        "mode": "both",
        "maxItemsPerQuery": 100,
    })
    ya_summary = client.key_value_store(ya_run["defaultKeyValueStoreId"]).get_record("SUMMARY")["value"]
    print(f"[Yahoo! Auctions] Scraped: {ya_summary['totalItemsScraped']} | "
          f"Active Median: ¥{(ya_summary.get('activePriceStats') or {}).get('medianJpy')} | "
          f"Sold Median: ¥{(ya_summary.get('soldPriceStats') or {}).get('medianJpy')}")

    # 3. Rakuten Ichiba Japan (Retail Benchmark)
    rk_run = client.actor("dot888/rakuten-ichiba-japan-scraper").call(run_input={
        "queries": [keyword],
        "maxItemsPerQuery": 45,
    })
    rk_items = client.dataset(rk_run["defaultDatasetId"]).list_items().items
    rk_prices = sorted(it["priceJpy"] for it in rk_items if it.get("priceJpy"))
    rk_median = rk_prices[len(rk_prices) // 2] if rk_prices else None
    print(f"[Rakuten Ichiba] Scraped: {len(rk_items)} | Retail Median: ¥{rk_median}")


if __name__ == "__main__":
    main()

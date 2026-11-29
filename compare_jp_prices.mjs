/**
 * Compare prices across Mercari Japan, Yahoo! Auctions Japan, and Qoo10 Japan.
 *
 * Usage:
 *   npm install apify-client
 *   APIFY_TOKEN="apify_api_..." node examples/nodejs/compare_jp_prices.mjs "pokemon"
 */

import { ApifyClient } from 'apify-client';

const token = process.env.APIFY_TOKEN;
if (!token) {
  console.error('Missing APIFY_TOKEN. Create a free account at https://apify.com/dot888');
  process.exit(1);
}

const keyword = process.argv[2] || 'pokemon';
const client = new ApifyClient({ token });

const [mcRun, yaRun] = await Promise.all([
  client.actor('dot888/mercari-japan-scraper').call({
    queries: [keyword],
    status: 'all',
    maxItemsPerQuery: 120,
  }),
  client.actor('dot888/yahoo-auctions-japan-scraper').call({
    queries: [keyword],
    mode: 'both',
    maxItemsPerQuery: 100,
  }),
]);

const [mcSummary, yaSummary] = await Promise.all([
  client.keyValueStore(mcRun.defaultKeyValueStoreId).getRecord('SUMMARY'),
  client.keyValueStore(yaRun.defaultKeyValueStoreId).getRecord('SUMMARY'),
]);

console.log('\n=== Mercari Japan Summary ===');
console.log(JSON.stringify(mcSummary?.value, null, 2));

console.log('\n=== Yahoo! Auctions Japan Summary ===');
console.log(JSON.stringify(yaSummary?.value, null, 2));

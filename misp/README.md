# MISP

Add CTI Forecast as a Freetext feed, with the key sent as a header (it stays out of the URL).

1. **Sync Actions → Feeds → Add Feed**.
2. Source format: **Freetext Parsed Feed**. Input source: **Network**.
3. URL, one feed per type so MISP files each value under the right attribute:

   | Feed | URL |
   |---|---|
   | IPs | `https://ctiforecast.com/v1/blocklist.txt?type=ip&days=7&header=0` |
   | Domains | `https://ctiforecast.com/v1/blocklist.txt?type=domain&days=7&header=0` |
   | SHA-256 | `https://ctiforecast.com/v1/blocklist.txt?type=sha256&days=7&header=0` |

4. In the feed's **Headers** field:
   ```
   X-API-Key: YOUR_KEY
   ```
5. Enable the feed and caching, then **Fetch and store all feed data**.

For STIX objects with source references, see [../taxii-stix/](../taxii-stix/).

Requires a Pro or Business plan.

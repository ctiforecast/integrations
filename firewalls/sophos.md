# Sophos Firewall (v21 and later) – third-party threat feed

1. **Protect → Active threat response → Third-party threat feeds → Add**.
2. Indicator type: **IPv4 address**. URL:
   ```
   https://ctiforecast.com/v1/blocklist.txt?type=ip&family=4&days=30&header=0&key=YOUR_KEY
   ```
3. Polling interval: **1 hour**. Click **Test connection**, then save.
4. Action: start with **Log only** for a few days, then switch to **Log and drop**.

This Sophos feature only accepts IPv4 (hence `family=4`) and requires the Xstream Protection bundle. Sophos only accepts the key in the URL: keep that URL private, and revoke the key if it is ever shared.

Requires a Pro or Business plan.

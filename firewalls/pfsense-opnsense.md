# pfSense and OPNsense – URL Table alias

## OPNsense (key kept out of the URL)

1. **Firewall → Aliases**, then **+**.
2. Type: **URL Table (IPs)**. Name: `CTI_FORECAST_IP`.
3. URL:
   ```
   https://ctiforecast.com/v1/blocklist.txt?type=ip&days=30
   ```
4. In the alias authentication options: type **Header**, name `X-API-Key`, value = your key (or **Basic** with the key as password).
5. Refresh frequency: 1 day.

## pfSense

1. **Firewall → Aliases → URLs** tab, then **Add**.
2. Type: **URL Table (IPs)**. Name: `CTI_FORECAST_IP`.
3. URL (pfSense has no header option, so the key goes in the URL – keep it private):
   ```
   https://ctiforecast.com/v1/blocklist.txt?type=ip&days=30&key=YOUR_KEY
   ```
4. Update frequency: 1 day.

With **pfBlockerNG**: under *IP → IPv4*, format *Auto*, add the same URL followed by `&family=4`.

## Rule

Create a **Block** rule on the WAN interface (and outbound on LAN) with `CTI_FORECAST_IP` as source or destination.

Lines starting with `#` are comments and are ignored by both firewalls.

Requires a Pro or Business plan.

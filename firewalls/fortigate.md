# Fortinet FortiGate

1. **Security Fabric → External Connectors → Create New**, then under *Threat Feeds* choose **IP Address**.
2. Name: `CTI_FORECAST_IP`
3. URI of external resource:
   ```
   https://ctiforecast.com/v1/blocklist.txt?type=ip&days=30&header=0
   ```
4. Enable **HTTP basic authentication**: any username (for example `cti`), password = your API key.
5. Refresh rate: **60 minutes**. Save, then check with **View Entries** that the list is loaded.
6. In **Policy & Objects → Firewall Policy**, create a DENY policy with `CTI_FORECAST_IP` as *Source* (inbound) and another with it as *Destination* (outbound), at the top of the list.

The number of entries accepted depends on the FortiGate model: add `&limit=10000` (for example) to stay within its capacity.

Requires a Pro or Business plan.

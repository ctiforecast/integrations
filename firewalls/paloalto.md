# Palo Alto Networks (PAN-OS) – External Dynamic List

1. **Objects → External Dynamic Lists → Add**. Name: `CTI_FORECAST_IP`. Type: **IP List**.
2. Source:
   ```
   https://ctiforecast.com/v1/blocklist.txt?type=ip&days=30&header=0
   ```
3. Certificate Profile: a profile containing the public certificate authorities, to validate the HTTPS certificate.
4. Check **Client Authentication**: any username (for example `cti`), password = your API key.
5. Check for updates: **Hourly**. Click **OK**, then **Commit**.
6. In **Policies → Security**, add a Deny rule with `CTI_FORECAST_IP` as source address and another as destination address.

List capacity depends on the model: use `&limit=` to account for it.

Requires a Pro or Business plan.

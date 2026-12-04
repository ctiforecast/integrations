#!/usr/bin/env python3
"""Send CTI Forecast malicious IPs to Microsoft Defender for Endpoint (indicators API).

Run daily (cron or Task Scheduler). Python 3, no dependencies.
Settings come from environment variables:
  CTI_FORECAST_KEY      your CTI Forecast API key (Pro or Business)
  DEFENDER_TENANT_ID    Microsoft Entra tenant ID
  DEFENDER_APP_ID       application (client) ID with the Ti.ReadWrite.All permission
  DEFENDER_APP_SECRET   application secret
  DEFENDER_ACTION       "Audit" (default, alert only) or "Block" once results are checked
"""
import json, os, sys, time, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

BASE = os.environ.get("CTI_FORECAST_URL", "https://ctiforecast.com")
CTI_KEY = os.environ["CTI_FORECAST_KEY"]
ACTION = os.environ.get("DEFENDER_ACTION", "Audit")
LIMIT = 10000          # Defender accepts 15,000 active indicators per tenant: leave room for your own
EXPIRE_DAYS = 3        # an IP removed from the feed disappears from Defender on its own

ips = urllib.request.urlopen(urllib.request.Request(
    f"{BASE}/v1/blocklist.txt?type=ip&days=30&header=0&limit={LIMIT}",
    headers={"X-API-Key": CTI_KEY, "User-Agent": "cti-forecast-defender/1.0"}), timeout=60).read().decode().split()
print(f"{len(ips)} IPs downloaded from CTI Forecast")
if "--dry-run" in sys.argv:
    sys.exit(0)

token = json.load(urllib.request.urlopen(urllib.request.Request(
    f"https://login.microsoftonline.com/{os.environ['DEFENDER_TENANT_ID']}/oauth2/v2.0/token",
    data=urllib.parse.urlencode({"client_id": os.environ["DEFENDER_APP_ID"], "client_secret": os.environ["DEFENDER_APP_SECRET"],
                                 "grant_type": "client_credentials",
                                 "scope": "https://api.securitycenter.microsoft.com/.default"}).encode()), timeout=60))["access_token"]
expire = (datetime.now(timezone.utc) + timedelta(days=EXPIRE_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
for i in range(0, len(ips), 500):                      # at most 500 indicators per call
    batch = [{"indicatorValue": ip, "indicatorType": "IpAddress", "action": ACTION, "severity": "Medium",
              "title": "CTI Forecast", "description": "Known malicious IP (CTI Forecast)",
              "expirationTime": expire, "generateAlert": True} for ip in ips[i:i + 500]]
    req = urllib.request.Request("https://api.security.microsoft.com/api/indicators/import",
                                 data=json.dumps({"Indicators": batch}).encode(),
                                 headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    result = json.load(urllib.request.urlopen(req, timeout=120))["value"]
    print(f"{i + len(batch)}/{len(ips)} sent, {sum(r['isFailed'] for r in result)} rejected")
    time.sleep(2.5)                                    # Defender limit: 30 calls per minute

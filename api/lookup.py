#!/usr/bin/env python3
"""Look up indicators in CTI Forecast.

  CTI_FORECAST_KEY=your_key python3 lookup.py 203.0.113.7
  CTI_FORECAST_KEY=your_key python3 lookup.py 203.0.113.7 example.com 44d88612fea8a8f36de82e1278abb02f

One value: GET /v1/lookup (all plans; the Free plan includes 100 calls in total).
Several values: POST /v1/lookup batch (Pro and Business, up to 50 values,
1 credit per unique indicator, duplicates are free). Python 3, no dependencies."""
import json, os, sys, urllib.error, urllib.parse, urllib.request

BASE = os.environ.get("CTI_FORECAST_URL", "https://ctiforecast.com")
HEADERS = {"X-API-Key": os.environ["CTI_FORECAST_KEY"], "User-Agent": "cti-forecast-lookup/1.0"}
values = sys.argv[1:]
if not values:
    sys.exit(__doc__)
try:
    if len(values) == 1:
        req = urllib.request.Request(f"{BASE}/v1/lookup?" + urllib.parse.urlencode({"value": values[0]}), headers=HEADERS)
    else:
        req = urllib.request.Request(f"{BASE}/v1/lookup", data=json.dumps({"values": values}).encode(),
                                     headers=dict(HEADERS, **{"Content-Type": "application/json"}))
    with urllib.request.urlopen(req, timeout=60) as r:
        print(json.dumps(json.load(r), indent=2, ensure_ascii=False))
        print("Remaining:", r.headers.get("X-RateLimit-Remaining"), file=sys.stderr)
except urllib.error.HTTPError as e:
    err = json.loads(e.read() or b"{}")
    sys.exit(f"Error {e.code} {err.get('code', '')}: {err.get('error', '')}")

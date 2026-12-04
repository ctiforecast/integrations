#!/bin/sh
# cti-forecast-splunk.sh: replace the Splunk lookup with today's CTI Forecast IP list.
# Run daily with cron on the search head, for example:
#   30 3 * * * CTI_FORECAST_KEY=your_key SPLUNK_HOME=/opt/splunk /usr/local/bin/cti-forecast-splunk.sh
set -eu
: "${CTI_FORECAST_KEY:?set CTI_FORECAST_KEY}"
BASE="${CTI_FORECAST_URL:-https://ctiforecast.com}"
OUT="${SPLUNK_LOOKUP:-$SPLUNK_HOME/etc/apps/search/lookups/cti_forecast_ip.csv}"

{ echo "ioc"; curl -fsS -H "X-API-Key: $CTI_FORECAST_KEY" "$BASE/v1/blocklist.txt?type=ip&header=0"; } > "$OUT.tmp"
mv "$OUT.tmp" "$OUT"

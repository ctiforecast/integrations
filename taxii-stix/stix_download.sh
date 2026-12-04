#!/bin/sh
# stix_download.sh: download a STIX 2.1 bundle (hashes, IPs, domains, confidence >= 70) for OpenCTI or Sentinel import.
set -eu
: "${CTI_FORECAST_KEY:?set CTI_FORECAST_KEY}"
BASE="${CTI_FORECAST_URL:-https://ctiforecast.com}"
curl -fsS -H "X-API-Key: $CTI_FORECAST_KEY" -o "${1:-cti-forecast.json}" \
  "$BASE/v1/stix?type=sha256,ip,domain&min_confidence=70&limit=1000"
echo "Saved to ${1:-cti-forecast.json}"

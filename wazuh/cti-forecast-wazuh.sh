#!/bin/sh
# cti-forecast-wazuh.sh: refresh the CTI Forecast IPv4 list as a Wazuh CDB list.
# Run daily with cron on the Wazuh manager, for example:
#   15 3 * * * CTI_FORECAST_KEY=your_key /usr/local/bin/cti-forecast-wazuh.sh
# IPv4 only: the colons in IPv6 addresses would break the key:value CDB format.
set -eu
: "${CTI_FORECAST_KEY:?set CTI_FORECAST_KEY}"
BASE="${CTI_FORECAST_URL:-https://ctiforecast.com}"
LISTS="${WAZUH_LISTS:-/var/ossec/etc/lists}"

curl -fsS -H "X-API-Key: $CTI_FORECAST_KEY" "$BASE/v1/blocklist.txt?type=ip&family=4&days=30&header=0" \
  | sed 's/$/:cti-forecast/' > "$LISTS/cti-forecast-ip.tmp"
mv "$LISTS/cti-forecast-ip.tmp" "$LISTS/cti-forecast-ip"
if [ "${WAZUH_NO_RESTART:-0}" != "1" ]; then
  chown wazuh:wazuh "$LISTS/cti-forecast-ip"
  systemctl restart wazuh-manager
fi

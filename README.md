# CTI Forecast integrations

Ready-to-use settings and scripts to connect [CTI Forecast](https://ctiforecast.com/en/) threat intelligence to your firewalls, endpoints and SIEM.

CTI Forecast publishes scored indicators (IPs, domains, URLs, file hashes, CVEs) extracted from 400+ security research sources and curated feeds, each linked to the article that cites it. Data is refreshed every 5 minutes.

These files only contain client-side configuration: each one downloads **your** lists with **your** API key. No key, password or account data is stored in this repository.

## What you need

| | Free account | Pro (EUR 49/month excl. VAT) | Business (EUR 199/month excl. VAT) |
|---|---|---|---|
| Single lookup (`GET /v1/lookup`) | 100 calls in total | yes | yes |
| Blocklists for firewalls, Defender, Wazuh, MISP, Splunk | – | yes | yes |
| Batch lookup, TAXII 2.1, STIX 2.1 | – | yes | yes |
| API keys | 1 | 1 | 10 |

Pro comes with a **14-day free trial, no card required**: [create an account](https://ctiforecast.com/en/signup), then copy your API key from *My account*.

Full plan details: [ctiforecast.com/en/#pricing](https://ctiforecast.com/en/#pricing)

## Integrations

| Tool | Method | Folder |
|---|---|---|
| Fortinet FortiGate | External threat feed (Basic auth) | [firewalls/fortigate.md](firewalls/fortigate.md) |
| Palo Alto Networks (PAN-OS) | External Dynamic List | [firewalls/paloalto.md](firewalls/paloalto.md) |
| Sophos Firewall (v21+) | Third-party threat feed | [firewalls/sophos.md](firewalls/sophos.md) |
| pfSense / OPNsense | URL Table alias | [firewalls/pfsense-opnsense.md](firewalls/pfsense-opnsense.md) |
| Stormshield SNS | No native URL list (options explained) | [firewalls/stormshield.md](firewalls/stormshield.md) |
| Microsoft Defender for Endpoint | Indicators API script | [defender/](defender/) |
| Wazuh | CDB list script + rule | [wazuh/](wazuh/) |
| MISP | Freetext feed | [misp/](misp/) |
| OpenCTI / Microsoft Sentinel | TAXII 2.1 or STIX 2.1 import | [taxii-stix/](taxii-stix/) |
| Splunk | Lookup table script | [splunk/](splunk/) |
| Any script | REST API examples (lookup, batch) | [api/](api/) |

Step-by-step guide in English, French, German and Spanish: [ctiforecast.com/en/integrations](https://ctiforecast.com/en/integrations)

## Keeping your key safe

- Send the key in a header (`X-API-Key: YOUR_KEY`) or with Basic authentication (any username, password = your key) whenever the tool allows it.
- A key written in a URL (`?key=`) can end up in firewall, proxy or tool logs. Only use it for tools that accept nothing else (pfSense, Sophos).
- The scripts read the key from the `CTI_FORECAST_KEY` environment variable. Never commit a real key.
- If a key leaks, revoke it in *My account* and create a new one.

## Good to know

- Start in **monitor / log-only mode** for a few days before blocking, as with any threat feed.
- `days=30` keeps indicators seen in the last 30 days; `limit=` caps the list size for devices with limited capacity (the most reliable and most recent entries come first).
- Errors are returned with a stable code (`INVALID_API_KEY`, `PLAN_FEATURE_RESTRICTED`, `DAILY_QUOTA_EXCEEDED`…). See the [API documentation](https://ctiforecast.com/en/docs).
- Model performance and limitations are published openly: [ctiforecast.com/en/performance](https://ctiforecast.com/en/performance)

## Support

Questions, a tool that is not listed, or a false positive: contact@ctiforecast.com

## License

The scripts and configuration examples in this repository are released under the [MIT License](LICENSE). The data returned by the CTI Forecast API is governed by the [terms of service](https://ctiforecast.com/en/terms).

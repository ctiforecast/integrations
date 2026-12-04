# OpenCTI, Microsoft Sentinel, MISP – TAXII 2.1 and STIX 2.1

## TAXII 2.1 (recommended: your tool polls CTI Forecast on its own)

In every case: server `https://ctiforecast.com/taxii2/`, any username, password = your API key.

| Collection | ID |
|---|---|
| Malicious IPs | `77653c02-ccd7-55e5-8db8-85d421cfba7c` |
| Malicious domains and URLs | `6d85c187-7ce5-561a-9cb0-d820a89fd099` |
| Malicious files | `60ef1a80-e85a-56e8-84b6-f6e51e8d3fb6` |
| Vulnerabilities | `00ae1b11-d2b2-550f-91d2-39efc6c29dd7` |

**OpenCTI** – enable the TAXII2 connector:

```
TAXII2_DISCOVERY_URL=https://ctiforecast.com/taxii2/
TAXII2_USERNAME=client
TAXII2_PASSWORD=YOUR_KEY
TAXII2_V21=true
TAXII2_COLLECTIONS=*.*
```

Check the exact variable names in the documentation for your OpenCTI version.

**Microsoft Sentinel** – *Content hub → Threat Intelligence* solution → *Threat Intelligence - TAXII* connector. API root `https://ctiforecast.com/taxii2/api/`, a collection ID from the table above, username `client`, password = your API key, polling frequency: hourly.

**MISP** – use the misp-taxii tool or a STIX 2.1 import module with the same settings.

[`taxii_check.py`](taxii_check.py) lists the collections and reads a few objects, to check your key before configuring the tool:

```sh
pip install taxii2-client
CTI_FORECAST_KEY=your_key python3 taxii_check.py
```

## STIX 2.1 file import

[`stix_download.sh`](stix_download.sh) downloads a STIX bundle, with source articles as external references.

- **OpenCTI**: *Data → Import* → upload the file. STIX identifiers are stable, so re-importing daily updates existing indicators instead of creating duplicates.
- **Microsoft Sentinel**: *Threat intelligence → Import* → from a file, STIX format.

Requires a Pro or Business plan.

# Security policy

## Reporting a vulnerability

Please report security issues privately to **security@ctiforecast.com** (French or English). Do not open a public issue for a vulnerability.

This covers the scripts in this repository and the CTI Forecast service (ctiforecast.com, its API and TAXII server). Please include:

- what is affected (file, URL or endpoint),
- the steps to reproduce it,
- the impact you observed.

We acknowledge receipt within 3 business days, keep you informed of the fix and credit you publicly if you wish. Please give us a reasonable delay (90 days at most) to fix the issue before any publication. Research carried out in good faith within this framework will not lead to any legal action on our part.

Policy and contact details: [ctiforecast.com/en/security](https://ctiforecast.com/en/security) · [security.txt](https://ctiforecast.com/.well-known/security.txt)

## If your API key leaks

The scripts never store a key: they read it from the `CTI_FORECAST_KEY` environment variable. If a key is exposed (in a commit, a log or a shared URL), revoke it in **My account** on ctiforecast.com and create a new one.

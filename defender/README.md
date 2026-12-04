# Microsoft Defender for Endpoint

`cti-forecast-defender.py` downloads the CTI Forecast IP blocklist and imports it as Defender indicators.

## Setup

1. In **Microsoft Entra ID → App registrations**, create an application.
2. Give it the **Ti.ReadWrite.All** application permission (API *WindowsDefenderATP*), grant admin consent and create a secret.
3. Set the environment variables listed at the top of the script.
4. Check the download first, without touching Defender:
   ```sh
   python3 cti-forecast-defender.py --dry-run
   ```
5. Schedule it daily (cron or Task Scheduler).

## Notes

- Indicators are created in **Audit** mode (alert only). Set `DEFENDER_ACTION=Block` once you have checked the results.
- Defender accepts 15,000 active indicators per tenant; the script imports at most 10,000 to leave room for your own.
- Each IP expires 3 days after it was last sent, so addresses removed from the feed disappear on their own.

Requires a Pro or Business plan.

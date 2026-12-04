# Splunk

`cti-forecast-splunk.sh` writes the CTI Forecast IP list to a lookup table (`cti_forecast_ip.csv`, column `ioc`). Schedule it daily with cron.

Then, in a search:

```
| lookup cti_forecast_ip.csv ioc AS src_ip OUTPUT ioc AS cti_match
| where isnotnull(cti_match)
```

Requires a Pro or Business plan.

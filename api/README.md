# REST API examples

[`lookup.py`](lookup.py) checks one or several indicators (IP, domain, URL, file hash, CVE).

```sh
export CTI_FORECAST_KEY=your_key
python3 lookup.py 203.0.113.7                       # one value: all plans
python3 lookup.py 203.0.113.7 example.com           # batch of up to 50: Pro and Business
```

- One value uses `GET /v1/lookup`. The Free plan includes 100 calls in total, to test the API.
- Several values use `POST /v1/lookup`: 1 credit per unique indicator, duplicates are free, all or nothing.
- Errors come with a stable code (`INVALID_API_KEY`, `CREDIT_EXHAUSTED`, `DAILY_QUOTA_EXCEEDED`…).

Full reference: [API documentation](https://ctiforecast.com/en/docs) and [OpenAPI file](https://ctiforecast.com/openapi.json).

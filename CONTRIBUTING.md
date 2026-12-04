# Contributing

Thank you for helping improve the CTI Forecast integrations. Corrections, new tools and clearer instructions are all welcome.

## Before you start

- **Security issues**: do not open a public issue. Follow [SECURITY.md](SECURITY.md).
- **A wrong indicator in the data** (false positive): see [ctiforecast.com/en/legal-notice#report-error](https://ctiforecast.com/en/legal-notice#report-error). Requests are handled as described on that page.
- **Account or billing questions**: write to contact@ctiforecast.com.

## Issues

Use the templates: **Bug report** for a script or guide that does not work, **Integration request** for a tool that is not covered yet. Please give the tool name and version, and the exact error message.

Never paste your API key, a full URL containing `?key=`, or a log that shows it. If a key was exposed, revoke it in **My account** and create a new one.

## Pull requests

1. Keep one change per pull request.
2. Scripts must read the key from the `CTI_FORECAST_KEY` environment variable. Never write a key, password or customer data in a file.
3. Prefer sending the key in a header (`X-API-Key`) or with Basic authentication. Use `?key=` only for tools that accept nothing else, and say so in the guide.
4. Test against your own account. Explain in the pull request what you tested, with which tool version.
5. Write in English, in short sentences.

By contributing, you agree that your contribution is published under the [MIT licence](LICENSE).

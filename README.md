# QazIntegrity AI

An explainable dashboard that helps reviewers prioritise Kazakhstan procurement records for follow-up.

## What it does

- Scores records using rules for price deviations, single-bid tenders, repeat winners, agency concentration and amendments.
- Shows the reasons behind each score in a searchable dashboard with risk-level filters.
- Includes synthetic procurement data so you can try the workflow locally. Scores help reviewers decide what to inspect. Check the underlying records before drawing conclusions.

## Tech stack

- **Python 3 standard library** for CSV ingestion, rule-based scoring and a local JSON API built with `http.server`.
- **HTML, CSS and vanilla JavaScript** for the dashboard. No third-party packages or frontend build are required.

## Run locally

With Python 3 installed, clone the repository and start the server from the project directory:

```sh
git clone https://github.com/LordGibrat/qazintegrity-ai.git
cd qazintegrity-ai
python work/api_server.py
```

Open <http://127.0.0.1:8765>. The dashboard loads the bundled synthetic data when no API token is set. Search for `road` or select a risk level to explore the results. Press Ctrl+C in the terminal to stop the server.

You can also generate a standalone HTML report with `python work/qazintegrity_ai.py` and open `outputs/qazintegrity_static_dashboard.html` directly in a browser.

### API quick check

- [Health check](http://127.0.0.1:8765/api/v1/health)
- [Summary statistics](http://127.0.0.1:8765/api/v1/stats)
- [Example record search](http://127.0.0.1:8765/api/v1/procurements?limit=20&q=road)

## Optional live data

The server includes a connector for the official Kazakhstan procurement API. Follow the [API enablement guide](outputs/API_ENABLEMENT_GUIDE.md) to set `QAZINTEGRITY_API_TOKEN` in your server environment. Keep the token outside Git and frontend code. The refresh endpoint targets the upstream API and requires a valid token.

## How scoring works

| Signal | Points |
| --- | --- |
| Bid more than 25% above the benchmark | 30 |
| Single-bid tender | 25 |
| Supplier with three or more wins | 20 |
| Agency with two or more tenders and one winner | 15 |
| Tender was amended | 10 |

A score of 60 or more is **high**, 35 or more is **medium**, otherwise **low**. Run the tests with `python -m unittest discover -s tests -v`.

## Project status

This is a local prototype. Live contract records can lack fields used by the demo rules. Operational use would require validation with auditors, measured false positives, access controls and a review process.

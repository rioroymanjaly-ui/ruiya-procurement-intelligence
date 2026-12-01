# RUIYA Procurement Intelligence

[![Tests](https://github.com/rioroymanjaly-ui/ruiya-procurement-intelligence/actions/workflows/tests.yml/badge.svg)](https://github.com/rioroymanjaly-ui/ruiya-procurement-intelligence/actions)

Independent manufacturing sourcing and procurement decision-support MVP using Python, SQLite, Streamlit and Excel.

## Quick start
```bash
pip install -r requirements.txt
python -m unittest -v
streamlit run app.py
```
Load the illustrative scenario in the sidebar, select an RFQ in Decision report, compare quotations and export Excel.

## Features
RFQ and quotation persistence, exact specification-key matching, landed-cost and contribution modeling, MOQ, stock, lead-time and expiry gates, manually reviewed evidence and compliance, supplier scorecards and Excel reporting. Eight unit tests and a Streamlit smoke test are configured in CI.

## Example
Synthetic order: 10 units at EUR 180, goods EUR 650, freight EUR 250, illustrative duty EUR 36, other costs EUR 50. Modeled cost EUR 986; contribution EUR 814 (45.2%). Not actual quotations or realized profit.

## Limitations
Local single-user MVP, not a production deployment. Exact keys do not establish fitment. Evidence flags require human verification. VAT cash flow, overhead and unlisted costs excluded. No automated purchases or real transaction validation. Keep private quotes and databases out of the public repository.

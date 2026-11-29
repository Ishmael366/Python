# Rental Collector

A rental-listing scraper and CSV exporter with deduplication, URL resolution, and an optional Selenium form-entry adapter. It targets the published practice Zillow clone by default. Form submission requires an explicit flag and your own editable form; no third-party forms are submitted during tests.

## Run

Use Python 3.12. Install requirements.txt in your own virtual environment. From this folder:

```sh
python main.py --output rentals.csv
```

## Verification

`python -m unittest -v` tests the documented behavior with isolated fixtures. Live private accounts are not configured and no real messages or account changes are performed by the test suite. Preview and live actions are distinguished explicitly.

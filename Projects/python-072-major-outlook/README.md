# Major Outlook

A Pandas exploration of starting and mid-career salary distributions by college major. It cleans currency fields, compares earning potential and percentile spread, ranks majors and groups results by academic field. Original course salary data must be supplied; no salary findings are invented.

## Run

Python 3.12 in your own virtual environment: install requirements.txt, then `python main.py path/to/course-data.csv --output output`. Read the input-column checks at the start of `analyze` for the required course schema.  The script produces PNG figures, CSV analysis tables, report.json and an HTML presentation. Plotly charts use the official CDN. Input data is never uploaded or overwritten.

## Data status

The original course dataset is not present in this workspace. Analysis source is implemented, but no real-data findings or completed course analysis are claimed until it is run with those files. Do not substitute generated test data for a real report. No third-party data is redistributed here.

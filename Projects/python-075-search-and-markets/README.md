# Search & Signals

A time-series comparison of search interest, Tesla prices, Bitcoin prices and unemployment. Daily prices are resampled to monthly means, date axes are aligned, and three dual-axis panels expose changes in scale and time. Correlations are descriptive and do not establish causality or investment value.

## Run

Python 3.12 in your own virtual environment: install requirements.txt, then `python main.py path/to/course-data.csv --output output`. Read the input-column checks at the start of `analyze` for the required course schema. Provide Tesla, Bitcoin daily price, Bitcoin search and unemployment as four positional CSV paths. The script produces PNG figures, CSV analysis tables, report.json and an HTML presentation. Plotly charts use the official CDN. Input data is never uploaded or overwritten.

## Data status

The original course dataset is not present in this workspace. Analysis source is implemented, but no real-data findings or completed course analysis are claimed until it is run with those files. Do not substitute generated test data for a real report. No third-party data is redistributed here.

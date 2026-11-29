# Housing Lens

A reproducible housing-regression pipeline with a held-out test set, train-only imputation and scaling, cross-validation, baseline comparison, residual inspection and downloadable predictions. It requires the original course housing CSV and makes no claim about current home values.

## Run

Python 3.12 in your own virtual environment: install requirements.txt, then `python main.py path/to/course-data.csv --output output`. Read the input-column checks at the start of `analyze` for the required course schema.  The script produces PNG figures, CSV analysis tables, report.json and an HTML presentation. Plotly charts use the official CDN. Input data is never uploaded or overwritten.

## Data status

The original course dataset is not present in this workspace. Analysis source is implemented, but no real-data findings or completed course analysis are claimed until it is run with those files. Do not substitute generated test data for a real report. No third-party data is redistributed here.

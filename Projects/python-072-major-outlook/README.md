# Major Outlook

A Pandas exploration of starting and mid-career salary distributions by college major. It cleans currency fields, compares earning potential and percentile spread, ranks majors and groups results by academic field. Original course salary data must be supplied; no salary findings are invented.

## Run

Python 3.12 in your own virtual environment: install requirements.txt, then `python main.py path/to/course-data.csv --output output`. Read the input-column checks at the start of `analyze` for the required course schema.  The script produces PNG figures, CSV analysis tables, report.json and an HTML presentation. Plotly charts use the official CDN. Input data is never uploaded or overwritten.

## Public historical snapshot

The repository includes `Tools/public_course_reports.py` and its pinned public CSV manifest. From the repository root, `python Tools/public_course_reports.py --project python-072-major-outlook` runs this actual analysis with a historical public dataset matching the course schema. Inputs stay temporary; the generated report records their original names, URLs and SHA-256 values. You may instead provide your own authorized course CSVs to main.py. Raw source datasets are not redistributed in this repository. The remote report run is recorded separately from synthetic calculation fixtures.

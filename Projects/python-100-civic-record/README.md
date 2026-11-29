# Civic Record

An auditable analysis of fatal police shootings in the United States. It examines annual recorded counts, state distribution, ages, recorded race and body-camera fields, while quantifying missing data. The report does not treat this shooting-specific dataset as all police-related deaths or infer population-adjusted risk without denominators.

## Run

Use Python 3.12, install requirements.txt in your own virtual environment, then `python main.py --output output`. This explicitly reads the public primary dataset at runtime, keeps raw data temporary/in memory, and writes only derived charts and report files. No authenticated accounts are needed. The HTML presentation opens from output/index.html. Plotly interactive figures use the official CDN.

## Data provenance

The Washington Post Fatal Force database v2 · https://github.com/washingtonpost/data-police-shootings · CC BY-NC-SA 4.0

Educational, noncommercial derived report under CC BY-NC-SA 4.0. Attribution retained. Original individual names and row-level records are not republished. Data coverage and missingness limit interpretation.

The generated report records retrieval time and actual computed counts; no report is claimed until the remote real-data run passes. The source fetch runs only when you explicitly execute the script.

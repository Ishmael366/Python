# Orbit Ledger

A space-race analysis built from the primary GCAT orbital launch log. Payload rows are deduplicated to launch attempts before comparing years, launch states, agencies and sites. Outcome codes remain visible and launch costs are not invented.

## Run

Use Python 3.12, install requirements.txt in your own virtual environment, then `python main.py --output output`. This explicitly reads the public primary dataset at runtime, keeps raw data temporary/in memory, and writes only derived charts and report files. No authenticated accounts are needed. The HTML presentation opens from output/index.html. Plotly interactive figures use the official CDN.

## Data provenance

Jonathan McDowell, General Catalog of Artificial Space Objects (GCAT), orbital launch log · https://planet4589.org/space/gcat/ · CC BY

Derived analysis of GCAT; original catalogue attribution retained. Historical state/site codes are not automatically converted to present-day countries. Current-year totals are partial.

The generated report records retrieval time and actual computed counts; no report is claimed until the remote real-data run passes. The source fetch runs only when you explicitly execute the script.

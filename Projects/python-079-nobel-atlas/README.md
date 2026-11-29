# Nobel Atlas

An award-recipient analysis using the official Nobel Prize API. It compares categories, recorded gender, birth countries, approximate age at award and affiliation countries. Repeat winners and shared awards are counted explicitly; organisations are separated from individual-age calculations.

## Run

Use Python 3.12, install requirements.txt in your own virtual environment, then `python main.py --output output`. This explicitly reads the public primary dataset at runtime, keeps raw data temporary/in memory, and writes only derived charts and report files. No authenticated accounts are needed. The HTML presentation opens from output/index.html. Plotly interactive figures use the official CDN.

## Data provenance

https://api.nobelprize.org/2.1/laureates · Nobel Prize open data, CC0

Official API snapshot. Historical countries and missing affiliations are retained rather than guessed. Award-recipient counts differ from unique people and unique prizes.

The generated report records retrieval time and actual computed counts; no report is claimed until the remote real-data run passes. The source fetch runs only when you explicitly execute the script.

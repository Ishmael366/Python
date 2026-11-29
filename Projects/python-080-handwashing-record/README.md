# The Handwashing Record

A historical statistical analysis of the Vienna maternity records transcribed in HistData. It compares clinic mortality, monthly distributions before and after the 1847 handwashing intervention, bootstrap differences and a Welch t-test, with an explicit transition month and observational-data limitations.

## Run

Use Python 3.12, install requirements.txt in your own virtual environment, then `python main.py --output output`. This explicitly reads the public primary dataset at runtime, keeps raw data temporary/in memory, and writes only derived charts and report files. No authenticated accounts are needed. The HTML presentation opens from output/index.html. Plotly interactive figures use the official CDN.

## Data provenance

Semmelweis (1861), transcribed by HistData: https://github.com/friendly/HistData · package GPL-2 or later; historical source tables public domain

Historical observational analysis. May 1847 is excluded as a transition month. Changes in staffing and recordkeeping, transferred patients and serial dependence prevent a simple causal interpretation of the t-test.

The generated report records retrieval time and actual computed counts; no report is claimed until the remote real-data run passes. The source fetch runs only when you explicitly execute the script.

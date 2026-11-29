# Forecast Window

A Flask weather website using live Open-Meteo geocoding and forecasts. Server-side HTTPS requests resolve a city and retrieve daily temperatures, precipitation probabilities and weather codes. The interface distinguishes unavailable service data from genuine forecasts; it never substitutes fabricated readings.

## Run

Use Python 3.12. Install requirements.txt in your own virtual environment. From this folder:

```sh
python app.py
```

## Verification

`python -m unittest -v` tests the documented behavior with isolated fixtures. Live private accounts are not configured and no real messages or account changes are performed by the test suite. Preview and live actions are distinguished explicitly.

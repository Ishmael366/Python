# Station Watch

Independently authored Python bootcamp practice app. Run `python main.py` using Python 3.11+ with Tk available. No packages or downloaded assets are needed.

Run checks with `python -B -m unittest -v`. Model and persistence checks are recorded separately from visual GUI testing. No uploads or external messages occur.

Usage: python main.py --lat 51.5 --lon -0.1. This makes two read-only public API requests with your provided coordinates. It never sends an email or SMS. Tk is not required. Model tests use fixtures; live service integration is not certified.

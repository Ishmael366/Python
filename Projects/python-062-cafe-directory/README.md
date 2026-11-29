# Cafe Compass

A standalone Flask and SQLAlchemy project with persistent SQLite storage, validated forms, search, editing, deletion, and a read-only JSON endpoint. This independently authored implementation uses local forms and does not claim WTForms or Bootstrap coverage.

Run python app.py and open http://127.0.0.1:5000. Python 3.11+ with requirements.txt is needed. No packages were installed on this Mac. Run python -B -m unittest -v for database, form and persistence tests.

The app is a local single-user build. Its GET /api/items endpoint returns the collection as JSON. It is not a complete implementation of the separate Day 66 REST service assignment.

## Forms and CSV

The Add with validated form route uses Flask-WTF, typed decimal fields, ranges, length validation and its CSRF token alongside the existing session token. CSV export includes name,location,wifi,power,coffee; import validates every row before a single SQL transaction and accepts up to 200 records. Imports append records, so review an export before reimporting to avoid duplicates.

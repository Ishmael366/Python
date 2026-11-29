# Cafe Atlas API

A complete local REST service for cafe discovery and management. Includes random/all/location reads, authenticated creation, replacement, partial updates and deletion, field and HTTPS-link validation, JSON errors and persistent SQLite storage. All write operations require Authorization: Bearer <CAFE_API_KEY>; no default key is supplied.

Set CAFE_API_KEY in your environment, run python app.py, and open http://127.0.0.1:5000/ for route documentation. Run python -B -m unittest -v. No external services or paid accounts are needed.

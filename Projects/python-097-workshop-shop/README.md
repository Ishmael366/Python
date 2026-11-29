# Workshop Supply

A complete local catalog, cart, account, stock reservation and order-history application. Products have original schematic illustrations. Orders preserve prices and product names at checkout; inventory changes and line items commit atomically. Users can view only their own orders. An explicitly configured ADMIN_EMAIL account can manage inventory.

## Run

Python 3.12: create your own virtual environment and install requirements.txt. Set SECRET_KEY to a long random value and optionally ADMIN_EMAIL, then `python app.py`. Open http://127.0.0.1:5000. The SQLite database is created locally on first run.

`python -m unittest -v` checks actual account sessions, CSRF, ownership, order totals, stock reduction, repeated empty checkout and stock-race rollback in a temporary database.

## Checkout

This shop supports pay-on-collection reservations. It does not collect card details or claim payments were processed. No external payment account is configured. Public production hosting would also require HTTPS, a stable secret, abuse protection, email verification and operational backups.

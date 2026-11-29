# Birthday Post

Independently authored bootcamp practice project; no copied course assets. Python 3.11+ is required. Run `python main.py` for command-line projects or `python app.py` for Flask projects. Flask apps listen only at http://127.0.0.1:5000 with debug disabled. Flask is already available on this Mac; no package was installed. On another machine install requirements.txt in your own environment.

Run checks with `python -B -m unittest -v`. Check results distinguish local behavior from external services and browser testing. No emails, uploads or other external account changes were performed.

## Optional SMTP delivery

Preview stays the default. Set SMTP_HOST, SMTP_PORT (587), SMTP_USER, SMTP_PASSWORD, and SMTP_FROM in your shell. `python main.py birthdays.csv --sender you@example.com --send` sends due messages over authenticated STARTTLS. No scheduler or real messages were executed during verification.

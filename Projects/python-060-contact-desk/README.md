# Contact Desk

A Flask contact page with a validated POST form, CSRF protection, rate limiting and authenticated STARTTLS email delivery. Recipient and SMTP settings stay server-side. Without configured delivery the page clearly reports that no message was sent.

## Run

Use Python 3.12. Install requirements.txt in your own virtual environment. From this folder:

```sh
python app.py
```

## Verification

`python -m unittest -v` tests the documented behavior with isolated fixtures. Live private accounts are not configured and no real messages or account changes are performed by the test suite. Preview and live actions are distinguished explicitly.

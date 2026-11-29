# Flight Club

Run `python main.py ORIGIN YYYY-MM-DD` to preview deals and subscriber count from the configured sheets. --send sends individual TLS-protected email messages to the explicit subscriber list; there is no automatic mailing schedule. Keep the subscriber list restricted to people who requested alerts.

Python 3.11+; standard library only. Configure environment variables using the names in .env.example (do not commit actual secrets). Run `python -B -m unittest -v` for fixture-based integration tests. Every network request has a timeout; redirects and secret-bearing error logs are rejected. Read/write actions are explicit command flags, and no outbound messages or account writes were executed during development.

Provider request/response tests passed with controlled fixtures. Live account integration still requires your own credentials and is not represented as verified.

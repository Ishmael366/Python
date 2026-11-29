# Motion Log

Run `python main.py "ran for 30 minutes"` to parse a natural-language exercise description. --write appends the returned activity rows to your configured Sheety workouts sheet. Exercise estimates come from the configured provider and are not medical measurements.

Python 3.11+; standard library only. Configure environment variables using the names in .env.example (do not commit actual secrets). Run `python -B -m unittest -v` for fixture-based integration tests. Every network request has a timeout; redirects and secret-bearing error logs are rejected. Read/write actions are explicit command flags, and no outbound messages or account writes were executed during development.

Provider request/response tests passed with controlled fixtures. Live account integration still requires your own credentials and is not represented as verified.

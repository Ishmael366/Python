# Rain Watch

Run `python main.py --lat 51.5 --lon -0.1` to inspect the next 12 hours. Add --send only when you intend to send the configured SMS. Uses OpenWeather forecast and Twilio Messages APIs; no background schedule is installed.

Python 3.11+; standard library only. Configure environment variables using the names in .env.example (do not commit actual secrets). Run `python -B -m unittest -v` for fixture-based integration tests. Every network request has a timeout; redirects and secret-bearing error logs are rejected. Read/write actions are explicit command flags, and no outbound messages or account writes were executed during development.

Provider request/response tests passed with controlled fixtures. Live account integration still requires your own credentials and is not represented as verified.

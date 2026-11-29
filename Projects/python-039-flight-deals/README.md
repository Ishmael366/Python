# Fare Finder

Run `python main.py ORIGIN YYYY-MM-DD`. Your Sheety prices sheet supplies destinations (iataCode, lowestPrice, city). Google Flights results are searched through SerpApi, with connecting-flight fallback. --send enables Twilio notifications. No booking, purchase or fare guarantee is made.

Python 3.11+; standard library only. Configure environment variables using the names in .env.example (do not commit actual secrets). Run `python -B -m unittest -v` for fixture-based integration tests. Every network request has a timeout; redirects and secret-bearing error logs are rejected. Read/write actions are explicit command flags, and no outbound messages or account writes were executed during development.

Provider request/response tests passed with controlled fixtures. Live account integration still requires your own credentials and is not represented as verified.

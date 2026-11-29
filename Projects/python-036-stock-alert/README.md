# Market Signal

Run `python main.py SYMBOL "Company Name" --threshold 5`. The latest two available trading-day closes are compared; relevant news is retrieved only above the threshold. --send explicitly enables SMS. This reports observed changes, not investment advice or a trading system.

Python 3.11+; standard library only. Configure environment variables using the names in .env.example (do not commit actual secrets). Run `python -B -m unittest -v` for fixture-based integration tests. Every network request has a timeout; redirects and secret-bearing error logs are rejected. Read/write actions are explicit command flags, and no outbound messages or account writes were executed during development.

Provider request/response tests passed with controlled fixtures. Live account integration still requires your own credentials and is not represented as verified.

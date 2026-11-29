# Pixel Habit

Record, update or remove a pixel in an existing Pixela habit graph. Example: `python main.py add USER GRAPH 20261129 --quantity 3`. Add --write to perform the account change. Account and graph creation are intentionally separate account-setup steps; existing credentials are required.

Python 3.11+; standard library only. Configure environment variables using the names in .env.example (do not commit actual secrets). Run `python -B -m unittest -v` for fixture-based integration tests. Every network request has a timeout; redirects and secret-bearing error logs are rejected. Read/write actions are explicit command flags, and no outbound messages or account writes were executed during development.

Provider request/response tests passed with controlled fixtures. Live account integration still requires your own credentials and is not represented as verified.

## Create the graph

`python main.py create-graph yourusername reading --name "Reading time" --unit minutes` previews a graph definition. With your existing Pixela account and PIXELA_TOKEN configured, append `--write` to create it. Account registration and acceptance of Pixela terms are performed by you, not this program.

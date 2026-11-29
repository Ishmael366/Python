# Link Observer

A custom website crawler that builds an auditable CSV of page titles, canonical URLs, and outgoing links. It respects robots.txt, limits traversal to one origin, bounds page count and response size, waits between requests, and avoids authenticated pages.

## Run

Use Python 3.12. Install requirements.txt in your own virtual environment. From this folder:

```sh
python main.py https://example.com --pages 5
```

## Verification

`python -m unittest -v` tests the documented behavior with isolated fixtures. Live private accounts are not configured and no real messages or account changes are performed by the test suite. Preview and live actions are distinguished explicitly.

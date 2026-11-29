# Time Machine

A dated chart scraper and Spotify playlist builder with a preview-first workflow, OAuth authorization-code PKCE, track matching, deduplication, unmatched-song reporting and explicit private playlist creation. It uses the current /me/playlists and /items API endpoints; Spotify developer-account eligibility and chart access remain external requirements.

## Run

Use Python 3.12. Install requirements.txt in your own virtual environment. From this folder:

```sh
python main.py 2000-01-01
# --resolve authorizes read-only matching; --write explicitly creates a private playlist
```

## Verification

`python -m unittest -v` tests the documented behavior with isolated fixtures. Live private accounts are not configured and no real messages or account changes are performed by the test suite. Preview and live actions are distinguished explicitly.

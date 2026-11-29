# Studio Card

A responsive personal name-card website served through Flask and Jinja. It introduces Daniel Nguyen, links directly to the existing portfolio and GitHub profile, and uses a reusable page template with an original CSS monogram. The website provides the actual small Flask build rather than a screenshot-only page.

## Run

Use Python 3.12. Install requirements.txt in your own virtual environment. From this folder:

```sh
python app.py
```

## Verification

`python -m unittest -v` tests the documented behavior with isolated fixtures. Live private accounts are not configured and no real messages or account changes are performed by the test suite. Preview and live actions are distinguished explicitly.

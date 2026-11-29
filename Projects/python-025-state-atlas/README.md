# State Atlas

A 50-state geography quiz backed by a Pandas CSV. An original labeled tile cartogram places each correct answer, tracks the score without duplicates, and exports missed states for later practice. Alaska and Hawaii use inset positions; the cartogram is schematic rather than a geographic boundary map.

## Run

Use Python 3.12. Install requirements.txt in your own virtual environment. From this folder:

```sh
python main.py
```

## Verification

`python -m unittest -v` tests the documented behavior with isolated fixtures. Live private accounts are not configured and no real messages or account changes are performed by the test suite. Preview and live actions are distinguished explicitly.

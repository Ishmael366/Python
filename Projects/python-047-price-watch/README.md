# Price Watch

An HTTPS product-price monitor that extracts structured Product offers or visible price markup, compares exact decimal prices with a threshold, and prepares a price-drop email. Optional SMTP delivery is explicit; blocked or ambiguous product pages fail clearly. The program does not bypass bot protection.

## Run

Use Python 3.12. Install requirements.txt in your own virtual environment. From this folder:

```sh
python main.py https://example.com/product 50 --to reader@example.com
```

## Verification

`python -m unittest -v` tests the documented behavior with isolated fixtures. Live private accounts are not configured and no real messages or account changes are performed by the test suite. Preview and live actions are distinguished explicitly.

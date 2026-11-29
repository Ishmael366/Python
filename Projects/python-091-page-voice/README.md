# Page Voice

An offline PDF-to-audiobook command-line tool. It extracts selected text-bearing pages with pypdf, normalizes whitespace, synthesizes a WAV through a locally installed eSpeak NG executable, and preserves existing outputs. Scanned PDFs require OCR first; encrypted files require an optional password. No document content is uploaded to a speech service.

## Run

Use Python 3.12. Install requirements.txt in your own virtual environment. From this folder:

```sh
python main.py your-document.pdf narration.wav
```

## Verification

`python -m unittest -v` tests the documented behavior with isolated fixtures. Live private accounts are not configured and no real messages or account changes are performed by the test suite. Preview and live actions are distinguished explicitly.

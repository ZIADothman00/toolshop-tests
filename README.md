# Toolshop Tests

API and UI tests for [Toolshop](https://practicesoftwaretesting.com), a practice web shop.
Built with Python, pytest, requests and Playwright.

## Setup (Windows PowerShell)

Needs Python 3.12 and Google Chrome.

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

## Run

```powershell
.venv\Scripts\python -m pytest              # everything
.venv\Scripts\python -m pytest -m api       # API only
.venv\Scripts\python -m pytest -m ui --headed   # UI, with a visible browser
.venv\Scripts\python -m pytest --html=reports/report.html --self-contained-html
```

### Valid-login tests

These two tests are skipped until you set a demo account. Use one of the public
accounts from the Toolshop documentation, never a personal password:

```powershell
$env:TOOLSHOP_EMAIL = "<demo email>"
$env:TOOLSHOP_PASSWORD = "<demo password>"
```

## Structure

- `api/`: API client
- `pages/`: Page Objects
- `tests/`: API and UI tests
- `docs/`: test plan and bug reports

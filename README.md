# Toolshop Tests

[![tests](https://github.com/ZIADothman00/toolshop-tests/actions/workflows/tests.yml/badge.svg)](https://github.com/ZIADothman00/toolshop-tests/actions/workflows/tests.yml)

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

## CI

GitHub Actions runs both suites on every push:

- **API tests** run against the public practice site.
- **UI tests** run against a temporary copy of the shop, started with Docker. The
  public site shows CI machines a human check, and these tests do not try to get
  around it.

The shop is made by [Testsmith](https://github.com/testsmith-io/practice-software-testing)
under its own license. Its code is downloaded for the test run only and is not part
of this repository.

## Structure

- `api/`: API client
- `pages/`: Page Objects
- `tests/`: API and UI tests
- `docs/`: test plan and bug reports

# Automation Testing: SauceDemo (Python + Playwright + pytest)

Page Object Model framework automating the SauceDemo flows documented in `../01-SauceDemo-Testing`.

## Structure
```
04-Automation-Testing/
├── pages/        # Page objects (login, inventory, cart, checkout)
├── tests/        # pytest test files
├── pytest.ini    # markers + HTML report config
└── requirements.txt
```

## Setup
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install
```

## Run
```bash
pytest                          # all tests + HTML report in reports/report.html
pytest -m smoke                 # smoke only
pytest -m regression            # regression only
pytest --headed                 # watch the browser
pytest --browser firefox        # another browser
```

## Test coverage
Login (valid / invalid / empty / locked user), inventory sorting, cart add/remove, checkout validation and completion.

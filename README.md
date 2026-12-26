# Python Playwright + REST API QA Automation Framework

![QA Automation Smoke Tests](https://github.com/<YOUR_GITHUB_USERNAME>/python-playwright-api-qa/actions/workflows/smoke_test.yml/badge.svg)

Clean-room Python test automation demo covering **headless UI E2E tests (Playwright + Page Object Model)**, **REST API smoke checks (Requests + Pytest)**, and **automated GitHub Actions CI reporting**.

## Structure
- `pages/` — Typed Page Object Models (`LoginPage`, `InventoryPage`)
- `tests/test_ui_smoke.py` — UI end-to-end tests against SauceDemo (auto-waiting `expect` assertions)
- `tests/test_api_smoke.py` — REST API schema, 404, POST echo, and latency checks against JSONPlaceholder
- `.github/workflows/smoke_test.yml` — Automated headless CI pipeline with JUnit XML & failure screenshot artifacts

## Quick Run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -m api -v
playwright install chromium   # Ubuntu/Debian can add --with-deps
pytest -m ui -v --screenshot=only-on-failure
```

## Available for Fixed-Scope QA Automation Work (Async-Friendly)
- Stabilizing flaky Playwright / Selenium / Pytest suites
- Building REST API smoke-test packs integrated with GitHub Actions CI
- One-off Python data cleanup & workflow automation scripts

*License: MIT — Clean-room independent build; zero proprietary code or client data.*

# Playwright Demo - BDD Automation Framework (Python)

A professional Playwright automation framework using pytest-bdd approach with best practices.

## Features
- ✅ Behavior-Driven Development (BDD) using Gherkin
- ✅ Page Object Model (POM)
- ✅ Parallel execution support
- ✅ Detailed HTML reporting
- ✅ Reusable fixtures and helpers
- ✅ Cross-browser testing

## Setup

### Prerequisites
- Python 3.8+
- pip

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install
```

## Project Structure

```
playwright_demo/
├── features/
│   └── login.feature          # Gherkin feature files
├── tests/
│   └── test_login.py          # Test scenarios with step definitions
├── pages/
│   ├── base_page.py           # Base page object
│   └── login_page.py          # Login page object
├── conftest.py                # Pytest fixtures and hooks
├── requirements.txt
├── package.json
└── README.md
```

## Running Tests

```bash
# Run all tests
pytest

# Run with headed browser
pytest --headed

# Run specific test
pytest tests/test_login.py -v

# Generate HTML report
pytest --html=report.html --self-contained-html

# Run in parallel (requires pytest-xdist)
pytest -n auto
```

## Test Website
- **URL**: https://practicetestautomation.com/practice-test-login/
- **Demo Credentials**: 
  - Username: `student`
  - Password: `Password123`

## Framework Highlights
- Page Object Model for maintainability
- Pytest-BDD for readable test scenarios
- Playwright for cross-browser testing
- Comprehensive error logging and screenshots
- Fixture-based setup/teardown

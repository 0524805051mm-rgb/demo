# Sauce Demo QA Automation Suite

A Python-based automation project for testing the Sauce Demo web application using Selenium WebDriver and PyTest.

## Tech Stack
- Python
- Selenium WebDriver
- PyTest
- Chrome / ChromeDriver
- Page Object Model

## Project Structure
- `Pages/`
  - `a_login_page.py` — login page object
  - `b_products_page.py` — products page object
  - `c_cart_page.py` — cart and checkout page object
- `Test/`
  - `test_pytest.py` — basic test example
  - `test_smoke.py` — smoke flow test covering login, add to cart, and checkout
- `conftest.py` — PyTest fixture setup and browser initialization
- `README.md` — project documentation
- `.gitignore` — repository ignore rules

## Installation
1. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install selenium pytest
   ```
3. Install Chrome and ChromeDriver:
   - Ensure Google Chrome is installed.
   - Ensure ChromeDriver is installed and available on your `PATH`.
   - On macOS, you can install ChromeDriver via Homebrew if needed:
     ```bash
     brew install --cask chromedriver
     ```

## How to Run Tests
Run the full test suite:
```bash
pytest
```

Run a specific test file:
```bash
pytest Test/test_smoke.py
```

Run a single test or subset by keyword:
```bash
pytest -k smoke
```

## Environment Setup
- Use Python 3.8 or newer.
- Activate the virtual environment before running tests.
- Verify that ChromeDriver matches the installed Chrome browser version.
- If ChromeDriver is not on `PATH`, add it or update the system configuration accordingly.

## Reporting
- This repository does not include a dedicated test reporting tool such as Allure or HTML report generation.
- Test results are available through PyTest console output.

## CI/CD
- No CI/CD configuration files were detected in this repository.
- To add CI/CD support, use GitHub Actions, GitLab CI, or another pipeline provider and run `pytest` as part of the workflow.

## Example Commands
```bash
python3 -m venv venv
source venv/bin/activate
pip install selenium pytest
pytest
pytest Test/test_smoke.py
```

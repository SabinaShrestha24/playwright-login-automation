# Playwright Login Automation

This project demonstrates UI test automation using Playwright, Python, and pytest.

It was created as part of my transition from Selenium-based login automation to Playwright, helping me gain experience with a modern web automation framework.

The tests automate login and logout scenarios for the SauceDemo sample e-commerce application (https://www.saucedemo.com/) using a Page Object Model (POM) structure commonly used in real automation frameworks.

---

## Covered Scenarios

### Login Tests
- Valid login
- Invalid password
- Empty username
- Empty password
- Negative login scenarios using parameterization

### Logout Test
- Successful login
- Logout from inventory page
- Verify return to login screen

---

## Tech Stack

- Python
- Playwright
- pytest
- Page Object Model (POM)
- pytest-html (test reporting)

---

## Project Structure

playwright-login-automation/
│
├── pages/
│   └── login_page.py
│
├── tests/
│   ├── test_login.py
│   └── test_logout.py
│
├── utils/
│   └── config.py
│
├── screenshots/
│
├── conftest.py
├── requirements.txt
├── pytest.ini
├── README.md
└── .gitignore

---

## Installation

Install project dependencies:

pip install -r requirements.txt

Install Playwright browsers:

playwright install

---

## Running Tests

Run the test suite:

pytest

An HTML test report will be generated:

report.html

Open the report:

open report.html

---

## Key Features

- Automated login and logout validation
- Page Object Model framework structure
- Parameterized negative test cases
- HTML test reporting
- Screenshot capture on test failure

---

## Learning Outcome

Through this project I practiced:

- Building UI automation using Playwright
- Structuring test frameworks with pytest
- Implementing Page Object Model
- Writing positive and negative UI test scenarios
- Debugging locator issues and improving test reliability

This project represents my transition from Selenium to Playwright while learning modern test automation practices.
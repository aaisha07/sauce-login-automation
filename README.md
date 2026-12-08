# SauceDemo Login Automation

## Project Description
Automates the valid-login flow on SauceDemo using Selenium WebDriver, Pytest, and the Page Object Model (POM).

## Website Under Test
https://www.saucedemo.com/

## Technologies
- Python
- Selenium WebDriver
- Pytest
- Page Object Model (POM)

## Project Structure
```text
sauce_login_automation/
├── pages/
│   ├── __init__.py
│   ├── base_page.py
│   └── login_page.py
├── tests/
│   ├── __init__.py
│   └── test_login.py
├── conftest.py
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md
```

## Setup
1. Clone the repository:
   `git clone <your-repository-url>`
2. Enter the project folder:
   `cd sauce_login_automation`
3. Install dependencies:
   `python -m pip install -r requirements.txt`

## Run Tests
`python -m pytest -v`

## Test Scenario
- Open SauceDemo.
- Enter valid standard-user credentials.
- Click Login.
- Verify the page title is `Swag Labs`.

## Page Object Model
- `BasePage`: reusable Selenium actions.
- `LoginPage`: login-page locators and actions.
- `test_login.py`: test scenario and assertion.
- `conftest.py`: browser setup and teardown.

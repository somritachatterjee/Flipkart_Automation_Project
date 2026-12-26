# Flipkart UI Automation Testing

# Flipkart UI Automation Testing

A beginner-level web UI automation project using Python, Selenium WebDriver and Pytest.

## Project Overview

This project automates a few basic user interactions on the Flipkart website. It is built to practise Selenium automation, Pytest and the Page Object Model (POM) design pattern.

## Technologies Used

- Python 3.12
- Selenium WebDriver
- Pytest
- pytest-html
- Git and GitHub

## Test Scenarios

| Test Case | Description | Status |
|---|---|---|
| Homepage Test | Verify that the Flipkart homepage opens successfully | Passed |
| Product Search Test | Search for a product using the search box | Passed |
| Product Listing Test | Verify that product listings are displayed | Passed |

## Project Structure

```text
Flipkart_Automation_Project/
│
├── pages/
│   ├── home_page.py
│   └── search_results_page.py
│
├── tests/
│   ├── test_homepage.py
│   ├── test_search.py
│   └── test_product_listing.py
│
├── test_data/
├── reports/
│   └── report.html
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## Framework Details

- Page Object Model (POM) for maintaining page-related methods.
- Pytest for test execution.
- Pytest fixtures for WebDriver setup and teardown.
- Explicit waits for handling page loading.
- HTML test report generation using pytest-html.

## Setup Instructions

Clone the repository:

```text
git clone https://github.com/somritachatterjee/Flipkart_Automation_Project.git
```

Open the project folder:

```text
cd Flipkart_Automation_Project
```

Create a virtual environment:

```text
python -m venv venv
```

Activate the virtual environment in Windows PowerShell:

```text
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```text
pip install -r requirements.txt
```

## Run Tests

Run all tests:

```text
python -m pytest -v -s
```

Generate an HTML report:

```text
python -m pytest -v -s --html=reports/report.html --self-contained-html
```

Open `reports/report.html` in a browser to view the test results.

## Project Scope

This project currently covers basic public website UI testing, including homepage loading, product search and product listing verification.

Login, registration, checkout, payment and order placement are not included.

## Future Improvements

- Add negative test scenarios.
- Add test data management.
- Capture screenshots when tests fail.
- Add cross-browser testing.
- Integrate automated test execution with GitHub Actions.

## Author

**Somrita Chatterjee**

Aspiring QA Engineer | Python | Selenium | Pytest

GitHub: https://github.com/somritachatterjee
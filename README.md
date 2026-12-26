# Flipkart UI Automation Testing Project

## Project Overview
This project automates selected user-interface test scenarios on the Flipkart website using Selenium WebDriver and Python.

The project follows the Page Object Model (POM) design pattern and uses Pytest for test execution and reporting.

## Technologies Used
- Python 3.12
- Selenium WebDriver
- Pytest
- pytest-html
- Git and GitHub
- Visual Studio Code

## Test Scenarios
1. Verify that the Flipkart homepage opens successfully.
2. Verify product search functionality.
3. Verify that product listings are displayed after searching.

## Framework Features
- Page Object Model (POM)
- Pytest fixtures for browser setup and teardown
- Explicit waits for reliable element interaction
- Automated browser execution using Chrome
- HTML test report generation
- Screenshot capture when a test fails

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
├── reports/
│   ├── report.html
│   └── screenshots/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run the Project

### 1. Clone the repository
```bash
git clone https://github.com/somritachatterjee/Flipkart_Automation_Project.git
```

### 2. Navigate to the project directory
```bash
cd Flipkart_Automation_Project
```

### 3. Create a virtual environment
```bash
python -m venv venv
```

### 4. Activate the virtual environment
```bash
venv\Scripts\activate
```

### 5. Install dependencies
```bash
pip install -r requirements.txt
```

### 6. Run all tests and generate the HTML report
```bash
python -m pytest -v -s --html=reports/report.html --self-contained-html
```

## Test Report
The HTML test report is generated at:

`reports/report.html`

## Scope
This project focuses on basic Flipkart UI automation, including homepage validation, product search, and product listing verification.

Login, registration, checkout, payment, and order placement are outside the current scope.

## Future Enhancements
- Data-driven testing
- Cross-browser testing
- GitHub Actions CI/CD integration
- Improved test logging and reporting

## Author
Somrita Chatterjee

Aspiring QA Engineer
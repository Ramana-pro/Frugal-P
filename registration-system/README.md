Intelligent Registration System – Automation Project
Project Overview
This project demonstrates the development and automation testing of an Intelligent Registration System. The application is built using HTML, CSS, and JavaScript, with automation testing performed using Selenium WebDriver and Python.

Technologies Used
HTML, CSS, JavaScript
Selenium WebDriver
Python
Chrome Browser
webdriver-manager

Project Structure

registration-system
│
├── index.html
├── style.css
├── script.js
│
├── automation
│   ├── registration_test.py
│   └── screenshots
│       ├── error-state.png
│       ├── success-state.png
│       └── logic-validation.png
│
└── README.md



Automation Scenarios Covered
1. Negative Test Scenario
Mandatory field validation (Last Name empty)

Error message validation
------------------------------------------
2. Positive Test Scenario
Successful form submission with valid inputs

Success message validation
------------------------------------
3. Logic Validation Scenario
Country-State-City dropdown dependency

Password mismatch validation
-------------------------------


How to Run Automation
Install Python 3.x

Install required libraries:
pip install selenium webdriver-manager


Navigate to automation folder:
cd automation


Run the test:
python registration_test.py


Automation Result
All test scenarios executed successfully, and screenshots were captured as proof of execution.

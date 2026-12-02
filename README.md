# Skillgun Website Automation Testing Project

## Project Overview

The **Skillgun Website Automation Testing Project** is a web application automation framework developed using Python, Selenium WebDriver, Pytest, and the Page Object Model (POM) design pattern.

The project automates various functionalities of the Skillgun website, including user login, profile management, placement drives, resume uploading, interview schedules, attendance, and course materials.

The framework separates web page elements and their actions from test scripts, making the automation code more organized, reusable, and maintainable.

## Objectives

- Automate important functionalities of the Skillgun website.
- Implement the Page Object Model (POM) design pattern.
- Reduce repetitive manual testing efforts.
- Validate application navigation and page functionality.
- Improve code reusability and maintainability.
- Execute automated test cases using Pytest.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Selenium WebDriver | Browser automation |
| Pytest | Test execution framework |
| Selenium PageFactory | Page Object Model implementation |
| PyCharm | Development environment |
| Google Chrome | Automation browser |
| Git & GitHub | Version control and project hosting |

## Project Architecture

This project follows the Page Object Model (POM) architecture.

The framework is divided into two major components:

1. **Page Layer:** Contains individual Python classes for website pages, locators, and page actions.
2. **Test Layer:** Contains Pytest test cases that interact with page classes and validate application behavior.

### Folder Structure

```text
AutomationProjectPOM/
│
├── src/
│   └── pages/
│       ├── applieddrives.py
│       ├── attendeddrives.py
│       ├── coursematerials.py
│       ├── displayattendance.py
│       ├── editcontactdetails.py
│       ├── editeducationdetails.py
│       ├── gohome.py
│       ├── inertviewschedules.py
│       ├── mockinterview.py
│       ├── newplacementdriveapply.py
│       ├── profilesettings.py
│       ├── referafriend.py
│       ├── scheduledrives.py
│       ├── self_introduction.py
│       ├── skillgunmain.py
│       └── uploadresume.py
│
├── test/
│   └── test_skillgun.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Page Object Model (POM)

The Page Object Model is a design pattern used in Selenium automation testing.

In this project:

- Each web page or functionality has a separate Python class.
- Web elements are identified using Selenium locators such as ID and XPath.
- Page actions are implemented as reusable methods.
- Test scripts call these methods instead of directly writing locators in every test case.

### Example

**Page Class – skillgunmain.py**

The SkillgunMain class contains the login page locators and methods for entering mobile number, email, password, accepting the policy agreement, and clicking the login button.

**Test Class – test_skillgun.py**

The test script creates an object of SkillgunMain and calls its methods to perform the login operation.

This separation makes the framework easier to maintain and update.

## Automated Test Scenarios

The project includes automation scenarios for:

1. User Login
2. New Placement Drive
3. Profile Settings
4. Edit Education Details
5. Edit Contact Details
6. Upload Resume
7. Interview Schedules
8. Applied Placement Drives
9. Attended Placement Drives
10. Course Materials
11. Mock Interview
12. Scheduled Drive Tests
13. Self Introduction
14. Refer a Friend
15. Student Attendance

The test cases use assertions to validate page navigation and expected URL patterns.

**Note:** Login includes a manually entered CAPTCHA step.

## Installation and Setup

### Prerequisites

- Python installed
- PyCharm IDE
- Google Chrome browser
- Git installed

### Step 1: Clone the Repository

```bash
git clone https://github.com/SaiAmulya13/Skillgun_Automation-POM-_project.git
```

### Step 2: Open the Project

Open the cloned project folder in PyCharm.

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment in Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Execute Test Cases

Run the complete test file:

```bash
pytest -v test/test_skillgun.py
```

To execute a specific test:

```bash
pytest -v test/test_skillgun.py::test_skillgun_login
```

## Execution Flow

1. Launch the Chrome browser using Selenium WebDriver.
2. Navigate to the Skillgun website.
3. Create page class objects.
4. Locate and interact with web elements through PageFactory.
5. Execute test scenarios using Pytest.
6. Validate navigation using assertions.
7. Report test execution results through Pytest.

## Key Features

- Page Object Model implementation.
- Reusable page classes and methods.
- Selenium WebDriver browser automation.
- Pytest-based test execution.
- XPath and ID-based element identification.
- Automated validation using assertions.
- Functional testing of multiple website modules.

## Future Enhancements

- Implement Pytest fixtures for browser setup and teardown.
- Use environment variables for secure login credentials.
- Replace fixed delays with explicit WebDriver waits.
- Add HTML test execution reports.
- Implement logging and screenshot capture on test failures.
- Integrate the framework with Jenkins or GitHub Actions.

## Author

**Sai Amulya**

GitHub: https://github.com/SaiAmulya13

## Conclusion

This project demonstrates the implementation of Selenium automation testing using Python, Pytest, and the Page Object Model design pattern. It provides reusable page classes and automated test scenarios for validating multiple functionalities of the Skillgun website.

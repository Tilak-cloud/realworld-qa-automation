# RealWorld API — QA Automation Framework

A Python-based API test automation framework built using `requests` and `pytest`, designed to test the RealWorld API implemented with Django Ninja.

This project demonstrates API testing fundamentals, test organization, reusable fixtures, response validation, negative testing, defect documentation, and Git-based version control.

## Project Overview

The framework tests REST API endpoints exposed by the RealWorld Django Ninja application.

**Application Under Test (AUT):** RealWorld Django Ninja API

**Backend repository:** https://github.com/c4ffein/realworld-django-ninja

The backend is an independently maintained open-source project. It is used as the Application Under Test and is not developed or owned by this QA automation project.

The backend includes an MIT License. Please refer to its original repository and LICENSE file for licensing terms and required notices.

Credit goes to c4ffein and the backend contributors, as well as the original RealWorld project.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Requests | Sending HTTP API requests |
| pytest | Test execution and test organization |
| pytest-html | HTML test reports |
| Git | Version control |
| GitHub | Repository hosting |
| GitHub Actions | Planned continuous integration |

## Project Structure

```text
realworld-qa-automation/
│
├── tests/
│   ├── test_users.py
│   ├── test_articles.py
│   ├── test_comments.py
│   └── test_profiles.py
│
├── .gitignore
├── config.py
├── conftest.py
├── pytest.ini
├── requirements.txt
├── DAY5.md
└── DEFECT_API-007.md
```

## API Test Coverage

| Area | Scenarios |
|---|---|
| Users | Registration, duplicate registration, login, invalid credentials |
| Authentication | Current user retrieval, missing token, invalid token, malformed token |
| Articles | Create, retrieve, update, delete, validation |
| Article filtering | Pagination, tags, favorited users |
| Comments | Create comments, missing comment body, nonexistent article |
| Profiles | Retrieve existing and nonexistent profiles |

The tests include positive scenarios, negative scenarios, status-code validation, and response-schema assertions.

## Framework Features

- **Reusable fixtures:** Shared test setup and test users are managed in `conftest.py`.
- **Request timeouts:** HTTP requests use a configured timeout.
- **Pytest markers:** Smoke and regression tests can be selected independently.
- **Assertion messages:** Assertions include useful failure context.
- **HTML reporting:** Test execution results can be exported using pytest-html.
- **Defect documentation:** Known backend issues are recorded separately.

## Known Backend Defect

**API-007 — Invalid authentication token returns HTTP 500**

The `GET /api/user` endpoint currently returns HTTP 500 for invalid or malformed bearer tokens, whereas HTTP 401 is expected.

The automation tests intentionally assert the expected HTTP 401 response. They are not modified to accept the incorrect backend response.

See [DEFECT_API-007.md](DEFECT_API-007.md) for details.

## Prerequisites

- Python 3
- Git
- The RealWorld Django Ninja backend running locally
- Internet access for cloning repositories and installing dependencies

## Setup

### 1. Clone this QA automation repository

```bash
git clone https://github.com/Tilak-cloud/realworld-qa-automation.git
cd realworld-qa-automation
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Start the backend

Clone and configure the backend separately by following its official setup instructions:

https://github.com/c4ffein/realworld-django-ninja

The automation framework currently targets:

```text
http://127.0.0.1:8000
```

Make sure the backend is running before executing the tests.

## Running Tests

Run the complete test suite:

```powershell
python -m pytest -v
```

Run smoke tests:

```powershell
python -m pytest -m smoke -v
```

Run regression tests:

```powershell
python -m pytest -m regression -v
```

Generate an HTML report:

```powershell
New-Item -ItemType Directory -Force reports
python -m pytest -v --html=reports/day5-report.html --self-contained-html
```

Open the report:

```powershell
Invoke-Item .\reports\day5-report.html
```

Generated reports and virtual environment files are excluded from Git using `.gitignore`.

## Continuous Integration

GitHub Actions integration is planned as the next development step.

The workflow will need to provision and start the Django Ninja backend before executing the API automation tests because GitHub-hosted runners cannot access a backend running only on a developer's local machine.

## Learning Objectives

This project was developed to practise:

- Python API automation using Requests
- pytest fixtures, markers, and parametrization
- HTTP methods and status codes
- Authentication and authorization testing
- Positive and negative API testing
- JSON response validation
- Query parameters and pagination
- Request timeouts
- HTML test reporting
- Defect identification and documentation
- Git and GitHub version control
- Continuous integration using GitHub Actions

## Repository

https://github.com/Tilak-cloud/realworld-qa-automation
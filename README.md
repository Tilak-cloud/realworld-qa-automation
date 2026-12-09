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
| GitHub Actions | Continuous integration |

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
| Tags | Retrieve tags and validate response structure |
| Articles | List, create, retrieve, update, delete, missing title, nonexistent article |
| Article filtering | Pagination, filter by tag, filter by favorited user |
| Favorites | Favorite an article and validate favorited status |
| Comments | List, create, missing comment body, delete |
| Profiles | Retrieve existing and nonexistent profiles, follow, unfollow |

The tests include positive and negative scenarios, HTTP status-code validation, response structure and data-type assertions, authentication checks, and query parameter testing.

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

The two tests covering API-007 are reported as expected failures (XFAIL)
in pytest and GitHub Actions. They continue to assert the expected HTTP
401 response. Strict XFAIL handling ensures that a backend fix is detected
and the test classification can then be removed.

See [DEFECT_API-007.md](DEFECT_API-007.md) for details.

## Prerequisites

- Python 3.12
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

The project uses GitHub Actions to run the API automation test suite
automatically on pushes and pull requests to the main branch.

The workflow:
- Checks out the QA automation repository and backend repository.
- Sets up Python 3.12.
- Installs backend and QA dependencies.
- Runs database migrations.
- Starts the Django Ninja backend.
- Executes the pytest suite.
- Uploads the HTML test report and backend log as workflow artifacts.

The workflow runs the backend directly using Python; Docker is not required.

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
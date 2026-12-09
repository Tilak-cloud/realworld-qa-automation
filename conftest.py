
import pytest
import requests

from config import BASE_URL, REQUEST_TIMEOUT


TEST_USER = {
    "email": "qa_user_3@example.com",
    "password": "TestPass@1",
    "username": "qa_user_3",
}


@pytest.fixture(scope="session", autouse=True)
def ensure_test_user():
    """Create the shared test account if it does not already exist."""
    url = f"{BASE_URL}/api/users"

    data = {
        "user": TEST_USER
    }

    response = requests.post(
        url,
        json=data,
        timeout=REQUEST_TIMEOUT
    )

    assert response.status_code in (201, 409), (
        f"Expected HTTP 201 or 409 when preparing test user, "
        f"got {response.status_code}: {response.text}"
    )


@pytest.fixture
def auth_headers(ensure_test_user):
    """Log in with the shared test account and return its auth header."""
    url = f"{BASE_URL}/api/users/login"

    data = {
        "user": {
            "email": TEST_USER["email"],
            "password": TEST_USER["password"]
        }
    }

    response = requests.post(
        url,
        json=data,
        timeout=REQUEST_TIMEOUT
    )

    assert response.status_code == 200, (
        f"Expected HTTP 200, got {response.status_code}: {response.text}"
    )

    response_data = response.json()

    assert "user" in response_data
    assert "token" in response_data["user"]
    assert response_data["user"]["email"] == TEST_USER["email"]

    token = response_data["user"]["token"]

    assert isinstance(token, str) and token.strip() != "", (
        "Authentication token should be a non-empty string"
    )

    return {
        "Authorization": f"Bearer {token}"
    }

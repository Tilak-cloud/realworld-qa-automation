import requests
import pytest
import uuid
from config import BASE_URL, REQUEST_TIMEOUT

@pytest.mark.smoke
def test_get_tags():
    url=f"{BASE_URL}/api/tags"

    response=requests.get(url, timeout=REQUEST_TIMEOUT)

    assert response.status_code == 200, "Expected HTTP 200, got " + str(response.status_code)

    response_data = response.json()

    assert "tags" in response_data

    assert isinstance(response_data["tags"],list)

def test_register_user():
    url=f"{BASE_URL}/api/users"

    value=str(uuid.uuid4())
    data={
        "user": {
            "email": f"qa_user_{value}@example.com",
            "password": "TestPass@1",
            "username": f"qa_user_{value}"
        }
    }

    response=requests.post(url,json=data, timeout=REQUEST_TIMEOUT)

    assert response.status_code == 201, "Expected HTTP 201, got " + str(response.status_code)

    response_data=response.json()

    assert response_data["user"]["username"] == data["user"]["username"]
    assert response_data["user"]["email"] == data["user"]["email"]

def test_register_duplicate_user():
    url=f"{BASE_URL}/api/users"

    data={
        "user": {
            "email": "qa_user_3@example.com",
            "password": "TestPass@1",
            "username": "qa_user_3"
        }
    }

    response=requests.post(url,json=data, timeout=REQUEST_TIMEOUT)

    assert response.status_code == 409, "Expected HTTP 409, got " + str(response.status_code)

@pytest.mark.smoke
def test_login_user():
    url=f"{BASE_URL}/api/users/login"

    data={
    "user": {
        "email": "qa_user_3@example.com",
        "password": "TestPass@1"
        }
    }

    response=requests.post(url,json=data, timeout=REQUEST_TIMEOUT)

    assert response.status_code == 200, "Expected HTTP 200, got " + str(response.status_code)

    response_data=response.json()
    token=response_data["user"]["token"]

    assert data["user"]["email"] == response_data["user"]["email"]
    assert "token" in response_data["user"]
    assert isinstance(token,str) and token.strip() != ""

@pytest.mark.regression
def test_login_invalid_credentials():
    url=f"{BASE_URL}/api/users/login"

    data={
    "user": {
        "email": "qa_user_3@example.com",
        "password": "TestPass"
        }
    }

    response=requests.post(url,json=data, timeout=REQUEST_TIMEOUT)

    assert response.status_code == 401, "Expected HTTP 401, got " + str(response.status_code)


def test_get_current_user(auth_headers):
    user_url=f"{BASE_URL}/api/user"

    get_response=requests.get(user_url,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    get_response_data=get_response.json()

    assert get_response.status_code == 200, "Expected HTTP 200, got " + str(get_response.status_code)
    assert get_response_data["user"]["email"] == "qa_user_3@example.com"

@pytest.mark.xfail(
    reason="API-007: Backend returns HTTP 500 instead of expected HTTP 401",
    strict=True
)
def test_get_current_user_malformed_token():
    user_url=f"{BASE_URL}/api/user"
    header={"Authorization" : f"Bearer abc"}
    get_response=requests.get(user_url,headers=header, timeout=REQUEST_TIMEOUT)

    assert get_response.status_code == 401, "Expected HTTP 401, got " + str(get_response.status_code)

@pytest.mark.regression
def test_get_current_user_without_token():
    user_url=f"{BASE_URL}/api/user"

    get_response=requests.get(user_url, timeout=REQUEST_TIMEOUT)
    assert get_response.status_code == 401, "Expected HTTP 401, got " + str(get_response.status_code)

@pytest.mark.xfail(
    reason="API-007: Backend returns HTTP 500 instead of expected HTTP 401",
    strict=True
)
def test_get_current_user_invalid_token():
    user_url=f"{BASE_URL}/api/user"

    header={"Authorization": "Bearer invalid_token_123"}

    response=requests.get(user_url,headers=header, timeout=REQUEST_TIMEOUT)

    assert response.status_code == 401, "Expected HTTP 401, got " + str(response.status_code)
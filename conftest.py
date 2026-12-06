import pytest
import requests
from config import BASE_URL, REQUEST_TIMEOUT

@pytest.fixture
def auth_headers():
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
    assert "token" in response_data["user"]
    token=response_data["user"]["token"]

    assert data["user"]["email"] == response_data["user"]["email"]
    assert isinstance(token,str) and token.strip() != ""
    header={"Authorization": f"Bearer {token}"}

    return header
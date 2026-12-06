import requests
import pytest
from config import BASE_URL, REQUEST_TIMEOUT


def test_profile_follow_unfollow(auth_headers):
    # Prepare the user we want to follow
    target_user = {
        "user": {
            "username": "qa_user_5",
            "email": "qa_user_5@example.com",
            "password": "TestPass@1"
        }
    }

    create_url = f"{BASE_URL}/api/users"
    create_response = requests.post(
        create_url,
        json=target_user,
        timeout=REQUEST_TIMEOUT
    )

    assert create_response.status_code in (201, 409), (
        f"Expected HTTP 201 or 409 when preparing target user, "
        f"got {create_response.status_code}: {create_response.text}"
    )

    username = target_user["user"]["username"]

    # Verify the target user's profile
    get_url = f"{BASE_URL}/api/profiles/{username}"
    get_response = requests.get(
        get_url,
        headers=auth_headers,
        timeout=REQUEST_TIMEOUT
    )

    assert get_response.status_code == 200, (
        f"Expected HTTP 200, got {get_response.status_code}"
    )
    assert "profile" in get_response.json()

    # Follow the target user
    follow_url = f"{BASE_URL}/api/profiles/{username}/follow"
    post_response = requests.post(
        follow_url,
        headers=auth_headers,
        timeout=REQUEST_TIMEOUT
    )

    assert post_response.status_code == 200, (
        f"Expected HTTP 200, got {post_response.status_code}"
    )
    assert post_response.json()["profile"]["following"] is True

    # Unfollow the target user
    delete_response = requests.delete(
        follow_url,
        headers=auth_headers,
        timeout=REQUEST_TIMEOUT
    )

    assert delete_response.status_code == 200, (
        f"Expected HTTP 200, got {delete_response.status_code}"
    )
    assert delete_response.json()["profile"]["following"] is False


@pytest.mark.regression
def test_get_nonexistent_profile():
    get_url = f"{BASE_URL}/api/profiles/nonexistent_user_12345"
    get_response = requests.get(get_url, timeout=REQUEST_TIMEOUT)

    assert get_response.status_code == 404, (
        f"Expected HTTP 404, got {get_response.status_code}"
    )

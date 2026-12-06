import requests
import pytest
from config import BASE_URL, REQUEST_TIMEOUT

def test_profile_follow_unfollow(auth_headers):
    username="qa_user_5"
    get_url=f"{BASE_URL}/api/profiles/{username}"
    get_response=requests.get(get_url,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    get_response_data=get_response.json()
    assert get_response.status_code == 200, "Expected HTTP 200, got " + str(get_response.status_code)
    assert "profile" in get_response_data

    post_url=f"{BASE_URL}/api/profiles/{username}/follow"
    post_response=requests.post(post_url,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    post_response_data=post_response.json()
    assert post_response.status_code == 200, "Expected HTTP 200, got " + str(post_response.status_code)
    assert post_response_data["profile"]["following"] is True

    del_url=f"{BASE_URL}/api/profiles/{username}/follow"
    del_response=requests.delete(del_url,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    del_response_data=del_response.json()
    assert del_response.status_code == 200, "Expected HTTP 200, got " + str(del_response.status_code)
    assert del_response_data["profile"]["following"] is False

@pytest.mark.regression
def test_get_nonexistent_profile():
    get_url=f"{BASE_URL}/api/profiles/nonexistent_user_12345"
    get_response=requests.get(get_url, timeout=REQUEST_TIMEOUT)

    assert get_response.status_code == 404, "Expected HTTP 404, got " + str(get_response.status_code)

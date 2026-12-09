import requests
import pytest
from config import BASE_URL, REQUEST_TIMEOUT

def test_list_comments(auth_headers):
  article_url=f"{BASE_URL}/api/articles"

  article_data={
        "article": {
          "title": "manager",
          "description": "employer",
         "body": "overlooks the workflow",
          "tagList": []
       }
  }
  post_response=requests.post(article_url,json=article_data,headers=auth_headers, timeout=REQUEST_TIMEOUT)
  post_response_data=post_response.json()
  assert post_response.status_code == 201, "Expected HTTP 201, got " + str(post_response.status_code)
  assert isinstance(post_response_data["article"]["slug"],str) and post_response_data["article"]["slug"].strip() != ""
  slug=post_response_data["article"]["slug"]

  get_url=f"{BASE_URL}/api/articles/{slug}/comments"
  get_response=requests.get(get_url,headers=auth_headers, timeout=REQUEST_TIMEOUT)
  get_response_data=get_response.json()
  assert get_response.status_code == 200, "Expected HTTP 200, got " + str(get_response.status_code)
  for comment in get_response_data["comments"]:
    assert isinstance(comment, dict)
    assert "id" in comment
    assert "body" in comment
    assert isinstance(comment["id"], int)
    assert isinstance(comment["body"], str)

def test_create_comment(auth_headers):
    article_url=f"{BASE_URL}/api/articles"

    article_data={
          "article": {
            "title": "comments",
            "description": "information",
            "body": "literal meaning",
            "tagList": []
          }
        }

    post_response=requests.post(article_url,json=article_data,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    post_response_data=post_response.json()
    assert post_response.status_code == 201, "Expected HTTP 201, got " + str(post_response.status_code)
    assert isinstance(post_response_data["article"]["slug"],str) and post_response_data["article"]["slug"].strip() != ""
    slug=post_response_data["article"]["slug"]

    comment_data={
      "comment": {
        "body": "One Article"
      }
    }
    post_url=f"{BASE_URL}/api/articles/{slug}/comments"
    comment_response=requests.post(post_url,headers=auth_headers,json=comment_data, timeout=REQUEST_TIMEOUT)
    comment_response_data=comment_response.json()
    assert comment_response.status_code == 201, "Expected HTTP 201, got " + str(comment_response.status_code)
    assert isinstance(comment_response_data["comment"],dict)
    assert isinstance(comment_response_data["comment"]["id"],int) and comment_response_data["comment"]["id"] > 0
    assert comment_response_data["comment"]["body"] == comment_data["comment"]["body"]
    assert "author" in comment_response_data["comment"]
    assert isinstance(comment_response_data["comment"]["author"], dict)


def test_create_comment_without_body(auth_headers):
    article_url=f"{BASE_URL}/api/articles"

    article_data={
          "article": {
            "title": "comments",
            "description": "information",
            "body": "literal meaning",
            "tagList": []
          }
        }

    post_response=requests.post(article_url,json=article_data,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    post_response_data=post_response.json()
    assert post_response.status_code == 201, "Expected HTTP 201, got " + str(post_response.status_code)
    assert isinstance(post_response_data["article"]["slug"],str) and post_response_data["article"]["slug"].strip() != ""
    slug=post_response_data["article"]["slug"]

    comment_data={
      "comment": {}
    }
    post_url=f"{BASE_URL}/api/articles/{slug}/comments"
    comment_response=requests.post(post_url,headers=auth_headers,json=comment_data, timeout=REQUEST_TIMEOUT)
    assert comment_response.status_code == 422, "Expected HTTP 422, got " + str(comment_response.status_code)

@pytest.mark.regression
def test_delete_comment(auth_headers):
    article_url=f"{BASE_URL}/api/articles"

    article_data={
          "article": {
            "title": "test",
            "description": "checking",
            "body": "go through the things",
            "tagList": []
          }
        }

    post_response=requests.post(article_url,json=article_data,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    post_response_data=post_response.json()
    assert post_response.status_code == 201, "Expected HTTP 201, got " + str(post_response.status_code)
    assert isinstance(post_response_data["article"]["slug"],str) and post_response_data["article"]["slug"].strip() != ""
    slug=post_response_data["article"]["slug"]

    comment_data={
      "comment": {
        "body": "delete Article"
      }
    }
    post_url=f"{BASE_URL}/api/articles/{slug}/comments"
    comment_response=requests.post(post_url,headers=auth_headers,json=comment_data, timeout=REQUEST_TIMEOUT)
    comment_response_data=comment_response.json()
    assert comment_response.status_code == 201, "Expected HTTP 201, got " + str(comment_response.status_code)
    comment_id=comment_response_data["comment"]["id"]

    del_url=f"{BASE_URL}/api/articles/{slug}/comments/{comment_id}"
    del_response=requests.delete(del_url,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    assert del_response.status_code == 204, "Expected HTTP 204, got " + str(del_response.status_code)

    get_url=f"{BASE_URL}/api/articles/{slug}/comments"
    get_response=requests.get(get_url,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    get_response_data=get_response.json()
    assert get_response.status_code == 200, "Expected HTTP 200, got " + str(get_response.status_code)
    assert comment_id not in [comment["id"] for comment in get_response_data["comments"]]
import requests
import pytest
from config import BASE_URL, REQUEST_TIMEOUT


@pytest.mark.regression
def test_list_articles():
    url = f"{BASE_URL}/api/articles"

    response = requests.get(url, timeout=REQUEST_TIMEOUT)

    assert response.status_code == 200, (
        f"Expected HTTP 200, got {response.status_code}"
    )

    response_data = response.json()

    # Validate the top-level response
    assert "articles" in response_data
    assert "articlesCount" in response_data

    assert isinstance(response_data["articles"], list)
    assert isinstance(response_data["articlesCount"], int)

    # Validate every article inside the articles list
    for article in response_data["articles"]:
        # Check required keys
        assert "title" in article
        assert "slug" in article
        assert "description" in article
        assert "createdAt" in article
        assert "updatedAt" in article
        assert "tagList" in article
        assert "author" in article
        assert "favoritesCount" in article
        assert "favorited" in article

        # Check data types
        assert isinstance(article["title"], str)
        assert isinstance(article["slug"], str)
        assert isinstance(article["description"], str)
        assert isinstance(article["createdAt"], str)
        assert isinstance(article["updatedAt"], str)
        assert isinstance(article["tagList"], list)
        assert isinstance(article["author"], dict)
        assert isinstance(article["favoritesCount"], int)
        assert isinstance(article["favorited"], bool)


def test_create_article(auth_headers):
    article_url=f"{BASE_URL}/api/articles"
    article_data={
          "article": {
            "title": "sde role",
            "description": "Jobs",
            "body": "Testing and bug tracking workflow",
            "tagList": []
          }
        }

    post_response=requests.post(article_url,json=article_data,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    post_response_data=post_response.json()
    assert post_response.status_code == 201, "Expected HTTP 201, got " + str(post_response.status_code)
    assert article_data["article"]["title"]==post_response_data["article"]["title"]
    assert isinstance(post_response_data["article"]["slug"],str) and post_response_data["article"]["slug"].strip() != ""

def test_create_article_without_title(auth_headers):
    article_url=f"{BASE_URL}/api/articles"
    article_data={
          "article": {
            "description": "Jobs",
            "body": "Testing and bug tracking workflow",
            "tagList": []
          }
        }

    post_response=requests.post(article_url,json=article_data,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    assert post_response.status_code == 422, "Expected HTTP 422, got " + str(post_response.status_code)

def test_get_created_article(auth_headers):
    article_url=f"{BASE_URL}/api/articles"

    article_data={
          "article": {
            "title": "ai role",
            "description": "Jobs",
            "body": "Testing and bug tracking workflow",
            "tagList": []
          }
        }

    post_response=requests.post(article_url,json=article_data,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    post_response_data=post_response.json()
    assert post_response.status_code == 201, "Expected HTTP 201, got " + str(post_response.status_code)
    slug=post_response_data["article"]["slug"]

    get_url=f"{BASE_URL}/api/articles/{slug}"
    get_response=requests.get(get_url, timeout=REQUEST_TIMEOUT)
    assert get_response.status_code == 200, "Expected HTTP 200, got " + str(get_response.status_code)
    get_response_data=get_response.json()
    assert "article" in get_response_data
    assert slug == get_response_data["article"]["slug"]
    assert article_data["article"]["title"] == get_response_data["article"]["title"]

def test_get_nonexistent_article():
    get_url=f"{BASE_URL}/api/articles/article-12345"
    get_response=requests.get(get_url, timeout=REQUEST_TIMEOUT)
    assert get_response.status_code == 404, "Expected HTTP 404, got " + str(get_response.status_code)

@pytest.mark.regression
def test_update_article(auth_headers):
    article_url=f"{BASE_URL}/api/articles"

    article_data={
          "article": {
            "title": "Role",
            "description": "Jobs",
            "body": "Testing and bug tracking workflow",
            "tagList": []
          }
        }

    post_response=requests.post(article_url,json=article_data,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    post_response_data=post_response.json()
    assert post_response.status_code == 201, "Expected HTTP 201, got " + str(post_response.status_code)
    slug=post_response_data["article"]["slug"]

    update_data={
              "article": {
                "title": "ML role",
                "description": "workload",
                "body": "workflow",
                "tagList": []
              }
            }
    put_url=f"{BASE_URL}/api/articles/{slug}"
    put_response=requests.put(put_url,headers=auth_headers,json=update_data, timeout=REQUEST_TIMEOUT)
    assert put_response.status_code == 200, "Expected HTTP 200, got " + str(put_response.status_code)
    put_response_data=put_response.json()
    assert "article" in put_response_data
    assert update_data["article"]["title"] == put_response_data["article"]["title"]
    assert update_data["article"]["description"] == put_response_data["article"]["description"]
    assert isinstance(put_response_data["article"]["slug"],str) and put_response_data["article"]["slug"].strip() != ""

@pytest.mark.regression
def test_update_nonexistent_article(auth_headers):
    update_data={
              "article": {
                "title": "ML role",
                "description": "workload",
                "body": "workflow",
                "tagList": []
              }
            }
    put_url=f"{BASE_URL}/api/articles/article-12345"
    put_response=requests.put(put_url,headers=auth_headers,json=update_data, timeout=REQUEST_TIMEOUT)
    assert put_response.status_code == 404, "Expected HTTP 404, got " + str(put_response.status_code)

@pytest.mark.regression
def test_delete_article(auth_headers):
    article_url=f"{BASE_URL}/api/articles"

    article_data={
          "article": {
            "title": "hr",
            "description": "employees",
            "body": "hiring for workflow",
            "tagList": []
          }
        }

    post_response=requests.post(article_url,json=article_data,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    post_response_data=post_response.json()
    assert post_response.status_code == 201, "Expected HTTP 201, got " + str(post_response.status_code)
    assert isinstance(post_response_data["article"]["slug"],str) and post_response_data["article"]["slug"].strip() != ""
    slug=post_response_data["article"]["slug"]

    del_url=f"{BASE_URL}/api/articles/{slug}"
    del_response=requests.delete(del_url,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    assert del_response.status_code == 204, "Expected HTTP 204, got " + str(del_response.status_code)

    get_url=f"{BASE_URL}/api/articles/{slug}"
    get_response=requests.get(get_url, timeout=REQUEST_TIMEOUT)
    assert get_response.status_code == 404, "Expected HTTP 404, got " + str(get_response.status_code)

@pytest.mark.regression
def test_delete_nonexistent_article(auth_headers):
    del_url=f"{BASE_URL}/api/articles/article-12345"
    del_response=requests.delete(del_url,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    assert del_response.status_code == 404, "Expected HTTP 404, got " + str(del_response.status_code)


@pytest.mark.regression
def test_articles_pagination(auth_headers):
    url = f"{BASE_URL}/api/articles"

    # Create six articles so pagination has predictable test data
    for i in range(6):
        article_data = {
            "article": {
                "title": f"Pagination Test Article {i}",
                "description": "Article created for pagination testing",
                "body": "Testing pagination with predictable data",
                "tagList": []
            }
        }

        create_response = requests.post(
            url,
            json=article_data,
            headers=auth_headers,
            timeout=REQUEST_TIMEOUT
        )

        assert create_response.status_code == 201, (
            f"Expected HTTP 201, got {create_response.status_code}: "
            f"{create_response.text}"
        )

    # Fetch the first page
    first_response = requests.get(
        url,
        params={"limit": 3, "offset": 0},
        timeout=REQUEST_TIMEOUT
    )

    assert first_response.status_code == 200
    first_data = first_response.json()
    assert len(first_data["articles"]) == 3

    first_slugs = [article["slug"] for article in first_data["articles"]]

    # Fetch the second page
    second_response = requests.get(
        url,
        params={"limit": 3, "offset": 3},
        timeout=REQUEST_TIMEOUT
    )

    assert second_response.status_code == 200
    second_data = second_response.json()
    assert len(second_data["articles"]) == 3

    second_slugs = [article["slug"] for article in second_data["articles"]]

    # Confirm the two pages contain different articles
    assert set(first_slugs).isdisjoint(second_slugs)

@pytest.mark.regression
def test_filter_articles_by_tag(auth_headers):
    article_url=f"{BASE_URL}/api/articles"
    article_data={
          "article": {
            "title": "python",
            "description": "Jobs",
            "body": "Testing and bug tracking workflow",
            "tagList": ["automation"]
          }
        }

    post_response=requests.post(article_url,json=article_data,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    assert post_response.status_code == 201, "Expected HTTP 201, got " + str(post_response.status_code)
    post_response_data=post_response.json()
    slug=post_response_data["article"]["slug"]

    get_url=f"{BASE_URL}/api/articles"
    parameters={"tag": "automation"}
    get_response=requests.get(get_url,params=parameters, timeout=REQUEST_TIMEOUT)
    assert get_response.status_code == 200, "Expected HTTP 200, got " + str(get_response.status_code)
    get_response_data=get_response.json()
    first_slugs=[article["slug"] for article in get_response_data["articles"]]
    assert slug in first_slugs

@pytest.mark.regression
def test_filter_articles_by_fav_user(auth_headers):
    article_url=f"{BASE_URL}/api/articles"
    article_data={
          "article": {
            "title": "Ml",
            "description": "Jobs",
            "body": "Testing and bug tracking workflow",
            "tagList": ["python"]
          }
        }

    post_response=requests.post(article_url,json=article_data,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    assert post_response.status_code == 201, "Expected HTTP 201, got " + str(post_response.status_code)
    post_response_data=post_response.json()
    slug=post_response_data["article"]["slug"]

    fav_url=f"{BASE_URL}/api/articles/{slug}/favorite"
    fav_response=requests.post(fav_url,headers=auth_headers, timeout=REQUEST_TIMEOUT)
    assert fav_response.status_code == 200, "Expected HTTP 200, got " + str(fav_response.status_code)
    fav_response_data=fav_response.json()
    assert fav_response_data["article"]["favorited"] is True

    get_url=f"{BASE_URL}/api/articles"
    parameters={"favorited": "qa_user_3"}
    get_response=requests.get(get_url,params=parameters, timeout=REQUEST_TIMEOUT)
    assert get_response.status_code == 200, "Expected HTTP 200, got " + str(get_response.status_code)
    get_response_data=get_response.json()
    first_slugs=[article["slug"] for article in get_response_data["articles"]]
    assert slug in first_slugs

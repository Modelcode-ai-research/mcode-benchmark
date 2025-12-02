"""
RealWorld API Integration Tests

These tests are sequential and must run in order.
State is shared via class attributes.
"""

import pytest
import requests


class TestRealWorldAPI:
    """
    Sequential tests for RealWorld API.
    Tests must run in order as they depend on state from previous tests.
    """

    # Shared state across tests
    auth_token = None
    username = None
    article_slug = None
    comment_id = None

    def test_01_get_tags(self, api_base_url):
        """Test 1: Get Tags"""
        response = requests.get(f"{api_base_url}/tags")
        assert response.status_code == 200
        assert "application/json" in response.headers.get("Content-Type", "")
        data = response.json()
        assert "tags" in data
        assert isinstance(data["tags"], list)

    def test_02_user_registration(self, api_base_url):
        """Test 2: User Registration"""
        response = requests.post(
            f"{api_base_url}/users",
            json={
                "user": {
                    "username": "testuser123",
                    "email": "testuser123@example.com",
                    "password": "password123"
                }
            }
        )
        assert response.status_code == 201
        assert "application/json" in response.headers.get("Content-Type", "")
        data = response.json()
        assert data["user"]["username"] == "testuser123"
        assert data["user"]["email"] == "testuser123@example.com"
        assert "token" in data["user"]

        # Capture for later tests
        TestRealWorldAPI.auth_token = data["user"]["token"]
        TestRealWorldAPI.username = data["user"]["username"]

    def test_03_user_login(self, api_base_url):
        """Test 3: User Login"""
        response = requests.post(
            f"{api_base_url}/users/login",
            json={
                "user": {
                    "email": "testuser123@example.com",
                    "password": "password123"
                }
            }
        )
        assert response.status_code == 200
        assert "application/json" in response.headers.get("Content-Type", "")
        data = response.json()
        assert data["user"]["username"] == "testuser123"
        assert data["user"]["email"] == "testuser123@example.com"
        assert "token" in data["user"]

    def test_04_get_current_user(self, api_base_url):
        """Test 4: Get Current User (authenticated)"""
        response = requests.get(
            f"{api_base_url}/user",
            headers={"Authorization": f"Token {TestRealWorldAPI.auth_token}"}
        )
        assert response.status_code == 200
        assert "application/json" in response.headers.get("Content-Type", "")
        data = response.json()
        assert data["user"]["username"] == "testuser123"
        assert data["user"]["email"] == "testuser123@example.com"

    def test_05_update_current_user(self, api_base_url):
        """Test 5: Update Current User"""
        response = requests.put(
            f"{api_base_url}/user",
            headers={"Authorization": f"Token {TestRealWorldAPI.auth_token}"},
            json={
                "user": {
                    "bio": "I am a test user",
                    "image": "https://example.com/avatar.jpg"
                }
            }
        )
        assert response.status_code == 200
        assert "application/json" in response.headers.get("Content-Type", "")
        data = response.json()
        assert data["user"]["bio"] == "I am a test user"
        assert data["user"]["image"] == "https://example.com/avatar.jpg"

    def test_06_create_article(self, api_base_url):
        """Test 6: Create Article"""
        response = requests.post(
            f"{api_base_url}/articles",
            headers={"Authorization": f"Token {TestRealWorldAPI.auth_token}"},
            json={
                "article": {
                    "title": "Test Article",
                    "description": "This is a test article",
                    "body": "This is the body of the test article with some content.",
                    "tagList": ["test", "demo"]
                }
            }
        )
        assert response.status_code == 200
        assert "application/json" in response.headers.get("Content-Type", "")
        data = response.json()
        assert data["article"]["title"] == "Test Article"
        assert data["article"]["description"] == "This is a test article"
        assert "slug" in data["article"]
        assert "test" in data["article"]["tagList"]
        assert data["article"]["author"]["username"] == "testuser123"

        # Capture for later tests
        TestRealWorldAPI.article_slug = data["article"]["slug"]

    def test_07_get_single_article(self, api_base_url):
        """Test 7: Get Single Article"""
        response = requests.get(f"{api_base_url}/articles/{TestRealWorldAPI.article_slug}")
        assert response.status_code == 200
        assert "application/json" in response.headers.get("Content-Type", "")
        data = response.json()
        assert data["article"]["title"] == "Test Article"
        assert data["article"]["slug"] == TestRealWorldAPI.article_slug

    def test_08_list_articles(self, api_base_url):
        """Test 8: List Articles"""
        response = requests.get(f"{api_base_url}/articles")
        assert response.status_code == 200
        assert "application/json" in response.headers.get("Content-Type", "")
        data = response.json()
        assert "articles" in data
        assert isinstance(data["articles"], list)
        assert "articlesCount" in data

    def test_09_list_articles_with_tag_filter(self, api_base_url):
        """Test 9: List Articles with Tag Filter"""
        response = requests.get(f"{api_base_url}/articles?tag=test")
        assert response.status_code == 200
        assert "application/json" in response.headers.get("Content-Type", "")
        data = response.json()
        assert "articles" in data
        assert isinstance(data["articles"], list)

    def test_10_favorite_article(self, api_base_url):
        """Test 10: Favorite Article"""
        response = requests.post(
            f"{api_base_url}/articles/{TestRealWorldAPI.article_slug}/favorite",
            headers={"Authorization": f"Token {TestRealWorldAPI.auth_token}"}
        )
        assert response.status_code == 200
        assert "application/json" in response.headers.get("Content-Type", "")
        data = response.json()
        assert data["article"]["favorited"] == True
        assert data["article"]["favoritesCount"] == 1

    def test_11_unfavorite_article(self, api_base_url):
        """Test 11: Unfavorite Article"""
        response = requests.delete(
            f"{api_base_url}/articles/{TestRealWorldAPI.article_slug}/favorite",
            headers={"Authorization": f"Token {TestRealWorldAPI.auth_token}"}
        )
        assert response.status_code == 200
        assert "application/json" in response.headers.get("Content-Type", "")
        data = response.json()
        assert data["article"]["favorited"] == False
        assert data["article"]["favoritesCount"] == 0

    def test_12_add_comment(self, api_base_url):
        """Test 12: Add Comment to Article"""
        response = requests.post(
            f"{api_base_url}/articles/{TestRealWorldAPI.article_slug}/comments",
            headers={"Authorization": f"Token {TestRealWorldAPI.auth_token}"},
            json={
                "comment": {
                    "body": "This is a test comment"
                }
            }
        )
        assert response.status_code == 201
        assert "application/json" in response.headers.get("Content-Type", "")
        data = response.json()
        assert data["comment"]["body"] == "This is a test comment"
        assert data["comment"]["author"]["username"] == "testuser123"
        assert "id" in data["comment"]

        # Capture for later tests
        TestRealWorldAPI.comment_id = data["comment"]["id"]

    def test_13_get_article_comments(self, api_base_url):
        """Test 13: Get Article Comments"""
        response = requests.get(f"{api_base_url}/articles/{TestRealWorldAPI.article_slug}/comments")
        assert response.status_code == 200
        assert "application/json" in response.headers.get("Content-Type", "")
        data = response.json()
        assert "comments" in data
        assert isinstance(data["comments"], list)
        assert len(data["comments"]) > 0
        assert "body" in data["comments"][0]

    def test_14_delete_comment(self, api_base_url):
        """Test 14: Delete Comment"""
        response = requests.delete(
            f"{api_base_url}/articles/{TestRealWorldAPI.article_slug}/comments/{TestRealWorldAPI.comment_id}",
            headers={"Authorization": f"Token {TestRealWorldAPI.auth_token}"}
        )
        assert response.status_code == 204

    def test_15_get_user_profile(self, api_base_url):
        """Test 15: Get User Profile"""
        response = requests.get(f"{api_base_url}/profiles/{TestRealWorldAPI.username}")
        assert response.status_code == 200
        assert "application/json" in response.headers.get("Content-Type", "")
        data = response.json()
        assert data["profile"]["username"] == "testuser123"
        assert "bio" in data["profile"]

    def test_16_update_article(self, api_base_url):
        """Test 16: Update Article"""
        response = requests.put(
            f"{api_base_url}/articles/{TestRealWorldAPI.article_slug}",
            headers={"Authorization": f"Token {TestRealWorldAPI.auth_token}"},
            json={
                "article": {
                    "title": "Updated Test Article"
                }
            }
        )
        assert response.status_code == 200
        assert "application/json" in response.headers.get("Content-Type", "")
        data = response.json()
        assert data["article"]["title"] == "Updated Test Article"

        # Update slug in case it changed
        TestRealWorldAPI.article_slug = data["article"]["slug"]

    def test_17_delete_article(self, api_base_url):
        """Test 17: Delete Article"""
        response = requests.delete(
            f"{api_base_url}/articles/{TestRealWorldAPI.article_slug}",
            headers={"Authorization": f"Token {TestRealWorldAPI.auth_token}"}
        )
        assert response.status_code == 204

    def test_18_verify_article_deleted(self, api_base_url):
        """Test 18: Verify Article Deleted"""
        response = requests.get(f"{api_base_url}/articles/{TestRealWorldAPI.article_slug}")
        assert response.status_code == 404

    def test_19_invalid_login_wrong_password(self, api_base_url):
        """Test 19: Invalid Login - Wrong Password"""
        response = requests.post(
            f"{api_base_url}/users/login",
            json={
                "user": {
                    "email": "testuser123@example.com",
                    "password": "wrongpassword"
                }
            }
        )
        assert response.status_code == 422

    def test_20_create_article_without_auth(self, api_base_url):
        """Test 20: Create Article Without Auth"""
        response = requests.post(
            f"{api_base_url}/articles",
            json={
                "article": {
                    "title": "Should Fail",
                    "description": "This should fail",
                    "body": "No auth token"
                }
            }
        )
        assert response.status_code == 401

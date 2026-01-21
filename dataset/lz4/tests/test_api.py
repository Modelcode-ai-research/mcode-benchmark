"""
Integration tests for the API.

Replace these example tests with your actual test scenarios.
Each test should be independent and can run in isolation.
"""

import requests
import pytest


class TestAPI:
    """Test suite for the API.

    Add comprehensive tests covering:
    - Happy path scenarios
    - Edge cases (empty inputs, special characters)
    - Error cases (404, validation errors)
    - All major endpoints
    """

    def test_01_basic_endpoint(self, api_base_url):
        """Test 1: Basic endpoint"""
        response = requests.get(f"{api_base_url}/")

        assert response.status_code == 200
        assert "application/json" in response.headers["Content-Type"]

    def test_02_example_with_parameter(self, api_base_url):
        """Test 2: Example with query parameter"""
        response = requests.get(
            f"{api_base_url}/",
            params={"param": "value"}
        )

        assert response.status_code == 200

        data = response.json()
        assert "result" in data

    # Add more tests here following the pattern:
    #
    # def test_03_your_test_name(self, api_base_url):
    #     """Test 3: Description"""
    #     response = requests.get(f"{api_base_url}/endpoint")
    #     assert response.status_code == 200
    #
    # For tests that need to create resources, use a fixture:
    #
    # @pytest.fixture
    # def create_resource(self, api_base_url):
    #     """Fixture to create a resource and clean it up."""
    #     resource_ids = []
    #
    #     def _create(**kwargs):
    #         response = requests.post(f"{api_base_url}/resources", json=kwargs)
    #         if response.status_code == 201:
    #             resource_id = response.json()["id"]
    #             resource_ids.append(resource_id)
    #             return resource_id
    #         return None
    #
    #     yield _create
    #
    #     # Cleanup
    #     for resource_id in resource_ids:
    #         try:
    #             requests.delete(f"{api_base_url}/resources/{resource_id}")
    #         except:
    #             pass

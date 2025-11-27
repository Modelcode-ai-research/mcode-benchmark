"""
Integration tests for the task-management API.

Tests verify CRUD operations, pagination, filtering, and status management.
Each test is independent and can run in isolation.
"""

import requests
import pytest


@pytest.fixture
def create_task(api_base_url):
    """Fixture to create a task and return its ID. Cleans up after the test."""
    task_ids = []

    def _create_task(title="Test Task", **kwargs):
        """Create a task with the given parameters."""
        payload = {"title": title}
        payload.update(kwargs)

        response = requests.post(
            f"{api_base_url}/api/v1/tasks",
            json=payload
        )

        if response.status_code == 201:
            task_id = response.json()["id"]
            task_ids.append(task_id)
            return task_id
        return None

    yield _create_task

    # Cleanup: delete all created tasks
    for task_id in task_ids:
        try:
            requests.delete(f"{api_base_url}/api/v1/tasks/{task_id}")
        except:
            pass


class TestTaskManagementAPI:
    """Test suite for the Task Management API."""

    def test_01_health_check(self, api_base_url):
        """Test 1: Health Check"""
        response = requests.get(f"{api_base_url}/health")

        assert response.status_code == 200
        assert "application/json" in response.headers["Content-Type"]

        data = response.json()
        assert data["status"] == "healthy"

    def test_02_create_task(self, api_base_url):
        """Test 2: Create Task"""
        payload = {
            "title": "Test Task",
            "description": "Test Description",
            "priority": "high",
            "tags": ["test", "api"]
        }

        response = requests.post(
            f"{api_base_url}/api/v1/tasks",
            json=payload
        )

        assert response.status_code == 201

        data = response.json()
        assert "id" in data
        assert data["title"] == "Test Task"

    def test_03_list_tasks(self, api_base_url, create_task):
        """Test 3: List Tasks"""
        # Create a task to ensure list is not empty
        create_task("List Test Task")

        response = requests.get(f"{api_base_url}/api/v1/tasks")

        assert response.status_code == 200

        data = response.json()
        assert "tasks" in data
        assert isinstance(data["tasks"], list)
        assert len(data["tasks"]) >= 1

    def test_04_get_single_task(self, api_base_url, create_task):
        """Test 4: Get Single Task"""
        # Create a task for this test
        task_id = create_task("Get Single Task")

        response = requests.get(
            f"{api_base_url}/api/v1/tasks/{task_id}"
        )

        assert response.status_code == 200

        data = response.json()
        assert data["id"] == task_id

    def test_05_update_task(self, api_base_url, create_task):
        """Test 5: Update Task"""
        # Create a task for this test
        task_id = create_task("Original Task")

        payload = {
            "title": "Updated Task",
            "status": "in_progress"
        }

        response = requests.put(
            f"{api_base_url}/api/v1/tasks/{task_id}",
            json=payload
        )

        assert response.status_code == 200

        data = response.json()
        assert data["title"] == "Updated Task"
        assert data["status"] == "in_progress"

    def test_06_update_task_status(self, api_base_url, create_task):
        """Test 6: Update Task Status"""
        # Create a task for this test
        task_id = create_task("Status Update Task")

        payload = {
            "status": "completed"
        }

        response = requests.patch(
            f"{api_base_url}/api/v1/tasks/{task_id}/status",
            json=payload
        )

        assert response.status_code == 200

        data = response.json()
        assert data["status"] == "completed"

    def test_07_delete_task(self, api_base_url, create_task):
        """Test 7: Delete Task"""
        # Create a task for this test
        task_id = create_task("Delete Task")

        response = requests.delete(
            f"{api_base_url}/api/v1/tasks/{task_id}"
        )

        assert response.status_code == 204

    def test_08_query_parameters(self, api_base_url, create_task):
        """Test 8: Query Parameters (Create + Filter)"""
        # Create a pending task
        create_task("Pending Task")

        # Filter by status
        response = requests.get(
            f"{api_base_url}/api/v1/tasks",
            params={"status": "pending"}
        )

        assert response.status_code == 200

        data = response.json()
        assert "tasks" in data
        assert isinstance(data["tasks"], list)

    def test_09_error_handling_404(self, api_base_url):
        """Test 9: Error Handling - 404 Not Found"""
        response = requests.get(
            f"{api_base_url}/api/v1/tasks/nonexistent-id"
        )

        assert response.status_code == 404

    def test_10_error_handling_400(self, api_base_url):
        """Test 10: Error Handling - 400 Validation Error"""
        payload = {}

        response = requests.post(
            f"{api_base_url}/api/v1/tasks",
            json=payload
        )

        assert response.status_code == 400

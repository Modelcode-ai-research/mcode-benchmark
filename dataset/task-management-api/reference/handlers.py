"""
HTTP handlers for the Task Management API
"""
from datetime import datetime
from flask import jsonify, request, Response

from models import (
    CreateTaskRequest, UpdateTaskRequest, UpdateTaskStatusRequest,
    ListTasksQuery, ErrorResponse, ErrorDetail
)
from task_service import TaskService


class Handler:
    """HTTP handler for task operations"""

    def __init__(self, task_service: TaskService):
        self.task_service = task_service

    def health_check(self):
        """Health check endpoint"""
        return jsonify({
            "status": "healthy",
            "timestamp": datetime.now().isoformat(),
            "service": "task-api-go",
            "version": "1.0.0"
        }), 200

    def list_tasks(self):
        """List tasks with filtering and pagination"""
        try:
            query = ListTasksQuery.from_request(request.args)
            response = self.task_service.list_tasks(query)
            return jsonify(response.to_dict()), 200
        except Exception as e:
            error = ErrorResponse(ErrorDetail(
                code="INTERNAL_ERROR",
                message=str(e)
            ))
            return jsonify(error.to_dict()), 500

    def get_task(self, task_id: str):
        """Get a specific task by ID"""
        task = self.task_service.get_task(task_id)
        if task is None:
            error = ErrorResponse(ErrorDetail(
                code="NOT_FOUND",
                message=f"task with ID {task_id} not found"
            ))
            return jsonify(error.to_dict()), 404

        return jsonify(task.to_dict()), 200

    def create_task(self):
        """Create a new task"""
        try:
            data = request.get_json()
            if not data:
                raise ValueError("Request body is required")

            # Validate title
            title = data.get("title", "")
            if not title or len(title) < 1 or len(title) > 200:
                raise ValueError("title is required and must be between 1 and 200 characters")

            req = CreateTaskRequest.from_dict(data)
            task = self.task_service.create_task(req)

            response = jsonify(task.to_dict())
            response.headers["Location"] = f"/api/v1/tasks/{task.id}"
            return response, 201

        except ValueError as e:
            error = ErrorResponse(ErrorDetail(
                code="VALIDATION_ERROR",
                message=str(e)
            ))
            return jsonify(error.to_dict()), 400
        except Exception as e:
            error = ErrorResponse(ErrorDetail(
                code="VALIDATION_ERROR",
                message=str(e)
            ))
            return jsonify(error.to_dict()), 400

    def update_task(self, task_id: str):
        """Update an existing task"""
        try:
            data = request.get_json()
            if not data:
                raise ValueError("Request body is required")

            # Validate title if provided
            if "title" in data:
                title = data["title"]
                if title is not None and (len(title) < 1 or len(title) > 200):
                    raise ValueError("title must be between 1 and 200 characters")

            req = UpdateTaskRequest.from_dict(data)
            task = self.task_service.update_task(task_id, req)

            return jsonify(task.to_dict()), 200

        except ValueError as e:
            error_msg = str(e)
            status = 500
            code = "INTERNAL_ERROR"

            # Check if it's a not found error
            if "not found" in error_msg:
                status = 404
                code = "NOT_FOUND"
            elif "invalid" in error_msg.lower():
                status = 400
                code = "VALIDATION_ERROR"

            error = ErrorResponse(ErrorDetail(code=code, message=error_msg))
            return jsonify(error.to_dict()), status

        except Exception as e:
            error = ErrorResponse(ErrorDetail(
                code="INTERNAL_ERROR",
                message=str(e)
            ))
            return jsonify(error.to_dict()), 500

    def update_task_status(self, task_id: str):
        """Update task status only"""
        try:
            data = request.get_json()
            if not data:
                raise ValueError("Request body is required")

            req = UpdateTaskStatusRequest.from_dict(data)

            if not req.status.is_valid():
                raise ValueError(f"invalid status: {req.status}")

            task = self.task_service.update_task_status(task_id, req.status)

            return jsonify(task.to_dict()), 200

        except ValueError as e:
            error_msg = str(e)
            status = 500
            code = "INTERNAL_ERROR"

            if "not found" in error_msg:
                status = 404
                code = "NOT_FOUND"
            else:
                status = 400
                code = "VALIDATION_ERROR"

            error = ErrorResponse(ErrorDetail(code=code, message=error_msg))
            return jsonify(error.to_dict()), status

        except Exception as e:
            error = ErrorResponse(ErrorDetail(
                code="INTERNAL_ERROR",
                message=str(e)
            ))
            return jsonify(error.to_dict()), 500

    def delete_task(self, task_id: str):
        """Delete a task"""
        try:
            self.task_service.delete_task(task_id)
            return Response(status=204)

        except ValueError as e:
            error = ErrorResponse(ErrorDetail(
                code="NOT_FOUND",
                message=str(e)
            ))
            return jsonify(error.to_dict()), 404


def register_routes(app, handler: Handler):
    """Register all API routes"""

    # Health check
    @app.route("/health", methods=["GET"])
    def health():
        return handler.health_check()

    # Task routes
    @app.route("/api/v1/tasks", methods=["GET"])
    def list_tasks():
        return handler.list_tasks()

    @app.route("/api/v1/tasks/<task_id>", methods=["GET"])
    def get_task(task_id):
        return handler.get_task(task_id)

    @app.route("/api/v1/tasks", methods=["POST"])
    def create_task():
        return handler.create_task()

    @app.route("/api/v1/tasks/<task_id>", methods=["PUT"])
    def update_task(task_id):
        return handler.update_task(task_id)

    @app.route("/api/v1/tasks/<task_id>/status", methods=["PATCH"])
    def update_task_status(task_id):
        return handler.update_task_status(task_id)

    @app.route("/api/v1/tasks/<task_id>", methods=["DELETE"])
    def delete_task(task_id):
        return handler.delete_task(task_id)

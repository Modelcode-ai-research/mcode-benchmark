#!/usr/bin/env python3
import os
import signal
import sys
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.exceptions import BadRequest

from models import (
    TaskStatus, TaskPriority, SortOrder,
    CreateTaskRequest, UpdateTaskRequest, UpdateTaskStatusRequest,
    ListTasksQuery, ErrorResponse, ErrorDetail
)
from task_service import TaskService


app = Flask(__name__)
CORS(app)

# Initialize task service
task_service = TaskService()


def parse_datetime(value: str):
    """Parse ISO datetime string"""
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace('Z', '+00:00'))
    except:
        return None


def parse_enum(value: str, enum_class):
    """Parse enum value"""
    if not value:
        return None
    try:
        return enum_class(value)
    except ValueError:
        return None


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "service": "task-api-python",
        "version": "1.0.0"
    }), 200


@app.route('/api/v1/tasks', methods=['GET'])
def list_tasks():
    """List all tasks with optional filters"""
    try:
        # Parse query parameters
        page_size = request.args.get('page_size', 20, type=int)
        page_token = request.args.get('page_token', '')
        status = parse_enum(request.args.get('status', ''), TaskStatus)
        assigned_to = request.args.get('assigned_to', '')
        tags = request.args.get('tags', '')
        sort_order = parse_enum(request.args.get('sort_order', ''), SortOrder)

        # Set default page size if not provided
        if page_size == 0:
            page_size = 20

        query = ListTasksQuery(
            page_size=page_size,
            page_token=page_token,
            status=status,
            assigned_to=assigned_to,
            tags=tags,
            sort_order=sort_order
        )

        response = task_service.list_tasks(query)
        return jsonify(response.to_dict()), 200

    except Exception as e:
        error_response = ErrorResponse(
            error=ErrorDetail(code="INTERNAL_ERROR", message=str(e))
        )
        return jsonify(error_response.to_dict()), 500


@app.route('/api/v1/tasks/<task_id>', methods=['GET'])
def get_task(task_id):
    """Get a specific task by ID"""
    try:
        task = task_service.get_task(task_id)
        return jsonify(task.to_dict()), 200
    except ValueError as e:
        error_response = ErrorResponse(
            error=ErrorDetail(code="NOT_FOUND", message=str(e))
        )
        return jsonify(error_response.to_dict()), 404


@app.route('/api/v1/tasks', methods=['POST'])
def create_task():
    """Create a new task"""
    try:
        data = request.get_json()
        if not data:
            raise BadRequest("Request body is required")

        # Validate required fields
        if 'title' not in data or not data['title']:
            raise BadRequest("Field validation for 'Title' failed on the 'required' tag")

        if len(data['title']) < 1 or len(data['title']) > 200:
            raise BadRequest("Field validation for 'Title' failed on the 'min' tag")

        # Parse request
        priority = parse_enum(data.get('priority', ''), TaskPriority) or TaskPriority.MEDIUM
        due_date = parse_datetime(data.get('due_date'))

        req = CreateTaskRequest(
            title=data['title'],
            description=data.get('description', ''),
            priority=priority,
            tags=data.get('tags', []),
            assigned_to=data.get('assigned_to'),
            due_date=due_date
        )

        task = task_service.create_task(req)

        # Add Location header
        response = jsonify(task.to_dict())
        response.headers['Location'] = f'/api/v1/tasks/{task.id}'
        return response, 201

    except (BadRequest, ValueError) as e:
        error_response = ErrorResponse(
            error=ErrorDetail(code="VALIDATION_ERROR", message=str(e))
        )
        return jsonify(error_response.to_dict()), 400
    except Exception as e:
        error_response = ErrorResponse(
            error=ErrorDetail(code="INTERNAL_ERROR", message=str(e))
        )
        return jsonify(error_response.to_dict()), 500


@app.route('/api/v1/tasks/<task_id>', methods=['PUT'])
def update_task(task_id):
    """Update an existing task"""
    try:
        data = request.get_json()
        if not data:
            raise BadRequest("Request body is required")

        # Validate title if provided
        if 'title' in data and data['title'] is not None:
            if len(data['title']) < 1 or len(data['title']) > 200:
                raise BadRequest("Field validation for 'Title' failed on the 'min' tag")

        # Parse request
        title = data.get('title')
        description = data.get('description')
        status = parse_enum(data.get('status', ''), TaskStatus)
        priority = parse_enum(data.get('priority', ''), TaskPriority)
        tags = data.get('tags')
        assigned_to = data.get('assigned_to')
        due_date = parse_datetime(data.get('due_date')) if 'due_date' in data else None

        req = UpdateTaskRequest(
            title=title,
            description=description,
            status=status,
            priority=priority,
            tags=tags,
            assigned_to=assigned_to,
            due_date=due_date
        )

        task = task_service.update_task(task_id, req)
        return jsonify(task.to_dict()), 200

    except ValueError as e:
        error_msg = str(e)
        if "not found" in error_msg:
            error_response = ErrorResponse(
                error=ErrorDetail(code="NOT_FOUND", message=error_msg)
            )
            return jsonify(error_response.to_dict()), 404
        elif "invalid" in error_msg:
            error_response = ErrorResponse(
                error=ErrorDetail(code="VALIDATION_ERROR", message=error_msg)
            )
            return jsonify(error_response.to_dict()), 400
        else:
            error_response = ErrorResponse(
                error=ErrorDetail(code="INTERNAL_ERROR", message=error_msg)
            )
            return jsonify(error_response.to_dict()), 500
    except BadRequest as e:
        error_response = ErrorResponse(
            error=ErrorDetail(code="VALIDATION_ERROR", message=str(e))
        )
        return jsonify(error_response.to_dict()), 400


@app.route('/api/v1/tasks/<task_id>/status', methods=['PATCH'])
def update_task_status(task_id):
    """Update task status only"""
    try:
        data = request.get_json()
        if not data:
            raise BadRequest("Request body is required")

        if 'status' not in data:
            raise BadRequest("Field validation for 'Status' failed on the 'required' tag")

        status = parse_enum(data['status'], TaskStatus)
        if not status or not status.is_valid():
            raise ValueError(f"invalid status: {data['status']}")

        task = task_service.update_task_status(task_id, status)
        return jsonify(task.to_dict()), 200

    except ValueError as e:
        error_msg = str(e)
        if "not found" in error_msg:
            error_response = ErrorResponse(
                error=ErrorDetail(code="NOT_FOUND", message=error_msg)
            )
            return jsonify(error_response.to_dict()), 404
        else:
            error_response = ErrorResponse(
                error=ErrorDetail(code="VALIDATION_ERROR", message=error_msg)
            )
            return jsonify(error_response.to_dict()), 400
    except BadRequest as e:
        error_response = ErrorResponse(
            error=ErrorDetail(code="VALIDATION_ERROR", message=str(e))
        )
        return jsonify(error_response.to_dict()), 400


@app.route('/api/v1/tasks/<task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task by ID"""
    try:
        task_service.delete_task(task_id)
        return '', 204
    except ValueError as e:
        error_response = ErrorResponse(
            error=ErrorDetail(code="NOT_FOUND", message=str(e))
        )
        return jsonify(error_response.to_dict()), 404


def signal_handler(sig, frame):
    """Handle shutdown signals"""
    print('\nShutting down server...')
    print('Server shutdown complete')
    sys.exit(0)


if __name__ == '__main__':
    # Register signal handlers
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    # Get port from environment or use default
    port = int(os.getenv('PORT', '8080'))

    print(f"REST API server starting on http://localhost:{port}")
    print(f"Health check: http://localhost:{port}/health")
    print(f"API endpoint: http://localhost:{port}/api/v1/tasks")

    # Run the Flask app
    app.run(host='0.0.0.0', port=port, debug=False)

"""
Task Management REST API - Flask Implementation
"""
import os
from flask import Flask
from flask_cors import CORS

from task_service import TaskService
from handlers import Handler, register_routes


def create_app():
    """Create and configure the Flask application"""
    app = Flask(__name__)

    # Enable CORS with the same settings as the Go version
    CORS(app, resources={
        r"/*": {
            "origins": "*",
            "methods": ["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
            "allow_headers": ["Origin", "Content-Type", "Accept", "Authorization"]
        }
    })

    # Initialize services
    task_service = TaskService()

    # Initialize handlers
    handler = Handler(task_service)

    # Register routes
    register_routes(app, handler)

    return app


def main():
    """Main entry point"""
    # Get port from environment or use default
    port = int(os.getenv("PORT", "8080"))

    # Create application
    app = create_app()

    # Print startup information
    print(f"REST API server starting on http://localhost:{port}")
    print(f"Health check: http://localhost:{port}/health")
    print(f"API endpoint: http://localhost:{port}/api/v1/tasks")

    # Run the server
    app.run(host="0.0.0.0", port=port, debug=True)


if __name__ == "__main__":
    main()

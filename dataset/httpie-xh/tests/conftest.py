"""
Pytest configuration and fixtures for HTTPie CLI testing.
"""

import shlex
import subprocess
import pytest
import time
import socket
import threading
import os
from pathlib import Path
from typing import List
from http.server import HTTPServer, BaseHTTPRequestHandler
import json


def pytest_addoption(parser):
    """Add custom command line options."""
    parser.addoption(
        "--work-dir",
        action="store",
        required=True,
        help="Working directory for the CLI (e.g., /workspace/src or /workspace/dst)",
    )
    parser.addoption(
        "--run-cmd",
        action="store",
        required=True,
        help="Command to run the CLI (e.g., http or ./target/release/xh)",
    )


@pytest.fixture
def work_dir(request) -> Path:
    """Get the working directory."""
    return Path(request.config.getoption("--work-dir"))


@pytest.fixture
def run_cmd(request) -> List[str]:
    """Get the run command as a list."""
    cmd_str = request.config.getoption("--run-cmd")
    return shlex.split(cmd_str)


@pytest.fixture
def http_binary(work_dir, run_cmd) -> "HttpRunner":
    """
    Get a runner for the http CLI (httpie or xh).
    """
    return HttpRunner(work_dir, run_cmd)


class HttpRunner:
    """
    A runner for HTTPie/xh that handles work_dir and run_cmd.
    """

    def __init__(self, work_dir: Path, run_cmd: List[str]):
        self.work_dir = work_dir
        self.run_cmd = run_cmd

    def __str__(self) -> str:
        """Return the command string."""
        return " ".join(self.run_cmd)

    def get_command(self, *args) -> List[str]:
        """Get the full command with arguments."""
        return self.run_cmd + list(args)

    def run(self, *args, input_data=None, timeout: int = 300, **kwargs) -> subprocess.CompletedProcess:
        """Run the CLI with the given arguments."""
        cmd = self.get_command(*args)
        kwargs.setdefault("cwd", self.work_dir)
        kwargs.setdefault("capture_output", True)
        kwargs.setdefault("text", True)
        # Close stdin to prevent httpie from detecting piped input
        # This avoids needing --ignore-stdin flag
        if input_data:
            kwargs["input"] = input_data
        else:
            kwargs.setdefault("stdin", subprocess.DEVNULL)
        try:
            return subprocess.run(cmd, timeout=timeout, **kwargs)
        except subprocess.TimeoutExpired:
            return subprocess.CompletedProcess(cmd, returncode=-1, stdout="", stderr="TIMEOUT")


class MockHTTPRequestHandler(BaseHTTPRequestHandler):
    """Simple HTTP request handler for testing."""

    def log_message(self, format, *args):
        """Suppress logging."""
        pass

    def _send_json_response(self, data, status=200):
        """Send a JSON response."""
        body = json.dumps(data).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', len(body))
        self.end_headers()
        self.wfile.write(body)

    def _get_request_data(self):
        """Get common request data for response."""
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length).decode('utf-8') if content_length else ''

        # Parse JSON body if present
        json_body = None
        if body and 'application/json' in self.headers.get('Content-Type', ''):
            try:
                json_body = json.loads(body)
            except:
                pass

        # Parse form data if present
        form_data = {}
        if body and 'application/x-www-form-urlencoded' in self.headers.get('Content-Type', ''):
            for pair in body.split('&'):
                if '=' in pair:
                    key, value = pair.split('=', 1)
                    if key in form_data:
                        if isinstance(form_data[key], list):
                            form_data[key].append(value)
                        else:
                            form_data[key] = [form_data[key], value]
                    else:
                        form_data[key] = value

        return {
            'args': {},
            'headers': dict(self.headers),
            'origin': '127.0.0.1',
            'url': f'http://localhost{self.path}',
            'data': body,
            'json': json_body,
            'form': form_data,
        }

    def do_GET(self):
        """Handle GET requests."""
        if self.path == '/get':
            self._send_json_response(self._get_request_data())
        elif self.path == '/headers':
            self._send_json_response({'headers': dict(self.headers)})
        elif self.path.startswith('/status/'):
            status = int(self.path.split('/')[-1])
            self.send_response(status)
            self.send_header('Content-Type', 'text/plain')
            self.end_headers()
            self.wfile.write(f'Status {status}'.encode())
        elif self.path.startswith('/redirect/'):
            count = int(self.path.split('/')[-1])
            if count > 1:
                self.send_response(302)
                self.send_header('Location', f'/redirect/{count-1}')
                self.end_headers()
            else:
                self._send_json_response({'redirected': True})
        elif self.path == '/bytes/100':
            self.send_response(200)
            self.send_header('Content-Type', 'application/octet-stream')
            self.end_headers()
            self.wfile.write(os.urandom(100))
        elif self.path.startswith('/basic-auth/'):
            parts = self.path.split('/')
            if len(parts) >= 4:
                expected_user = parts[2]
                expected_pass = parts[3]
                auth = self.headers.get('Authorization', '')
                if auth.startswith('Basic '):
                    import base64
                    decoded = base64.b64decode(auth[6:]).decode('utf-8')
                    user, passwd = decoded.split(':', 1)
                    if user == expected_user and passwd == expected_pass:
                        self._send_json_response({'authenticated': True, 'user': user})
                        return
                self.send_response(401)
                self.send_header('WWW-Authenticate', 'Basic realm="Test"')
                self.end_headers()
        elif self.path == '/bearer':
            auth = self.headers.get('Authorization', '')
            if auth.startswith('Bearer '):
                token = auth[7:]
                self._send_json_response({'authenticated': True, 'token': token})
            else:
                self.send_response(401)
                self.end_headers()
        elif self.path == '/gzip':
            import gzip
            data = json.dumps({'gzipped': True}).encode('utf-8')
            compressed = gzip.compress(data)
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Encoding', 'gzip')
            self.end_headers()
            self.wfile.write(compressed)
        elif self.path == '/deflate':
            import zlib
            data = json.dumps({'deflated': True}).encode('utf-8')
            compressed = zlib.compress(data)
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Encoding', 'deflate')
            self.end_headers()
            self.wfile.write(compressed)
        else:
            self._send_json_response(self._get_request_data())

    def do_POST(self):
        """Handle POST requests."""
        if self.path == '/post':
            self._send_json_response(self._get_request_data())
        else:
            self._send_json_response(self._get_request_data())

    def do_PUT(self):
        """Handle PUT requests."""
        self._send_json_response(self._get_request_data())

    def do_PATCH(self):
        """Handle PATCH requests."""
        self._send_json_response(self._get_request_data())

    def do_DELETE(self):
        """Handle DELETE requests."""
        self._send_json_response(self._get_request_data())

    def do_HEAD(self):
        """Handle HEAD requests."""
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()

    def do_OPTIONS(self):
        """Handle OPTIONS requests."""
        self.send_response(200)
        self.send_header('Allow', 'GET, POST, PUT, DELETE, PATCH, HEAD, OPTIONS')
        self.end_headers()


def find_free_port():
    """Find a free port on localhost."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('', 0))
        return s.getsockname()[1]


@pytest.fixture(scope="session")
def httpbin_url():
    """
    Start a local mock HTTP server and return its URL.
    """
    port = find_free_port()
    server = HTTPServer(('127.0.0.1', port), MockHTTPRequestHandler)
    thread = threading.Thread(target=server.serve_forever)
    thread.daemon = True
    thread.start()
    time.sleep(0.1)  # Give server time to start
    yield f'http://127.0.0.1:{port}'
    server.shutdown()


@pytest.fixture
def httpbin(httpbin_url):
    """Alias for httpbin_url for compatibility."""
    return httpbin_url

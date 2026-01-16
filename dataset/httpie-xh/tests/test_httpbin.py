"""
HTTP server integration tests for HTTPie/xh CLI.

These tests use a mock HTTP server (httpbin-like) to verify actual HTTP communication.
All tests use --ignore-stdin to prevent stdin conflicts in subprocess mode.
"""

import subprocess
import pytest
import json


class TestBasicRequests:
    """Basic HTTP request tests with real server."""

    def test_get_request(self, http_binary, httpbin):
        """Test GET request to server."""
        result = http_binary.run(
            "--ignore-stdin", "-p", "hb",
            "GET", f"{httpbin}/get"
        )
        assert result.returncode == 0
        assert "200" in result.stdout or "OK" in result.stdout

    def test_post_json_data(self, http_binary, httpbin):
        """Test POST request with JSON data."""
        result = http_binary.run(
            "--ignore-stdin", "-p", "hb",
            "POST", f"{httpbin}/post",
            "foo=bar"
        )
        assert result.returncode == 0
        assert "200" in result.stdout or "OK" in result.stdout
        assert "foo" in result.stdout

    def test_post_form_data(self, http_binary, httpbin):
        """Test POST request with form data."""
        result = http_binary.run(
            "--ignore-stdin", "--form", "-p", "hb",
            "POST", f"{httpbin}/post",
            "foo=bar"
        )
        assert result.returncode == 0
        assert "200" in result.stdout or "OK" in result.stdout

    def test_post_form_multiple_values(self, http_binary, httpbin):
        """Test POST request with multiple form values for same key."""
        result = http_binary.run(
            "--ignore-stdin", "--form",
            "POST", f"{httpbin}/post",
            "foo=bar", "foo=baz"
        )
        assert result.returncode == 0

    def test_put_request(self, http_binary, httpbin):
        """Test PUT request."""
        result = http_binary.run(
            "--ignore-stdin",
            "PUT", f"{httpbin}/put",
            "foo=bar"
        )
        assert result.returncode == 0

    def test_patch_request(self, http_binary, httpbin):
        """Test PATCH request."""
        result = http_binary.run(
            "--ignore-stdin",
            "PATCH", f"{httpbin}/patch",
            "foo=bar"
        )
        assert result.returncode == 0

    def test_delete_request(self, http_binary, httpbin):
        """Test DELETE request."""
        result = http_binary.run(
            "--ignore-stdin",
            "DELETE", f"{httpbin}/delete"
        )
        assert result.returncode == 0

    def test_post_raw_body(self, http_binary, httpbin):
        """Test POST request with raw body."""
        result = http_binary.run(
            "--ignore-stdin",
            "--raw", "foo bar",
            "POST", f"{httpbin}/post"
        )
        assert result.returncode == 0
        assert "foo bar" in result.stdout


class TestHeaders:
    """Header tests with real server."""

    def test_custom_header(self, http_binary, httpbin):
        """Test custom header is sent."""
        result = http_binary.run(
            "--ignore-stdin",
            "GET", f"{httpbin}/headers",
            "X-Custom-Header:custom-value"
        )
        assert result.returncode == 0
        assert "custom-value" in result.stdout.lower() or "Custom-Value" in result.stdout

    def test_user_agent_header(self, http_binary, httpbin):
        """Test User-Agent header is sent."""
        result = http_binary.run(
            "--ignore-stdin",
            "GET", f"{httpbin}/headers"
        )
        assert result.returncode == 0
        assert "User-Agent" in result.stdout

    def test_multiple_headers(self, http_binary, httpbin):
        """Test multiple custom headers."""
        result = http_binary.run(
            "--ignore-stdin",
            "GET", f"{httpbin}/headers",
            "X-First:one", "X-Second:two"
        )
        assert result.returncode == 0

    def test_unset_accept_header(self, http_binary, httpbin):
        """Test unsetting Accept header."""
        result = http_binary.run(
            "--ignore-stdin",
            "GET", f"{httpbin}/headers",
            "Accept:"
        )
        assert result.returncode == 0

    def test_empty_header_value(self, http_binary, httpbin):
        """Test header with empty value."""
        result = http_binary.run(
            "--ignore-stdin",
            "GET", f"{httpbin}/headers",
            "X-Empty;"
        )
        assert result.returncode == 0


class TestAuthentication:
    """Authentication tests with real server."""

    def test_basic_auth_success(self, http_binary, httpbin):
        """Test successful basic authentication."""
        result = http_binary.run(
            "--ignore-stdin",
            "--auth", "user:password",
            "GET", f"{httpbin}/basic-auth/user/password"
        )
        assert result.returncode == 0
        assert "authenticated" in result.stdout.lower()

    def test_basic_auth_failure(self, http_binary, httpbin):
        """Test failed basic authentication."""
        result = http_binary.run(
            "--ignore-stdin", "-h",
            "--auth", "user:wrongpassword",
            "GET", f"{httpbin}/basic-auth/user/password"
        )
        assert "401" in result.stdout or "Unauthorized" in result.stdout

    def test_bearer_auth(self, http_binary, httpbin):
        """Test bearer token authentication."""
        result = http_binary.run(
            "--ignore-stdin",
            "--auth-type", "bearer",
            "--auth", "mytoken",
            "GET", f"{httpbin}/bearer"
        )
        assert result.returncode == 0
        assert "mytoken" in result.stdout


class TestStatusCodes:
    """HTTP status code tests."""

    def test_status_200(self, http_binary, httpbin):
        """Test 200 OK response."""
        result = http_binary.run(
            "--ignore-stdin",
            "GET", f"{httpbin}/status/200"
        )
        assert result.returncode == 0
        assert "200" in result.stdout

    def test_status_201(self, http_binary, httpbin):
        """Test 201 Created response."""
        result = http_binary.run(
            "--ignore-stdin",
            "GET", f"{httpbin}/status/201"
        )
        assert result.returncode == 0
        assert "201" in result.stdout

    def test_status_204(self, http_binary, httpbin):
        """Test 204 No Content response."""
        result = http_binary.run(
            "--ignore-stdin",
            "GET", f"{httpbin}/status/204"
        )
        assert result.returncode == 0

    def test_status_400(self, http_binary, httpbin):
        """Test 400 Bad Request response."""
        result = http_binary.run(
            "--ignore-stdin",
            "GET", f"{httpbin}/status/400"
        )
        # xh returns non-zero for 4xx by default, httpie returns 0
        assert "400" in result.stdout

    def test_status_401(self, http_binary, httpbin):
        """Test 401 Unauthorized response."""
        result = http_binary.run(
            "--ignore-stdin",
            "GET", f"{httpbin}/status/401"
        )
        # xh returns non-zero for 4xx by default, httpie returns 0
        assert "401" in result.stdout

    def test_status_403(self, http_binary, httpbin):
        """Test 403 Forbidden response."""
        result = http_binary.run(
            "--ignore-stdin",
            "GET", f"{httpbin}/status/403"
        )
        # xh returns non-zero for 4xx by default, httpie returns 0
        assert "403" in result.stdout

    def test_status_404(self, http_binary, httpbin):
        """Test 404 Not Found response."""
        result = http_binary.run(
            "--ignore-stdin",
            "GET", f"{httpbin}/status/404"
        )
        # xh returns non-zero for 4xx by default, httpie returns 0
        assert "404" in result.stdout

    def test_status_500(self, http_binary, httpbin):
        """Test 500 Internal Server Error response."""
        result = http_binary.run(
            "--ignore-stdin",
            "GET", f"{httpbin}/status/500"
        )
        # xh returns non-zero for 5xx by default, httpie returns 0
        assert "500" in result.stdout


class TestCheckStatus:
    """--check-status flag tests."""

    def test_check_status_success(self, http_binary, httpbin):
        """Test --check-status with successful response."""
        result = http_binary.run(
            "--ignore-stdin", "--check-status",
            "GET", f"{httpbin}/status/200"
        )
        assert result.returncode == 0

    def test_check_status_4xx_error(self, http_binary, httpbin):
        """Test --check-status with 4xx response returns error."""
        result = http_binary.run(
            "--ignore-stdin", "--check-status",
            "GET", f"{httpbin}/status/404"
        )
        assert result.returncode != 0 or "404" in result.stderr

    def test_check_status_5xx_error(self, http_binary, httpbin):
        """Test --check-status with 5xx response returns error."""
        result = http_binary.run(
            "--ignore-stdin", "--check-status",
            "GET", f"{httpbin}/status/500"
        )
        assert result.returncode != 0 or "500" in result.stderr


class TestCompression:
    """Compression tests."""

    def test_gzip_response(self, http_binary, httpbin):
        """Test gzip compressed response handling."""
        result = http_binary.run(
            "--ignore-stdin",
            "GET", f"{httpbin}/gzip"
        )
        assert result.returncode == 0
        assert "gzip" in result.stdout.lower()

    def test_deflate_response(self, http_binary, httpbin):
        """Test deflate compressed response handling."""
        result = http_binary.run(
            "--ignore-stdin",
            "GET", f"{httpbin}/deflate"
        )
        assert result.returncode == 0
        assert "deflate" in result.stdout.lower()


class TestVerbose:
    """Verbose output tests."""

    def test_verbose_shows_request_headers(self, http_binary, httpbin):
        """Test verbose mode shows request headers."""
        result = http_binary.run(
            "--ignore-stdin", "--verbose",
            "GET", f"{httpbin}/get"
        )
        assert result.returncode == 0
        assert "GET /get" in result.stdout
        assert "Host:" in result.stdout

    def test_verbose_with_data(self, http_binary, httpbin):
        """Test verbose mode shows request body."""
        result = http_binary.run(
            "--ignore-stdin", "--verbose",
            "POST", f"{httpbin}/post",
            "test=value"
        )
        assert result.returncode == 0
        assert "test" in result.stdout


class TestOutputOptions:
    """Output option tests."""

    def test_print_headers_only(self, http_binary, httpbin):
        """Test -h prints response headers only."""
        result = http_binary.run(
            "--ignore-stdin", "-h",
            "GET", f"{httpbin}/get"
        )
        assert result.returncode == 0
        assert "200" in result.stdout or "OK" in result.stdout

    def test_print_body_only(self, http_binary, httpbin):
        """Test -b prints response body only."""
        result = http_binary.run(
            "--ignore-stdin", "-b",
            "GET", f"{httpbin}/get"
        )
        assert result.returncode == 0
        assert "{" in result.stdout

    def test_print_request_headers(self, http_binary, httpbin):
        """Test -p H prints request headers."""
        result = http_binary.run(
            "--ignore-stdin", "-p", "H",
            "GET", f"{httpbin}/get"
        )
        assert result.returncode == 0
        assert "GET /get" in result.stdout


class TestBinaryData:
    """Binary data tests."""

    def test_binary_response(self, http_binary, httpbin):
        """Test binary response handling."""
        import subprocess
        cmd = http_binary.get_command(
            "--ignore-stdin",
            "GET", f"{httpbin}/bytes/100"
        )
        result = subprocess.run(
            cmd,
            cwd=http_binary.work_dir,
            capture_output=True,
        )
        assert result.returncode == 0


class TestJSON:
    """JSON handling tests with real server."""

    def test_json_post(self, http_binary, httpbin):
        """Test JSON POST request."""
        result = http_binary.run(
            "--ignore-stdin",
            "POST", f"{httpbin}/post",
            "string=value", "number:=42", "bool:=true"
        )
        assert result.returncode == 0
        assert "value" in result.stdout

    def test_json_nested(self, http_binary, httpbin):
        """Test nested JSON in POST request."""
        result = http_binary.run(
            "--ignore-stdin",
            "POST", f"{httpbin}/post",
            'nested:={"key": "value"}'
        )
        assert result.returncode == 0

    def test_json_array(self, http_binary, httpbin):
        """Test JSON array in POST request."""
        result = http_binary.run(
            "--ignore-stdin",
            "POST", f"{httpbin}/post",
            'array:=[1, 2, 3]'
        )
        assert result.returncode == 0


class TestQuiet:
    """Quiet mode tests."""

    def test_quiet_mode(self, http_binary, httpbin):
        """Test quiet mode suppresses output."""
        result = http_binary.run(
            "--ignore-stdin", "--quiet",
            "GET", f"{httpbin}/get"
        )
        assert result.returncode == 0
        assert result.stdout == "" or len(result.stdout.strip()) == 0


class TestFollow:
    """Redirect following tests."""

    def test_no_follow_by_default(self, http_binary, httpbin):
        """Test redirects are not followed by default."""
        result = http_binary.run(
            "--ignore-stdin", "-h",
            "GET", f"{httpbin}/redirect/3"
        )
        # xh returns non-zero for 3xx by default, httpie returns 0
        assert "302" in result.stdout or "Location" in result.stdout

    def test_follow_redirects(self, http_binary, httpbin):
        """Test --follow follows redirects."""
        result = http_binary.run(
            "--ignore-stdin", "--follow",
            "GET", f"{httpbin}/redirect/3"
        )
        assert result.returncode == 0
        assert "redirected" in result.stdout.lower()

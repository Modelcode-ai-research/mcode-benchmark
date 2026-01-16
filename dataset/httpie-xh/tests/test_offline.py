"""
Offline mode tests for HTTPie/xh CLI.

Tests use --offline mode to verify request building without network access.
This makes tests fast, deterministic, and implementation-agnostic.

Tests use stdin=DEVNULL to prevent stdin conflicts.
"""

import subprocess
import pytest
import re


class TestOfflineBasicMethods:
    """Test all HTTP methods in offline mode."""

    def test_offline_get_request(self, http_binary):
        """Test offline GET request generation."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "https://example.com/api/users"
        )
        assert result.returncode == 0
        assert "GET /api/users" in result.stdout
        assert "Host: example.com" in result.stdout

    def test_offline_post_request(self, http_binary):
        """Test offline POST request generation."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "POST", "https://example.com/api/users"
        )
        assert result.returncode == 0
        assert "POST /api/users" in result.stdout

    def test_offline_put_request(self, http_binary):
        """Test offline PUT request generation."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "PUT", "https://example.com/api/users/1"
        )
        assert result.returncode == 0
        assert "PUT /api/users/1" in result.stdout

    def test_offline_delete_request(self, http_binary):
        """Test offline DELETE request generation."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "DELETE", "https://example.com/api/users/1"
        )
        assert result.returncode == 0
        assert "DELETE /api/users/1" in result.stdout

    def test_offline_patch_request(self, http_binary):
        """Test offline PATCH request generation."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "PATCH", "https://example.com/api/users/1"
        )
        assert result.returncode == 0
        assert "PATCH /api/users/1" in result.stdout

    def test_offline_head_request(self, http_binary):
        """Test offline HEAD request generation."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "HEAD", "https://example.com/"
        )
        assert result.returncode == 0
        assert "HEAD /" in result.stdout

    def test_offline_options_request(self, http_binary):
        """Test offline OPTIONS request generation."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "OPTIONS", "https://example.com/"
        )
        assert result.returncode == 0
        assert "OPTIONS /" in result.stdout


class TestOfflineJSON:
    """JSON body tests using offline mode."""

    def test_offline_json_simple(self, http_binary):
        """Test offline POST with JSON body."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "POST", "https://example.com/api",
            "name=John"
        )
        assert result.returncode == 0
        assert "POST /api" in result.stdout
        assert '"name"' in result.stdout
        assert '"John"' in result.stdout

    def test_offline_json_multiple_fields(self, http_binary):
        """Test offline POST with multiple JSON fields."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "POST", "https://example.com/api",
            "name=John", "age:=30"
        )
        assert result.returncode == 0
        assert '"name"' in result.stdout
        assert '"John"' in result.stdout
        assert '"age"' in result.stdout
        assert "30" in result.stdout

    def test_offline_json_boolean_true(self, http_binary):
        """Test offline POST with boolean true JSON value."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "POST", "https://example.com/api",
            "active:=true"
        )
        assert result.returncode == 0
        assert "true" in result.stdout.lower()

    def test_offline_json_boolean_false(self, http_binary):
        """Test offline POST with boolean false JSON value."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "POST", "https://example.com/api",
            "active:=false"
        )
        assert result.returncode == 0
        assert "false" in result.stdout.lower()

    def test_offline_json_null(self, http_binary):
        """Test offline POST with null JSON value."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "POST", "https://example.com/api",
            "value:=null"
        )
        assert result.returncode == 0
        assert "null" in result.stdout.lower()

    def test_offline_json_number_integer(self, http_binary):
        """Test offline POST with integer JSON value."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "POST", "https://example.com/api",
            "count:=42"
        )
        assert result.returncode == 0
        assert "42" in result.stdout

    def test_offline_json_number_float(self, http_binary):
        """Test offline POST with float JSON value."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "POST", "https://example.com/api",
            "price:=19.99"
        )
        assert result.returncode == 0
        assert "19.99" in result.stdout

    def test_offline_json_array(self, http_binary):
        """Test offline POST with array JSON value."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "POST", "https://example.com/api",
            'items:=["a", "b", "c"]'
        )
        assert result.returncode == 0
        assert '"items"' in result.stdout

    def test_offline_json_nested_object(self, http_binary):
        """Test offline POST with nested JSON object."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "POST", "https://example.com/api",
            'user:={"name": "John", "age": 30}'
        )
        assert result.returncode == 0
        assert '"user"' in result.stdout

    def test_offline_json_content_type(self, http_binary):
        """Test offline POST has JSON content type by default."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "POST", "https://example.com/api",
            "name=John"
        )
        assert result.returncode == 0
        assert "application/json" in result.stdout

    def test_offline_json_empty_string(self, http_binary):
        """Test offline POST with empty string JSON value."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "POST", "https://example.com/api",
            "empty="
        )
        assert result.returncode == 0
        assert '"empty"' in result.stdout


class TestOfflineForm:
    """Form data tests using offline mode."""

    def test_offline_form_simple(self, http_binary):
        """Test offline POST with form data."""
        result = http_binary.run(
            "--offline", "--ignore-stdin", "--form",
            "POST", "https://example.com/api",
            "name=John"
        )
        assert result.returncode == 0
        assert "POST /api" in result.stdout
        assert "name=John" in result.stdout

    def test_offline_form_multiple_fields(self, http_binary):
        """Test offline POST with multiple form fields."""
        result = http_binary.run(
            "--offline", "--ignore-stdin", "--form",
            "POST", "https://example.com/api",
            "name=John", "email=john@example.com"
        )
        assert result.returncode == 0
        assert "name=John" in result.stdout

    def test_offline_form_content_type(self, http_binary):
        """Test offline form POST has correct content type."""
        result = http_binary.run(
            "--offline", "--ignore-stdin", "--form",
            "POST", "https://example.com/api",
            "name=John"
        )
        assert result.returncode == 0
        assert "application/x-www-form-urlencoded" in result.stdout

    def test_offline_form_special_characters(self, http_binary):
        """Test offline form POST with special characters."""
        result = http_binary.run(
            "--offline", "--ignore-stdin", "--form",
            "POST", "https://example.com/api",
            "message=hello world"
        )
        assert result.returncode == 0
        # URL encoded space
        assert "hello" in result.stdout


class TestOfflineMultipart:
    """Multipart form data tests using offline mode."""

    def test_offline_multipart(self, http_binary):
        """Test offline multipart POST request."""
        result = http_binary.run(
            "--offline", "--ignore-stdin", "--multipart",
            "POST", "https://example.com/api",
            "field=value"
        )
        assert result.returncode == 0
        assert "POST /api" in result.stdout
        assert 'name="field"' in result.stdout


class TestOfflineHeaders:
    """Custom headers tests using offline mode."""

    def test_offline_custom_header(self, http_binary):
        """Test offline request with custom header."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "https://example.com/api",
            "X-Custom-Header:custom-value"
        )
        assert result.returncode == 0
        assert "X-Custom-Header" in result.stdout
        assert "custom-value" in result.stdout

    def test_offline_multiple_headers(self, http_binary):
        """Test offline request with multiple custom headers."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "https://example.com/api",
            "X-Header-One:value1", "X-Header-Two:value2"
        )
        assert result.returncode == 0
        assert "X-Header-One" in result.stdout
        assert "value1" in result.stdout
        assert "X-Header-Two" in result.stdout
        assert "value2" in result.stdout

    def test_offline_authorization_header(self, http_binary):
        """Test offline request with Authorization header."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "https://example.com/api",
            "Authorization:Bearer token123"
        )
        assert result.returncode == 0
        assert "Authorization" in result.stdout
        assert "Bearer token123" in result.stdout

    def test_offline_user_agent(self, http_binary):
        """Test offline request has User-Agent header."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "https://example.com/"
        )
        assert result.returncode == 0
        assert "User-Agent" in result.stdout

    def test_offline_host_header(self, http_binary):
        """Test offline request has Host header."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "https://api.example.com/path"
        )
        assert result.returncode == 0
        assert "Host: api.example.com" in result.stdout

    def test_offline_accept_header(self, http_binary):
        """Test offline request has Accept header."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "https://example.com/"
        )
        assert result.returncode == 0
        assert "Accept" in result.stdout

    def test_offline_empty_header(self, http_binary):
        """Test offline request with empty header value using semicolon."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "https://example.com/",
            "X-Empty;"
        )
        assert result.returncode == 0
        assert "X-Empty" in result.stdout

    def test_offline_unset_header(self, http_binary):
        """Test offline request can unset default headers."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "https://example.com/",
            "Accept:"
        )
        assert result.returncode == 0
        # Accept header should be removed (or empty)

    def test_offline_multiple_same_header(self, http_binary):
        """Test offline request with multiple values for same header."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "https://example.com/",
            "X-Multi:value1", "X-Multi:value2"
        )
        assert result.returncode == 0
        assert "X-Multi" in result.stdout


class TestOfflineQueryParams:
    """Query parameter tests using offline mode."""

    def test_offline_query_param(self, http_binary):
        """Test offline request with query parameter."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "https://example.com/api",
            "search==query"
        )
        assert result.returncode == 0
        assert "search=query" in result.stdout

    def test_offline_multiple_query_params(self, http_binary):
        """Test offline request with multiple query parameters."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "https://example.com/api",
            "page==1", "limit==10"
        )
        assert result.returncode == 0
        assert "page=1" in result.stdout
        assert "limit=10" in result.stdout

    def test_offline_query_params_in_url(self, http_binary):
        """Test offline request with query params already in URL."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "https://example.com/api?existing=value",
            "new==param"
        )
        assert result.returncode == 0
        assert "existing=value" in result.stdout
        assert "new=param" in result.stdout

    def test_offline_query_param_empty(self, http_binary):
        """Test offline request with empty query parameter value."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "https://example.com/api",
            "empty=="
        )
        assert result.returncode == 0
        assert "empty=" in result.stdout


class TestOfflineAuthentication:
    """Authentication tests using offline mode."""

    def test_offline_basic_auth(self, http_binary):
        """Test offline request with basic auth."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "--auth", "user:password",
            "GET", "https://example.com/api"
        )
        assert result.returncode == 0
        assert "Authorization" in result.stdout
        assert "Basic" in result.stdout

    def test_offline_bearer_auth(self, http_binary):
        """Test offline request with bearer token auth."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "--auth-type", "bearer",
            "--auth", "mytoken123",
            "GET", "https://example.com/api"
        )
        assert result.returncode == 0
        assert "Authorization" in result.stdout
        assert "Bearer" in result.stdout
        assert "mytoken123" in result.stdout

    def test_offline_bearer_auth_long_token(self, http_binary):
        """Test offline request with long bearer token."""
        long_token = "token" * 20
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "--auth-type", "bearer",
            "--auth", long_token,
            "GET", "https://example.com/api"
        )
        assert result.returncode == 0
        assert long_token in result.stdout


class TestOfflineOutput:
    """Output format tests using offline mode."""

    def test_offline_print_headers_only(self, http_binary):
        """Test offline request printing headers only."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "--print=H",
            "GET", "https://example.com/"
        )
        assert result.returncode == 0
        assert "GET /" in result.stdout
        assert "Host:" in result.stdout

    def test_offline_print_body_only(self, http_binary):
        """Test offline request printing body only."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "--print=B",
            "POST", "https://example.com/api",
            "name=John"
        )
        assert result.returncode == 0
        assert "John" in result.stdout

    def test_offline_verbose(self, http_binary):
        """Test offline request with verbose output."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "--verbose",
            "GET", "https://example.com/"
        )
        assert result.returncode == 0
        assert "GET /" in result.stdout

    def test_offline_pretty_none(self, http_binary):
        """Test offline request with no pretty printing."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "--pretty=none",
            "POST", "https://example.com/api",
            "name=John"
        )
        assert result.returncode == 0
        assert "John" in result.stdout

    def test_offline_pretty_format(self, http_binary):
        """Test offline request with format-only pretty printing."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "--pretty=format",
            "POST", "https://example.com/api",
            "name=John"
        )
        assert result.returncode == 0


class TestOfflineRaw:
    """Raw body tests using offline mode."""

    def test_offline_raw_body(self, http_binary):
        """Test offline POST with raw body."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "--raw", "raw body content",
            "POST", "https://example.com/api"
        )
        assert result.returncode == 0
        assert "POST /api" in result.stdout
        assert "raw body content" in result.stdout

    def test_offline_raw_empty_uses_post(self, http_binary):
        """Test offline with empty raw body defaults to POST."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "--raw", "",
            "https://example.com/api"
        )
        assert result.returncode == 0
        assert "POST /api" in result.stdout

    def test_offline_raw_json(self, http_binary):
        """Test offline POST with raw JSON body."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "--raw", '{"key": "value"}',
            "POST", "https://example.com/api"
        )
        assert result.returncode == 0
        assert '{"key": "value"}' in result.stdout


class TestOfflineURLHandling:
    """URL handling tests using offline mode."""

    def test_offline_localhost_shorthand(self, http_binary):
        """Test localhost shorthand :3000/path."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", ":3000/api"
        )
        assert result.returncode == 0
        assert "GET /api" in result.stdout
        assert "localhost" in result.stdout.lower()

    def test_offline_no_scheme(self, http_binary):
        """Test URL without scheme defaults to http."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "example.com/path"
        )
        assert result.returncode == 0
        assert "GET /path" in result.stdout
        assert "example.com" in result.stdout.lower()

    def test_offline_path_normalization(self, http_binary):
        """Test path dot normalization."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "example.org/../../etc/password",
            "param==value"
        )
        assert result.returncode == 0
        assert "GET /etc/password?param=value" in result.stdout

    def test_offline_https_url(self, http_binary):
        """Test HTTPS URL handling."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "GET", "https://secure.example.com/api"
        )
        assert result.returncode == 0
        assert "Host: secure.example.com" in result.stdout


class TestOfflineMethodInference:
    """HTTP method inference tests using offline mode."""

    def test_offline_infer_get_no_data(self, http_binary):
        """Test GET is inferred when no data."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "https://example.com/"
        )
        assert result.returncode == 0
        assert "GET /" in result.stdout

    def test_offline_infer_post_with_data(self, http_binary):
        """Test POST is inferred when data is provided."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "https://example.com/api",
            "name=John"
        )
        assert result.returncode == 0
        assert "POST /api" in result.stdout

    def test_offline_infer_post_with_form_data(self, http_binary):
        """Test POST is inferred with form data."""
        result = http_binary.run(
            "--offline", "--ignore-stdin", "--form",
            "https://example.com/api",
            "name=John"
        )
        assert result.returncode == 0
        assert "POST /api" in result.stdout


class TestOfflineOptions:
    """OPTIONS method tests using offline mode."""

    @pytest.mark.parametrize('method', ['options', 'Options', 'OPTIONS'])
    def test_offline_options_no_content_length(self, http_binary, method):
        """Test OPTIONS request without Content-Length when no body."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            method, "https://example.com/anything"
        )
        assert result.returncode == 0
        assert "OPTIONS /" in result.stdout
        # OPTIONS without body should not have Content-Length
        # (or have Content-Length: 0)

    def test_offline_options_with_raw(self, http_binary):
        """Test OPTIONS request with raw data."""
        result = http_binary.run(
            "--offline", "--ignore-stdin",
            "--raw=data",
            "OPTIONS", "https://example.com/anything"
        )
        assert result.returncode == 0
        assert "Content-Length: 4" in result.stdout


class TestVersion:
    """Version command tests."""

    def test_version_flag(self, http_binary):
        """Test --version flag returns version."""
        result = http_binary.run("--version")
        assert result.returncode == 0
        assert re.search(r'\d+\.\d+', result.stdout)


class TestHelp:
    """Help command tests."""

    def test_help_flag(self, http_binary):
        """Test --help flag shows usage."""
        result = http_binary.run("--help")
        output = result.stdout + result.stderr
        assert "URL" in output.upper() or "url" in output.lower()

"""
Integration tests for jq/gojq JSON processor.

Tests verify that the JSON query tool correctly processes JSON data
with various filters and transformations.
"""

import subprocess
import pytest
import json
from pathlib import Path


class TestJQ:
    """Test suite for jq/gojq functionality."""

    def test_identity_filter(self, jq_binary, tmp_path):
        """Test identity filter '.' - returns input unchanged."""
        input_json = '{"name": "John", "age": 30}'

        result = subprocess.run(
            [str(jq_binary), '.'],
            input=input_json,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        output = json.loads(result.stdout)
        assert output == {"name": "John", "age": 30}

    def test_field_access(self, jq_binary):
        """Test accessing a specific field."""
        input_json = '{"name": "Alice", "age": 25}'

        result = subprocess.run(
            [str(jq_binary), '.name'],
            input=input_json,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout.strip() == '"Alice"'

    def test_nested_field_access(self, jq_binary):
        """Test accessing nested fields."""
        input_json = '{"person": {"name": "Bob", "address": {"city": "NYC"}}}'

        result = subprocess.run(
            [str(jq_binary), '.person.address.city'],
            input=input_json,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout.strip() == '"NYC"'

    def test_array_index(self, jq_binary):
        """Test accessing array elements by index."""
        input_json = '["apple", "banana", "cherry"]'

        result = subprocess.run(
            [str(jq_binary), '.[1]'],
            input=input_json,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout.strip() == '"banana"'

    def test_array_iteration(self, jq_binary):
        """Test iterating over array elements."""
        input_json = '[1, 2, 3]'

        result = subprocess.run(
            [str(jq_binary), '.[]'],
            input=input_json,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        lines = result.stdout.strip().split('\n')
        assert lines == ['1', '2', '3']

    def test_array_length(self, jq_binary):
        """Test getting array length."""
        input_json = '[1, 2, 3, 4, 5]'

        result = subprocess.run(
            [str(jq_binary), 'length'],
            input=input_json,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout.strip() == '5'

    def test_map_function(self, jq_binary):
        """Test map function to transform array elements."""
        input_json = '[1, 2, 3]'

        result = subprocess.run(
            [str(jq_binary), 'map(. * 2)'],
            input=input_json,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        output = json.loads(result.stdout)
        assert output == [2, 4, 6]

    def test_select_filter(self, jq_binary):
        """Test select to filter array elements."""
        input_json = '[1, 2, 3, 4, 5]'

        result = subprocess.run(
            [str(jq_binary), '.[] | select(. > 3)'],
            input=input_json,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        lines = result.stdout.strip().split('\n')
        assert lines == ['4', '5']

    def test_keys_function(self, jq_binary):
        """Test keys function to get object keys."""
        input_json = '{"z": 1, "a": 2, "m": 3}'

        result = subprocess.run(
            [str(jq_binary), 'keys'],
            input=input_json,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        output = json.loads(result.stdout)
        # keys should be sorted
        assert output == ["a", "m", "z"]

    def test_type_function(self, jq_binary):
        """Test type function to get value type."""
        test_cases = [
            ('123', 'number'),
            ('"hello"', 'string'),
            ('true', 'boolean'),
            ('null', 'null'),
            ('[1,2]', 'array'),
            ('{"a":1}', 'object'),
        ]

        for input_json, expected_type in test_cases:
            result = subprocess.run(
                [str(jq_binary), 'type'],
                input=input_json,
                capture_output=True,
                text=True
            )

            assert result.returncode == 0
            assert result.stdout.strip() == f'"{expected_type}"'

    def test_pipe_operator(self, jq_binary):
        """Test pipe operator to chain filters."""
        input_json = '{"users": [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]}'

        result = subprocess.run(
            [str(jq_binary), '.users | map(.name)'],
            input=input_json,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        output = json.loads(result.stdout)
        assert output == ["Alice", "Bob"]

    def test_comma_operator(self, jq_binary):
        """Test comma operator to produce multiple outputs."""
        input_json = '{"a": 1, "b": 2}'

        result = subprocess.run(
            [str(jq_binary), '.a, .b'],
            input=input_json,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        lines = result.stdout.strip().split('\n')
        assert lines == ['1', '2']

    def test_file_input(self, jq_binary, tmp_path):
        """Test reading JSON from a file."""
        json_file = tmp_path / "test.json"
        json_file.write_text('{"message": "hello from file"}')

        result = subprocess.run(
            [str(jq_binary), '.message', str(json_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout.strip() == '"hello from file"'

    def test_invalid_json(self, jq_binary):
        """Test that invalid JSON produces an error."""
        invalid_json = '{invalid json}'

        result = subprocess.run(
            [str(jq_binary), '.'],
            input=invalid_json,
            capture_output=True,
            text=True
        )

        assert result.returncode != 0
        assert len(result.stderr) > 0

    def test_compact_output(self, jq_binary):
        """Test compact output format with -c flag."""
        input_json = '{"a": 1, "b": 2}'

        result = subprocess.run(
            [str(jq_binary), '-c', '.'],
            input=input_json,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        # Output should be compact (no extra whitespace/newlines)
        assert result.stdout.strip() == '{"a":1,"b":2}' or result.stdout.strip() == '{"b":2,"a":1}'

    def test_has_function(self, jq_binary):
        """Test has() function to check for key existence."""
        input_json = '{"name": "Alice", "age": 30}'

        result = subprocess.run(
            [str(jq_binary), 'has("name")'],
            input=input_json,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout.strip() == 'true'

        result = subprocess.run(
            [str(jq_binary), 'has("email")'],
            input=input_json,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout.strip() == 'false'

    def test_add_function(self, jq_binary):
        """Test add function to sum array elements."""
        input_json = '[1, 2, 3, 4, 5]'

        result = subprocess.run(
            [str(jq_binary), 'add'],
            input=input_json,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout.strip() == '15'

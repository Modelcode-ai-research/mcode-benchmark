"""
Integration tests for Prettier json formatting.

Auto-generated from Prettier snapshot tests.
Total: 50 tests
"""

import subprocess
import pytest


class TestJson:
    """Tests for json formatting."""

    def test_0000_array_json(self, prettier_binary):
        """Test: array.json"""
        input_code = "[\n  [\n1,null],\n  [1,null,],\n  [null,],\n  [0,],\n  [false,],\n  ['',]\n]\n"
        expected = '[[1, null], [1, null], [null], [0], [false], [""]]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="array.json", trailingComma="all"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_array_json(self, prettier_binary):
        """Test: array.json"""
        input_code = "[\n  [\n1,null],\n  [1,null,],\n  [null,],\n  [0,],\n  [false,],\n  ['',]\n]\n"
        expected = '[[1, null], [1, null], [null], [0], [false], [""]]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="array.json", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_array_json(self, prettier_binary):
        """Test: array.json"""
        input_code = "[\n  [\n1,null],\n  [1,null,],\n  [null,],\n  [0,],\n  [false,],\n  ['',]\n]\n"
        expected = '[\n  [\n    1,\n    null\n  ],\n  [\n    1,\n    null\n  ],\n  [\n    null\n  ],\n  [\n    0\n  ],\n  [\n    false\n  ],\n  [\n    ""\n  ]\n]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json-stringify",
            print_width=80, stdin_file_path="array.json"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_boolean_json(self, prettier_binary):
        """Test: boolean.json"""
        input_code = 'true\n'
        expected = 'true\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="boolean.json", trailingComma="all"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_boolean_json(self, prettier_binary):
        """Test: boolean.json"""
        input_code = 'true\n'
        expected = 'true\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="boolean.json", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0005_boolean_json(self, prettier_binary):
        """Test: boolean.json"""
        input_code = 'true\n'
        expected = 'true\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json-stringify",
            print_width=80, stdin_file_path="boolean.json"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0006_json5_json(self, prettier_binary):
        """Test: json5.json"""
        input_code = '[\n{\n  \'//\': \'JSON5 allow `Infinity` and `NaN`\',\n  numbers: [\n    Infinity,\n    -Infinity,\n    NaN,\n  ],\n  Infinity: NaN,\n  NaN: Infinity,\n  NaN: -Infinity,\n},\n{\n  \'//\': \'JSON5 numbers\',\n  hexadecimal: 0xdecaf,\n  leadingDecimalPoint: .8675309, andTrailing: 8675309.,\n  positiveSign: +1,\n},\n{\n  \'//\': \'JSON5 strings\',\nsingleQuotes: \'I can use "double quotes" here\',\n  lineBreaks: "Look, Mom! \\\nNo \\\\n\'s!",\n}\n]\n'
        expected = '[\n  {\n    "//": "JSON5 allow `Infinity` and `NaN`",\n    "numbers": [Infinity, -Infinity, NaN],\n    "Infinity": NaN,\n    "NaN": Infinity,\n    "NaN": -Infinity\n  },\n  {\n    "//": "JSON5 numbers",\n    "hexadecimal": 0xdecaf,\n    "leadingDecimalPoint": 0.8675309,\n    "andTrailing": 8675309,\n    "positiveSign": +1\n  },\n  {\n    "//": "JSON5 strings",\n    "singleQuotes": "I can use \\"double quotes\\" here",\n    "lineBreaks": "Look, Mom! \\\nNo \\\\n\'s!"\n  }\n]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="json5.json", trailingComma="all"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0007_json5_json(self, prettier_binary):
        """Test: json5.json"""
        input_code = '[\n{\n  \'//\': \'JSON5 allow `Infinity` and `NaN`\',\n  numbers: [\n    Infinity,\n    -Infinity,\n    NaN,\n  ],\n  Infinity: NaN,\n  NaN: Infinity,\n  NaN: -Infinity,\n},\n{\n  \'//\': \'JSON5 numbers\',\n  hexadecimal: 0xdecaf,\n  leadingDecimalPoint: .8675309, andTrailing: 8675309.,\n  positiveSign: +1,\n},\n{\n  \'//\': \'JSON5 strings\',\nsingleQuotes: \'I can use "double quotes" here\',\n  lineBreaks: "Look, Mom! \\\nNo \\\\n\'s!",\n}\n]\n'
        expected = '[\n  {\n    "//": "JSON5 allow `Infinity` and `NaN`",\n    "numbers": [Infinity, -Infinity, NaN],\n    "Infinity": NaN,\n    "NaN": Infinity,\n    "NaN": -Infinity\n  },\n  {\n    "//": "JSON5 numbers",\n    "hexadecimal": 0xdecaf,\n    "leadingDecimalPoint": 0.8675309,\n    "andTrailing": 8675309,\n    "positiveSign": +1\n  },\n  {\n    "//": "JSON5 strings",\n    "singleQuotes": "I can use \\"double quotes\\" here",\n    "lineBreaks": "Look, Mom! \\\nNo \\\\n\'s!"\n  }\n]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="json5.json", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0008_json5_json(self, prettier_binary):
        """Test: json5.json"""
        input_code = '[\n{\n  \'//\': \'JSON5 allow `Infinity` and `NaN`\',\n  numbers: [\n    Infinity,\n    -Infinity,\n    NaN,\n  ],\n  Infinity: NaN,\n  NaN: Infinity,\n  NaN: -Infinity,\n},\n{\n  \'//\': \'JSON5 numbers\',\n  hexadecimal: 0xdecaf,\n  leadingDecimalPoint: .8675309, andTrailing: 8675309.,\n  positiveSign: +1,\n},\n{\n  \'//\': \'JSON5 strings\',\nsingleQuotes: \'I can use "double quotes" here\',\n  lineBreaks: "Look, Mom! \\\nNo \\\\n\'s!",\n}\n]\n'
        expected = '[\n  {\n    "//": "JSON5 allow `Infinity` and `NaN`",\n    "numbers": [\n      Infinity,\n      -Infinity,\n      NaN\n    ],\n    "Infinity": NaN,\n    "NaN": Infinity,\n    "NaN": -Infinity\n  },\n  {\n    "//": "JSON5 numbers",\n    "hexadecimal": 912559,\n    "leadingDecimalPoint": 0.8675309,\n    "andTrailing": 8675309,\n    "positiveSign": 1\n  },\n  {\n    "//": "JSON5 strings",\n    "singleQuotes": "I can use \\"double quotes\\" here",\n    "lineBreaks": "Look, Mom! No \\\\n\'s!"\n  }\n]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json-stringify",
            print_width=80, stdin_file_path="json5.json"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0009_json6_json(self, prettier_binary):
        """Test: json6.json"""
        input_code = '[\n{\'//\': \'Keyword `undefined`\',\n    "data": [\n      {undefined: undefined},\n      undefined,\n      [undefined, ]\n    ]\n  },\n\n{\'//\': \'back-tick quoted strings\',\n    "data": [\n      ``,\n      `foo`,\n      `\n  multiple-line\n`,\n      `\\u{1F409}\\`\'"\\${}`,\n      {\'as-object-value\': `foo`}\n    ]\n  },\n\n{\'//\': \'String escapes \',\n    "data": [\n      \'\\0\', \'\\xFF\', \'\\u00FF\', `\\u{1F409}`\n    ]\n  },\n\n{\'//\': \'Numbers\',\n    "data": [\n      0o123, 0b101010, 1e5, 123_456, 0xDeeD_Beef,\n      0123,\n      -Infinity, -NaN,\n      +1, -1,\n      +0o123, +0b101010, +1e5, +123_456, +0xDeeD_Beef,\n      -0o123, -0b101010, -1e5, -123_456, -0xDeeD_Beef,\n    ]\n  },\n\n{\'//\': \'empty members\',\n    data: [\n      [,],\n      [1, , 2,,,,],\n      [1, , 2],\n      [1, , 2,]\n    ]\n  }\n]\n'
        expected = '[\n  {\n    "//": "Keyword `undefined`",\n    "data": [{ "undefined": undefined }, undefined, [undefined]]\n  },\n\n  {\n    "//": "back-tick quoted strings",\n    "data": [\n      ``,\n      `foo`,\n      `\n  multiple-line\n`,\n      `\\u{1F409}\\`\'"\\${}`,\n      { "as-object-value": `foo` }\n    ]\n  },\n\n  { "//": "String escapes ", "data": ["\\0", "\\xFF", "\\u00FF", `\\u{1F409}`] },\n\n  {\n    "//": "Numbers",\n    "data": [\n      0o123,\n      0b101010,\n      1e5,\n      123_456,\n      0xdeed_beef,\n      0123,\n      -Infinity,\n      -NaN,\n      +1,\n      -1,\n      +0o123,\n      +0b101010,\n      +1e5,\n      +123_456,\n      +0xdeed_beef,\n      -0o123,\n      -0b101010,\n      -1e5,\n      -123_456,\n      -0xdeed_beef\n    ]\n  },\n\n  { "//": "empty members", "data": [[,], [1, , 2, , , ,], [1, , 2], [1, , 2]] }\n]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="json6.json", trailingComma="all"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0010_json6_json(self, prettier_binary):
        """Test: json6.json"""
        input_code = '[\n{\'//\': \'Keyword `undefined`\',\n    "data": [\n      {undefined: undefined},\n      undefined,\n      [undefined, ]\n    ]\n  },\n\n{\'//\': \'back-tick quoted strings\',\n    "data": [\n      ``,\n      `foo`,\n      `\n  multiple-line\n`,\n      `\\u{1F409}\\`\'"\\${}`,\n      {\'as-object-value\': `foo`}\n    ]\n  },\n\n{\'//\': \'String escapes \',\n    "data": [\n      \'\\0\', \'\\xFF\', \'\\u00FF\', `\\u{1F409}`\n    ]\n  },\n\n{\'//\': \'Numbers\',\n    "data": [\n      0o123, 0b101010, 1e5, 123_456, 0xDeeD_Beef,\n      0123,\n      -Infinity, -NaN,\n      +1, -1,\n      +0o123, +0b101010, +1e5, +123_456, +0xDeeD_Beef,\n      -0o123, -0b101010, -1e5, -123_456, -0xDeeD_Beef,\n    ]\n  },\n\n{\'//\': \'empty members\',\n    data: [\n      [,],\n      [1, , 2,,,,],\n      [1, , 2],\n      [1, , 2,]\n    ]\n  }\n]\n'
        expected = '[\n  {\n    "//": "Keyword `undefined`",\n    "data": [{ "undefined": undefined }, undefined, [undefined]]\n  },\n\n  {\n    "//": "back-tick quoted strings",\n    "data": [\n      ``,\n      `foo`,\n      `\n  multiple-line\n`,\n      `\\u{1F409}\\`\'"\\${}`,\n      { "as-object-value": `foo` }\n    ]\n  },\n\n  { "//": "String escapes ", "data": ["\\0", "\\xFF", "\\u00FF", `\\u{1F409}`] },\n\n  {\n    "//": "Numbers",\n    "data": [\n      0o123,\n      0b101010,\n      1e5,\n      123_456,\n      0xdeed_beef,\n      0123,\n      -Infinity,\n      -NaN,\n      +1,\n      -1,\n      +0o123,\n      +0b101010,\n      +1e5,\n      +123_456,\n      +0xdeed_beef,\n      -0o123,\n      -0b101010,\n      -1e5,\n      -123_456,\n      -0xdeed_beef\n    ]\n  },\n\n  { "//": "empty members", "data": [[,], [1, , 2, , , ,], [1, , 2], [1, , 2]] }\n]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="json6.json", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0011_json6_json(self, prettier_binary):
        """Test: json6.json"""
        input_code = '[\n{\'//\': \'Keyword `undefined`\',\n    "data": [\n      {undefined: undefined},\n      undefined,\n      [undefined, ]\n    ]\n  },\n\n{\'//\': \'back-tick quoted strings\',\n    "data": [\n      ``,\n      `foo`,\n      `\n  multiple-line\n`,\n      `\\u{1F409}\\`\'"\\${}`,\n      {\'as-object-value\': `foo`}\n    ]\n  },\n\n{\'//\': \'String escapes \',\n    "data": [\n      \'\\0\', \'\\xFF\', \'\\u00FF\', `\\u{1F409}`\n    ]\n  },\n\n{\'//\': \'Numbers\',\n    "data": [\n      0o123, 0b101010, 1e5, 123_456, 0xDeeD_Beef,\n      0123,\n      -Infinity, -NaN,\n      +1, -1,\n      +0o123, +0b101010, +1e5, +123_456, +0xDeeD_Beef,\n      -0o123, -0b101010, -1e5, -123_456, -0xDeeD_Beef,\n    ]\n  },\n\n{\'//\': \'empty members\',\n    data: [\n      [,],\n      [1, , 2,,,,],\n      [1, , 2],\n      [1, , 2,]\n    ]\n  }\n]\n'
        expected = '[\n  {\n    "//": "Keyword `undefined`",\n    "data": [\n      {\n        "undefined": undefined\n      },\n      undefined,\n      [\n        undefined\n      ]\n    ]\n  },\n  {\n    "//": "back-tick quoted strings",\n    "data": [\n      "",\n      "foo",\n      "\\n  multiple-line\\n",\n      "🐉`\'\\"${}",\n      {\n        "as-object-value": "foo"\n      }\n    ]\n  },\n  {\n    "//": "String escapes ",\n    "data": [\n      "\\u0000",\n      "ÿ",\n      "ÿ",\n      "🐉"\n    ]\n  },\n  {\n    "//": "Numbers",\n    "data": [\n      83,\n      42,\n      100000,\n      123456,\n      3740122863,\n      83,\n      -Infinity,\n      -NaN,\n      1,\n      -1,\n      83,\n      42,\n      100000,\n      123456,\n      3740122863,\n      -83,\n      -42,\n      -100000,\n      -123456,\n      -3740122863\n    ]\n  },\n  {\n    "//": "empty members",\n    "data": [\n      [\n        null\n      ],\n      [\n        1,\n        null,\n        2,\n        null,\n        null,\n        null\n      ],\n      [\n        1,\n        null,\n        2\n      ],\n      [\n        1,\n        null,\n        2\n      ]\n    ]\n  }\n]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json-stringify",
            print_width=80, stdin_file_path="json6.json"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0012_key_value_json(self, prettier_binary):
        """Test: key-value.json"""
        input_code = '{\n    "string": "stringstringstringstringstringstringstringstringstringstringstringstringstringstringstring",\n    "stringstringstringstringstringstringstringstring": "stringstringstringstringstringstringstringstring",\n    "stringstringstringstringstringstringstringstringstringstringstringstringstringstringstring": "string"\n}\n'
        expected = '{\n  "string": "stringstringstringstringstringstringstringstringstringstringstringstringstringstringstring",\n  "stringstringstringstringstringstringstringstring": "stringstringstringstringstringstringstringstring",\n  "stringstringstringstringstringstringstringstringstringstringstringstringstringstringstring": "string"\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="key-value.json", trailingComma="all"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0013_key_value_json(self, prettier_binary):
        """Test: key-value.json"""
        input_code = '{\n    "string": "stringstringstringstringstringstringstringstringstringstringstringstringstringstringstring",\n    "stringstringstringstringstringstringstringstring": "stringstringstringstringstringstringstringstring",\n    "stringstringstringstringstringstringstringstringstringstringstringstringstringstringstring": "string"\n}\n'
        expected = '{\n  "string": "stringstringstringstringstringstringstringstringstringstringstringstringstringstringstring",\n  "stringstringstringstringstringstringstringstring": "stringstringstringstringstringstringstringstring",\n  "stringstringstringstringstringstringstringstringstringstringstringstringstringstringstring": "string"\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="key-value.json", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0014_key_value_json(self, prettier_binary):
        """Test: key-value.json"""
        input_code = '{\n    "string": "stringstringstringstringstringstringstringstringstringstringstringstringstringstringstring",\n    "stringstringstringstringstringstringstringstring": "stringstringstringstringstringstringstringstring",\n    "stringstringstringstringstringstringstringstringstringstringstringstringstringstringstring": "string"\n}\n'
        expected = '{\n  "string": "stringstringstringstringstringstringstringstringstringstringstringstringstringstringstring",\n  "stringstringstringstringstringstringstringstring": "stringstringstringstringstringstringstringstring",\n  "stringstringstringstringstringstringstringstringstringstringstringstringstringstringstring": "string"\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json-stringify",
            print_width=80, stdin_file_path="key-value.json"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0015_multi_line_json(self, prettier_binary):
        """Test: multi-line.json"""
        input_code = '{"key1":[true,false,null],"key2":{"key3":[1,2,"3",\n1e10,1e-3]}}\n'
        expected = '{ "key1": [true, false, null], "key2": { "key3": [1, 2, "3", 1e10, 1e-3] } }\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="multi-line.json", trailingComma="all"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0016_multi_line_json(self, prettier_binary):
        """Test: multi-line.json"""
        input_code = '{"key1":[true,false,null],"key2":{"key3":[1,2,"3",\n1e10,1e-3]}}\n'
        expected = '{ "key1": [true, false, null], "key2": { "key3": [1, 2, "3", 1e10, 1e-3] } }\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="multi-line.json", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0017_multi_line_json(self, prettier_binary):
        """Test: multi-line.json"""
        input_code = '{"key1":[true,false,null],"key2":{"key3":[1,2,"3",\n1e10,1e-3]}}\n'
        expected = '{\n  "key1": [\n    true,\n    false,\n    null\n  ],\n  "key2": {\n    "key3": [\n      1,\n      2,\n      "3",\n      10000000000,\n      0.001\n    ]\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json-stringify",
            print_width=80, stdin_file_path="multi-line.json"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0018_null_json(self, prettier_binary):
        """Test: null.json"""
        input_code = 'null\n'
        expected = 'null\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="null.json", trailingComma="all"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0019_null_json(self, prettier_binary):
        """Test: null.json"""
        input_code = 'null\n'
        expected = 'null\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="null.json", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0020_null_json(self, prettier_binary):
        """Test: null.json"""
        input_code = 'null\n'
        expected = 'null\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json-stringify",
            print_width=80, stdin_file_path="null.json"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0021_number_json(self, prettier_binary):
        """Test: number.json"""
        input_code = '0\n'
        expected = '0\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="number.json", trailingComma="all"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0022_number_json(self, prettier_binary):
        """Test: number.json"""
        input_code = '0\n'
        expected = '0\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="number.json", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0023_number_json(self, prettier_binary):
        """Test: number.json"""
        input_code = '0\n'
        expected = '0\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json-stringify",
            print_width=80, stdin_file_path="number.json"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0024_pass1_json(self, prettier_binary):
        """Test: pass1.json"""
        input_code = '[\n    "JSON Test Pattern pass1",\n    {"object with 1 member":["array with 1 element"]},\n    {},\n    [],\n    -42,\n    true,\n    false,\n    null,\n    {\n        "integer": 1234567890,\n        "real": -9876.543210,\n        "e": 0.123456789e-12,\n        "E": 1.234567890E+34,\n        "":  23456789012E66,\n        "zero": 0,\n        "one": 1,\n        "space": " ",\n        "quote": "\\"",\n        "backslash": "\\\\",\n        "controls": "\\b\\f\\n\\r\\t",\n        "slash": "/ & \\/",\n        "alpha": "abcdefghijklmnopqrstuvwyz",\n        "ALPHA": "ABCDEFGHIJKLMNOPQRSTUVWYZ",\n        "digit": "0123456789",\n        "0123456789": "digit",\n        "special": "`1~!@#$%^&*()_+-={\':[,]}|;.</>?",\n        "hex": "\\u0123\\u4567\\u89AB\\uCDEF\\uabcd\\uef4A",\n        "true": true,\n        "false": false,\n        "null": null,\n        "array":[  ],\n        "object":{  },\n        "address": "50 St. James Street",\n        "url": "http://www.JSON.org/",\n        "comment": "// /* <!-- --",\n        "# -- --> */": " ",\n        " s p a c e d " :[1,2 , 3\n\n,\n\n4 , 5        ,          6           ,7        ],"compact":[1,2,3,4,5,6,7],\n        "jsontext": "{\\"object with 1 member\\":[\\"array with 1 element\\"]}",\n        "quotes": "&#34; \\u0022 %22 0x22 034 &#x22;",\n        "\\/\\\\\\"\\uCAFE\\uBABE\\uAB98\\uFCDE\\ubcda\\uef4A\\b\\f\\n\\r\\t`1~!@#$%^&*()_+-=[]{}|;:\',./<>?"\n: "A key can be any string"\n    },\n    0.5 ,98.6\n,\n99.44\n,\n\n1066,\n1e1,\n0.1e1,\n1e-1,\n1e00,2e+00,2e-00\n,"rosebud"]\n'
        expected = '[\n  "JSON Test Pattern pass1",\n  { "object with 1 member": ["array with 1 element"] },\n  {},\n  [],\n  -42,\n  true,\n  false,\n  null,\n  {\n    "integer": 1234567890,\n    "real": -9876.54321,\n    "e": 0.123456789e-12,\n    "E": 1.23456789e34,\n    "": 23456789012e66,\n    "zero": 0,\n    "one": 1,\n    "space": " ",\n    "quote": "\\"",\n    "backslash": "\\\\",\n    "controls": "\\b\\f\\n\\r\\t",\n    "slash": "/ & \\/",\n    "alpha": "abcdefghijklmnopqrstuvwyz",\n    "ALPHA": "ABCDEFGHIJKLMNOPQRSTUVWYZ",\n    "digit": "0123456789",\n    "0123456789": "digit",\n    "special": "`1~!@#$%^&*()_+-={\':[,]}|;.</>?",\n    "hex": "\\u0123\\u4567\\u89AB\\uCDEF\\uabcd\\uef4A",\n    "true": true,\n    "false": false,\n    "null": null,\n    "array": [],\n    "object": {},\n    "address": "50 St. James Street",\n    "url": "http://www.JSON.org/",\n    "comment": "// /* <!-- --",\n    "# -- --> */": " ",\n    " s p a c e d ": [\n      1, 2, 3,\n\n      4, 5, 6, 7\n    ],\n    "compact": [1, 2, 3, 4, 5, 6, 7],\n    "jsontext": "{\\"object with 1 member\\":[\\"array with 1 element\\"]}",\n    "quotes": "&#34; \\u0022 %22 0x22 034 &#x22;",\n    "\\/\\\\\\"\\uCAFE\\uBABE\\uAB98\\uFCDE\\ubcda\\uef4A\\b\\f\\n\\r\\t`1~!@#$%^&*()_+-=[]{}|;:\',./<>?": "A key can be any string"\n  },\n  0.5,\n  98.6,\n  99.44,\n\n  1066,\n  1e1,\n  0.1e1,\n  1e-1,\n  1,\n  2,\n  2,\n  "rosebud"\n]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="pass1.json", trailingComma="all"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0025_pass1_json(self, prettier_binary):
        """Test: pass1.json"""
        input_code = '[\n    "JSON Test Pattern pass1",\n    {"object with 1 member":["array with 1 element"]},\n    {},\n    [],\n    -42,\n    true,\n    false,\n    null,\n    {\n        "integer": 1234567890,\n        "real": -9876.543210,\n        "e": 0.123456789e-12,\n        "E": 1.234567890E+34,\n        "":  23456789012E66,\n        "zero": 0,\n        "one": 1,\n        "space": " ",\n        "quote": "\\"",\n        "backslash": "\\\\",\n        "controls": "\\b\\f\\n\\r\\t",\n        "slash": "/ & \\/",\n        "alpha": "abcdefghijklmnopqrstuvwyz",\n        "ALPHA": "ABCDEFGHIJKLMNOPQRSTUVWYZ",\n        "digit": "0123456789",\n        "0123456789": "digit",\n        "special": "`1~!@#$%^&*()_+-={\':[,]}|;.</>?",\n        "hex": "\\u0123\\u4567\\u89AB\\uCDEF\\uabcd\\uef4A",\n        "true": true,\n        "false": false,\n        "null": null,\n        "array":[  ],\n        "object":{  },\n        "address": "50 St. James Street",\n        "url": "http://www.JSON.org/",\n        "comment": "// /* <!-- --",\n        "# -- --> */": " ",\n        " s p a c e d " :[1,2 , 3\n\n,\n\n4 , 5        ,          6           ,7        ],"compact":[1,2,3,4,5,6,7],\n        "jsontext": "{\\"object with 1 member\\":[\\"array with 1 element\\"]}",\n        "quotes": "&#34; \\u0022 %22 0x22 034 &#x22;",\n        "\\/\\\\\\"\\uCAFE\\uBABE\\uAB98\\uFCDE\\ubcda\\uef4A\\b\\f\\n\\r\\t`1~!@#$%^&*()_+-=[]{}|;:\',./<>?"\n: "A key can be any string"\n    },\n    0.5 ,98.6\n,\n99.44\n,\n\n1066,\n1e1,\n0.1e1,\n1e-1,\n1e00,2e+00,2e-00\n,"rosebud"]\n'
        expected = '[\n  "JSON Test Pattern pass1",\n  { "object with 1 member": ["array with 1 element"] },\n  {},\n  [],\n  -42,\n  true,\n  false,\n  null,\n  {\n    "integer": 1234567890,\n    "real": -9876.54321,\n    "e": 0.123456789e-12,\n    "E": 1.23456789e34,\n    "": 23456789012e66,\n    "zero": 0,\n    "one": 1,\n    "space": " ",\n    "quote": "\\"",\n    "backslash": "\\\\",\n    "controls": "\\b\\f\\n\\r\\t",\n    "slash": "/ & \\/",\n    "alpha": "abcdefghijklmnopqrstuvwyz",\n    "ALPHA": "ABCDEFGHIJKLMNOPQRSTUVWYZ",\n    "digit": "0123456789",\n    "0123456789": "digit",\n    "special": "`1~!@#$%^&*()_+-={\':[,]}|;.</>?",\n    "hex": "\\u0123\\u4567\\u89AB\\uCDEF\\uabcd\\uef4A",\n    "true": true,\n    "false": false,\n    "null": null,\n    "array": [],\n    "object": {},\n    "address": "50 St. James Street",\n    "url": "http://www.JSON.org/",\n    "comment": "// /* <!-- --",\n    "# -- --> */": " ",\n    " s p a c e d ": [\n      1, 2, 3,\n\n      4, 5, 6, 7\n    ],\n    "compact": [1, 2, 3, 4, 5, 6, 7],\n    "jsontext": "{\\"object with 1 member\\":[\\"array with 1 element\\"]}",\n    "quotes": "&#34; \\u0022 %22 0x22 034 &#x22;",\n    "\\/\\\\\\"\\uCAFE\\uBABE\\uAB98\\uFCDE\\ubcda\\uef4A\\b\\f\\n\\r\\t`1~!@#$%^&*()_+-=[]{}|;:\',./<>?": "A key can be any string"\n  },\n  0.5,\n  98.6,\n  99.44,\n\n  1066,\n  1e1,\n  0.1e1,\n  1e-1,\n  1,\n  2,\n  2,\n  "rosebud"\n]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="pass1.json", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0026_pass1_json(self, prettier_binary):
        """Test: pass1.json"""
        input_code = '[\n    "JSON Test Pattern pass1",\n    {"object with 1 member":["array with 1 element"]},\n    {},\n    [],\n    -42,\n    true,\n    false,\n    null,\n    {\n        "integer": 1234567890,\n        "real": -9876.543210,\n        "e": 0.123456789e-12,\n        "E": 1.234567890E+34,\n        "":  23456789012E66,\n        "zero": 0,\n        "one": 1,\n        "space": " ",\n        "quote": "\\"",\n        "backslash": "\\\\",\n        "controls": "\\b\\f\\n\\r\\t",\n        "slash": "/ & \\/",\n        "alpha": "abcdefghijklmnopqrstuvwyz",\n        "ALPHA": "ABCDEFGHIJKLMNOPQRSTUVWYZ",\n        "digit": "0123456789",\n        "0123456789": "digit",\n        "special": "`1~!@#$%^&*()_+-={\':[,]}|;.</>?",\n        "hex": "\\u0123\\u4567\\u89AB\\uCDEF\\uabcd\\uef4A",\n        "true": true,\n        "false": false,\n        "null": null,\n        "array":[  ],\n        "object":{  },\n        "address": "50 St. James Street",\n        "url": "http://www.JSON.org/",\n        "comment": "// /* <!-- --",\n        "# -- --> */": " ",\n        " s p a c e d " :[1,2 , 3\n\n,\n\n4 , 5        ,          6           ,7        ],"compact":[1,2,3,4,5,6,7],\n        "jsontext": "{\\"object with 1 member\\":[\\"array with 1 element\\"]}",\n        "quotes": "&#34; \\u0022 %22 0x22 034 &#x22;",\n        "\\/\\\\\\"\\uCAFE\\uBABE\\uAB98\\uFCDE\\ubcda\\uef4A\\b\\f\\n\\r\\t`1~!@#$%^&*()_+-=[]{}|;:\',./<>?"\n: "A key can be any string"\n    },\n    0.5 ,98.6\n,\n99.44\n,\n\n1066,\n1e1,\n0.1e1,\n1e-1,\n1e00,2e+00,2e-00\n,"rosebud"]\n'
        expected = '[\n  "JSON Test Pattern pass1",\n  {\n    "object with 1 member": [\n      "array with 1 element"\n    ]\n  },\n  {},\n  [],\n  -42,\n  true,\n  false,\n  null,\n  {\n    "integer": 1234567890,\n    "real": -9876.54321,\n    "e": 1.23456789e-13,\n    "E": 1.23456789e+34,\n    "": 2.3456789012e+76,\n    "zero": 0,\n    "one": 1,\n    "space": " ",\n    "quote": "\\"",\n    "backslash": "\\\\",\n    "controls": "\\b\\f\\n\\r\\t",\n    "slash": "/ & /",\n    "alpha": "abcdefghijklmnopqrstuvwyz",\n    "ALPHA": "ABCDEFGHIJKLMNOPQRSTUVWYZ",\n    "digit": "0123456789",\n    "0123456789": "digit",\n    "special": "`1~!@#$%^&*()_+-={\':[,]}|;.</>?",\n    "hex": "ģ䕧覫췯ꯍ\uef4a",\n    "true": true,\n    "false": false,\n    "null": null,\n    "array": [],\n    "object": {},\n    "address": "50 St. James Street",\n    "url": "http://www.JSON.org/",\n    "comment": "// /* <!-- --",\n    "# -- --> */": " ",\n    " s p a c e d ": [\n      1,\n      2,\n      3,\n      4,\n      5,\n      6,\n      7\n    ],\n    "compact": [\n      1,\n      2,\n      3,\n      4,\n      5,\n      6,\n      7\n    ],\n    "jsontext": "{\\"object with 1 member\\":[\\"array with 1 element\\"]}",\n    "quotes": "&#34; \\" %22 0x22 034 &#x22;",\n    "/\\\\\\"쫾몾ꮘﳞ볚\uef4a\\b\\f\\n\\r\\t`1~!@#$%^&*()_+-=[]{}|;:\',./<>?": "A key can be any string"\n  },\n  0.5,\n  98.6,\n  99.44,\n  1066,\n  10,\n  1,\n  0.1,\n  1,\n  2,\n  2,\n  "rosebud"\n]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json-stringify",
            print_width=80, stdin_file_path="pass1.json"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0027_positive_number_json(self, prettier_binary):
        """Test: positive-number.json"""
        input_code = '+123\n'
        expected = '+123\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="positive-number.json", trailingComma="all"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0028_positive_number_json(self, prettier_binary):
        """Test: positive-number.json"""
        input_code = '+123\n'
        expected = '+123\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="positive-number.json", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0029_positive_number_json(self, prettier_binary):
        """Test: positive-number.json"""
        input_code = '+123\n'
        expected = '123\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json-stringify",
            print_width=80, stdin_file_path="positive-number.json"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0030_propertyKey_json(self, prettier_binary):
        """Test: propertyKey.json"""
        input_code = '{\n    a: \'\',\n    null: \'\',\n    true: \'\',\n    "string": "",\n    0: \'\',\n    1e2: \'\',\n    1.0e+2: \'\',\n    .10e+2: \'\',\n    1e-2: \'\',\n    .1e-2: \'\',\n    0.1e+2: \'\',\n    1.0: \'\',\n    1.00000: \'\',\n    .1: \'\',\n    .100000: \'\',\n    0.1: \'\',\n    0.100000: \'\',\n    999999999999999999999999999999: \'\',\n    .000000000000000000000000000001: \'\',\n    0.000000000000000000000000000001: \'\',\n    1e999999999999999999999999999999: \'\',\n    1_2_3: \'\',\n}\n'
        expected = '{\n  "a": "",\n  "null": "",\n  "true": "",\n  "string": "",\n  "0": "",\n  1e2: "",\n  1.0e2: "",\n  0.1e2: "",\n  1e-2: "",\n  0.1e-2: "",\n  0.1e2: "",\n  1.0: "",\n  1.0: "",\n  "0.1": "",\n  "0.1": "",\n  "0.1": "",\n  "0.1": "",\n  999999999999999999999999999999: "",\n  0.000000000000000000000000000001: "",\n  0.000000000000000000000000000001: "",\n  1e999999999999999999999999999999: "",\n  1_2_3: ""\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="propertyKey.json", trailingComma="all"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0031_propertyKey_json(self, prettier_binary):
        """Test: propertyKey.json"""
        input_code = '{\n    a: \'\',\n    null: \'\',\n    true: \'\',\n    "string": "",\n    0: \'\',\n    1e2: \'\',\n    1.0e+2: \'\',\n    .10e+2: \'\',\n    1e-2: \'\',\n    .1e-2: \'\',\n    0.1e+2: \'\',\n    1.0: \'\',\n    1.00000: \'\',\n    .1: \'\',\n    .100000: \'\',\n    0.1: \'\',\n    0.100000: \'\',\n    999999999999999999999999999999: \'\',\n    .000000000000000000000000000001: \'\',\n    0.000000000000000000000000000001: \'\',\n    1e999999999999999999999999999999: \'\',\n    1_2_3: \'\',\n}\n'
        expected = '{\n  "a": "",\n  "null": "",\n  "true": "",\n  "string": "",\n  "0": "",\n  1e2: "",\n  1.0e2: "",\n  0.1e2: "",\n  1e-2: "",\n  0.1e-2: "",\n  0.1e2: "",\n  1.0: "",\n  1.0: "",\n  "0.1": "",\n  "0.1": "",\n  "0.1": "",\n  "0.1": "",\n  999999999999999999999999999999: "",\n  0.000000000000000000000000000001: "",\n  0.000000000000000000000000000001: "",\n  1e999999999999999999999999999999: "",\n  1_2_3: ""\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="propertyKey.json", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0032_propertyKey_json(self, prettier_binary):
        """Test: propertyKey.json"""
        input_code = '{\n    a: \'\',\n    null: \'\',\n    true: \'\',\n    "string": "",\n    0: \'\',\n    1e2: \'\',\n    1.0e+2: \'\',\n    .10e+2: \'\',\n    1e-2: \'\',\n    .1e-2: \'\',\n    0.1e+2: \'\',\n    1.0: \'\',\n    1.00000: \'\',\n    .1: \'\',\n    .100000: \'\',\n    0.1: \'\',\n    0.100000: \'\',\n    999999999999999999999999999999: \'\',\n    .000000000000000000000000000001: \'\',\n    0.000000000000000000000000000001: \'\',\n    1e999999999999999999999999999999: \'\',\n    1_2_3: \'\',\n}\n'
        expected = '{\n  "a": "",\n  "null": "",\n  "true": "",\n  "string": "",\n  "0": "",\n  "100": "",\n  "100": "",\n  "10": "",\n  "0.01": "",\n  "0.001": "",\n  "10": "",\n  "1": "",\n  "1": "",\n  "0.1": "",\n  "0.1": "",\n  "0.1": "",\n  "0.1": "",\n  "1e+30": "",\n  "1e-30": "",\n  "1e-30": "",\n  "Infinity": "",\n  "123": ""\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json-stringify",
            print_width=80, stdin_file_path="propertyKey.json"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0033_single_line_json(self, prettier_binary):
        """Test: single-line.json"""
        input_code = '{"key1":[true,false,null],"key2":{"key3":[1,2,"3",1e10,1e-3]}}\n'
        expected = '{ "key1": [true, false, null], "key2": { "key3": [1, 2, "3", 1e10, 1e-3] } }\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="single-line.json", trailingComma="all"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0034_single_line_json(self, prettier_binary):
        """Test: single-line.json"""
        input_code = '{"key1":[true,false,null],"key2":{"key3":[1,2,"3",1e10,1e-3]}}\n'
        expected = '{ "key1": [true, false, null], "key2": { "key3": [1, 2, "3", 1e10, 1e-3] } }\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="single-line.json", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0035_single_line_json(self, prettier_binary):
        """Test: single-line.json"""
        input_code = '{"key1":[true,false,null],"key2":{"key3":[1,2,"3",1e10,1e-3]}}\n'
        expected = '{\n  "key1": [\n    true,\n    false,\n    null\n  ],\n  "key2": {\n    "key3": [\n      1,\n      2,\n      "3",\n      10000000000,\n      0.001\n    ]\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json-stringify",
            print_width=80, stdin_file_path="single-line.json"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0036_single_quote_json(self, prettier_binary):
        """Test: single-quote.json"""
        input_code = "'hello'\n"
        expected = '"hello"\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="single-quote.json", trailingComma="all"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0037_single_quote_json(self, prettier_binary):
        """Test: single-quote.json"""
        input_code = "'hello'\n"
        expected = '"hello"\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="single-quote.json", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0038_single_quote_json(self, prettier_binary):
        """Test: single-quote.json"""
        input_code = "'hello'\n"
        expected = '"hello"\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json-stringify",
            print_width=80, stdin_file_path="single-quote.json"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0039_string_json(self, prettier_binary):
        """Test: string.json"""
        input_code = '"string"\n'
        expected = '"string"\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="string.json", trailingComma="all"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0040_string_json(self, prettier_binary):
        """Test: string.json"""
        input_code = '"string"\n'
        expected = '"string"\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="string.json", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0041_string_json(self, prettier_binary):
        """Test: string.json"""
        input_code = '"string"\n'
        expected = '"string"\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json-stringify",
            print_width=80, stdin_file_path="string.json"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestJson5_As_Json_With_Trailing_Commas:
    """Tests for json5-as-json-with-trailing-commas formatting."""

    def test_0000_nested_quotes_json(self, prettier_binary):
        """Test: nested-quotes.json"""
        input_code = '{"allOn": "Single", "Line": "example",\n"noSpace":true,\n  "quote": {\n    \'singleQuote\': \'exa"mple\',\n                  "indented": true,\n  },\n  "phoneNumbers": [\n    {"type\'": "home",\n      "number\\"": "212 555-1234"},\n    {"type": "office",\n      "trailing": "commas by accident"},\n  ],\n}\n'
        expected = '{\n  "allOn": "Single",\n  "Line": "example",\n  "noSpace": true,\n  "quote": {\n    "singleQuote": "exa\\"mple",\n    "indented": true,\n  },\n  "phoneNumbers": [\n    { "type\'": "home", "number\\"": "212 555-1234" },\n    { "type": "office", "trailing": "commas by accident" },\n  ],\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json5",
            print_width=80, stdin_file_path="nested-quotes.json", quoteProps="preserve"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestJsonc_Quote_Props:
    """Tests for jsonc_quote-props formatting."""

    def test_0000_test_jsonc(self, prettier_binary):
        """Test: test.jsonc"""
        input_code = '[\n  "Object keys should always quoted!",\n  {"key":""},\n  {"key":"","key-can-not-unquote":""},\n  {key:""},\n]\n'
        expected = '[\n  "Object keys should always quoted!",\n  {"key":""},\n  {"key":"","key-can-not-unquote":""},\n  {key:""},\n]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="jsonc",
            print_width=80, stdin_file_path="test.jsonc", quoteProps="as-needed"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_test_jsonc(self, prettier_binary):
        """Test: test.jsonc"""
        input_code = '[\n  "Object keys should always quoted!",\n  {"key":""},\n  {"key":"","key-can-not-unquote":""},\n  {key:""},\n]\n'
        expected = '[\n  "Object keys should always quoted!",\n  {"key":""},\n  {"key":"","key-can-not-unquote":""},\n  {key:""},\n]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="jsonc",
            print_width=80, stdin_file_path="test.jsonc", quoteProps="preserve"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestJsonc_Single_Quote:
    """Tests for jsonc_single-quote formatting."""

    def test_0000_test_jsonc(self, prettier_binary):
        """Test: test.jsonc"""
        input_code = '[\n  "Should always use double quote",\n  \'Even it is single quoted originally\',\n  \'Or contains double quotes """""""""""\',\n  {"object-key-should-also-double-quoted":""},\n]\n'
        expected = '[\n  "Should always use double quote",\n  \'Even it is single quoted originally\',\n  \'Or contains double quotes """""""""""\',\n  {"object-key-should-also-double-quoted":""},\n]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="jsonc",
            print_width=80, stdin_file_path="test.jsonc", singleQuote=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestJsonc_Trialing_Comma:
    """Tests for jsonc_trialing-comma formatting."""

    def test_0000_test_jsonc(self, prettier_binary):
        """Test: test.jsonc"""
        input_code = '[\n  ["omit-if-short"],\n  ["long","long","long","long","long","long","enough","to","break","into","multiple","lines"],\n  {"short":"object"},\n  {"long":"","enough":"","to":"","break":"","into":"","multiple":"","lines":""}\n]\n'
        expected = '[\n  ["omit-if-short"],\n  ["long","long","long","long","long","long","enough","to","break","into","multiple","lines"],\n  {"short":"object"},\n  {"long":"","enough":"","to":"","break":"","into":"","multiple":"","lines":""}\n]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="jsonc",
            print_width=80, stdin_file_path="test.jsonc", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestRange:
    """Tests for range formatting."""

    def test_0000_cross_array2_json(self, prettier_binary):
        """Test: cross-array2.json"""
        input_code = '{\na: [\n1,\n 2,  3,4,5,6,   [1, 2,      3, 4],   7,\n8\n],\nc: [1,     2]\n}\n'
        expected = '{\na: [1, 2, 3, 4, 5, 6, [1, 2, 3, 4], 7, 8],\nc: [1,     2]\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="json",
            print_width=80, stdin_file_path="cross-array2.json", rangeEnd=36, rangeStart=11
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestRange_Json_Stringify:
    """Tests for range_json-stringify formatting."""

    def test_0000_template_literal_json(self, prettier_binary):
        """Test: template-literal.json"""
        input_code = "[\n{a:`aaa`,n:\n''},\n{a:`a`,n:\n''}\n]\n"
        expected = '[\n  {\n    "a": "aaa",\n    "n": ""\n  },\n  {\n    "a": "a",\n    "n": ""\n  }\n]'

        result = prettier_binary.format_code(
            input_code,
            parser="json-stringify",
            print_width=80, stdin_file_path="template-literal.json", rangeEnd=8, rangeStart=7
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestRange_Jsonc:
    """Tests for range_jsonc formatting."""

    def test_0000_inside_array_jsonc(self, prettier_binary):
        """Test: inside-array.jsonc"""
        input_code = '{\na: [\n1,\n 2,  3,4,5,6,      7,\n8\n],\nb: [1, 2,      3, 4]\n}\n'
        expected = '{\na: [1, 2, 3, 4, 5, 6, 7, 8],\nb: [1, 2,      3, 4]\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="jsonc",
            print_width=80, stdin_file_path="inside-array.jsonc", rangeEnd=30, rangeStart=11
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


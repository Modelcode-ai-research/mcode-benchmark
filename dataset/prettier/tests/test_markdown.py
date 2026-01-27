"""
Integration tests for Prettier markdown formatting.

Auto-generated from Prettier snapshot tests.
Total: 50 tests
"""

import subprocess
import pytest


class TestAuto_Link:
    """Tests for auto-link formatting."""

    def test_0000_snippet_http_www_example_com_80_a(self, prettier_binary):
        """Test: snippet: * http://www.example.com:80/*a*/ *"""
        input_code = '* http://www.example.com:80/*a*/ *'
        expected = '- http://www.example.com:80/*a*/ \\*\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="snippet: * http://www.example.com:80/*a*/ *"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_snippet_http_www_example_com_80_a_b(self, prettier_binary):
        """Test: snippet: * http://www.example.com:80/_a*b *"""
        input_code = '* http://www.example.com:80/_a*b *'
        expected = '- http://www.example.com:80/_a*b \\*\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="snippet: * http://www.example.com:80/_a*b *"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_snippet_http_www_example_com_80_a(self, prettier_binary):
        """Test: snippet: * http://www.example.com:80/_a__ _"""
        input_code = '* http://www.example.com:80/_a__ _'
        expected = '- http://www.example.com:80/_a__ \\_\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="snippet: * http://www.example.com:80/_a__ _"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_snippet_http_www_example_com_80_a(self, prettier_binary):
        """Test: snippet: *http://www.example.com:80/*a*/_"""
        input_code = '*http://www.example.com:80/*a*/_'
        expected = '*http://www.example.com:80/*a\\*/\\_\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="snippet: *http://www.example.com:80/*a*/_"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_snippet_http_www_example_com_80_a(self, prettier_binary):
        """Test: snippet: *http://www.example.com:80/_a_* *"""
        input_code = '*http://www.example.com:80/_a_* *'
        expected = '*http://www.example.com:80/_a_* \\*\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="snippet: *http://www.example.com:80/_a_* *"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0005_snippet_http_www_example_com_80_a_b(self, prettier_binary):
        """Test: snippet: *http://www.example.com:80/_a_b_"""
        input_code = '*http://www.example.com:80/_a_b_'
        expected = '\\*http://www.example.com:80/_a_b_\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="snippet: *http://www.example.com:80/_a_b_"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0006_snippet_http_www_example_com_80_a(self, prettier_binary):
        """Test: snippet: _ http://www.example.com:80/_a *"""
        input_code = '_ http://www.example.com:80/_a *'
        expected = '\\_ http://www.example.com:80/_a \\*\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="snippet: _ http://www.example.com:80/_a *"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0007_snippet_http_www_example_com_80_a(self, prettier_binary):
        """Test: snippet: _ http://www.example.com:80/_a_/* *"""
        input_code = '_ http://www.example.com:80/_a_/* *'
        expected = '_ http://www.example.com:80/_a_/\\* \\*\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="snippet: _ http://www.example.com:80/_a_/* *"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0008_snippet_http_www_example_com_80_a(self, prettier_binary):
        """Test: snippet: _http://www.example.com:80/*a** _"""
        input_code = '_http://www.example.com:80/*a** _'
        expected = '_http://www.example.com:80/*a** _\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="snippet: _http://www.example.com:80/*a** _"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0009_snippet_http_www_example_com_80_a(self, prettier_binary):
        """Test: snippet: _http://www.example.com:80/_a*/ _"""
        input_code = '_http://www.example.com:80/_a*/ _'
        expected = '_http://www.example.com:80/_a*/ _\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="snippet: _http://www.example.com:80/_a*/ _"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0010_snippet_http_www_example_com_80_a(self, prettier_binary):
        """Test: snippet: _http://www.example.com:80/_a_/_"""
        input_code = '_http://www.example.com:80/_a_/_'
        expected = '_http://www.example.com:80/_a_/\\_\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="snippet: _http://www.example.com:80/_a_/_"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0011_snippet_http_www_example_com_80_a(self, prettier_binary):
        """Test: snippet: http://www.example.com:80/_a_/*"""
        input_code = 'http://www.example.com:80/_a_/*'
        expected = 'http://www.example.com:80/_a_/*\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="snippet: http://www.example.com:80/_a_/*"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestCode:
    """Tests for code formatting."""

    def test_0000_mdn_background_9_md(self, prettier_binary):
        """Test: mdn-background-9.md"""
        input_code = '\n```css\n\n\ndiv {\n  background: conic-gradient(\n      #fff      0.25turn,\n  #000 0.25turn 0.5turn,\n      #fff 0.5turn 0.75turn,\n        #000 0.75turn\n    ) top left      / 25% 25% repeat;\n  border: 1px solid;\n}\n```\n'
        expected = '```css\ndiv {\n  background: conic-gradient(\n      #fff 0.25turn,\n      #000 0.25turn 0.5turn,\n      #fff 0.5turn 0.75turn,\n      #000 0.75turn\n    )\n    top left / 25% 25% repeat;\n  border: 1px solid;\n}\n```\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="mdn-background-9.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestDefinition:
    """Tests for definition formatting."""

    def test_0000_simple_md(self, prettier_binary):
        """Test: simple.md"""
        input_code = '[alpha]: http://example.com\n'
        expected = '[alpha]: http://example.com\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="simple.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestInlinecode:
    """Tests for inlineCode formatting."""

    def test_0000_inline_code_multiple_spaces_md(self, prettier_binary):
        """Test: inline-code-multiple-spaces.md"""
        input_code = '`   three   spaces   everywhere   `\n\n`   three   spaces\n  everywhere   `\n\n`   three   spaces \n everywhere   `\n'
        expected = '`   three   spaces   everywhere   `\n\n`   three   spaces\n  everywhere   `\n\n`   three   spaces \n everywhere   `\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="inline-code-multiple-spaces.md", proseWrap="preserve"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestLink:
    """Tests for link formatting."""

    def test_0000_title_md(self, prettier_binary):
        """Test: title.md"""
        input_code = '[hello](#world "title")\n[hello](#world \'title\')\n[hello](#world (title))\n\n[a](https://example.com "\\"")\n[a](https://example.com \'\\"\')\n[a](https://example.com (\\"))\n\n[a](https://example.com "\\\'")\n[a](https://example.com \'\\\'\')\n[a](https://example.com (\\\'))\n\n[a](https://example.com "\\\'")\n[a](https://example.com \'\\)\')\n[a](https://example.com (\\)))\n\n[a](https://example.com "\\\\\\"")\n[a](https://example.com \'\\\\\\\'\')\n[a](https://example.com (\\\\\\)))\n\n[a](https://example.com "\\\\\'")\n[a](https://example.com \'\\\\"\')\n[a](https://example.com (\\\\"))\n\n<!-- magical incantations -->\n\n[a](https://example.com "\\"\')")\n[a](https://example.com \'"\\\')\')\n[a](https://example.com ("\'\\)))\n'
        expected = '[hello](#world "title") [hello](#world "title") [hello](#world "title")\n\n[a](https://example.com \'"\') [a](https://example.com \'"\')\n[a](https://example.com \'"\')\n\n[a](https://example.com "\'") [a](https://example.com "\'")\n[a](https://example.com "\'")\n\n[a](https://example.com "\'") [a](https://example.com ")")\n[a](https://example.com ")")\n\n[a](https://example.com \'"\') [a](https://example.com "\'")\n[a](https://example.com ")")\n\n[a](https://example.com "\'") [a](https://example.com \'"\')\n[a](https://example.com \'"\')\n\n<!-- magical incantations -->\n\n[a](https://example.com "\\"\')") [a](https://example.com "\\"\')")\n[a](https://example.com "\\"\')")\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="title.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestLinkreference:
    """Tests for linkReference formatting."""

    def test_0000_collapsed_md(self, prettier_binary):
        """Test: collapsed.md"""
        input_code = '[hello][]\n'
        expected = '[hello][]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="collapsed.md", proseWrap="never"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestLiquid:
    """Tests for liquid formatting."""

    def test_0000_unbalanced_template_open_only_md(self, prettier_binary):
        """Test: unbalanced-template-open-only.md"""
        input_code = "\n\nThis brace {% doesn't   close  so these words    should not be   considered as *liquid node*\n"
        expected = "This brace {% doesn't close so these words should not be considered as _liquid\nnode_\n"

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="unbalanced-template-open-only.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestList:
    """Tests for list formatting."""

    def test_0000_checkbox_md(self, prettier_binary):
        """Test: checkbox.md"""
        input_code = '- [ ] this is a long long long long long long long long long long long long long long paragraph.\n- [x] this is a long long long long long long long long long long long long long long paragraph.\n'
        expected = '- [ ] this is a long long long long long long long long long long long long long\n      long paragraph.\n- [x] this is a long long long long long long long long long long long long long\n      long paragraph.\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="checkbox.md", proseWrap="always", tabWidth=0
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_issue_7846_md(self, prettier_binary):
        """Test: issue-7846.md"""
        input_code = '- a a  \n   b b  \n    c c  \n   d d  \n  e e\n\n1.  a a a  \n   b b b  \n  c c c  \n   d d d  \n    e e e'
        expected = '- a a  \n   b b  \n   c c  \n   d d  \n  e e\n\n1.  a a a  \n     b b b  \n    c c c  \n     d d d  \n     e e e\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="issue-7846.md", proseWrap="always", tabWidth=4
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_nested_md(self, prettier_binary):
        """Test: nested.md"""
        input_code = '- Level 1\n  - Level 2\n    - Level 3\n'
        expected = '- Level 1\n     - Level 2\n          - Level 3\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="nested.md", proseWrap="always", tabWidth=999
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_start_md(self, prettier_binary):
        """Test: start.md"""
        input_code = '5. abc\n6. def\n7. ghi\n\n---\n\n0. abc\n0. def\n0. ghi\n\n---\n\n1. abc\n1. def\n1. ghi\n\n---\n\n2. abc\n2. def\n2. ghi\n\n---\n\n0. abc\n1. def\n2. ghi\n\n---\n\n0. abc\n1. def\n1. ghi\n\n---\n\n1. abc\n2. def\n3. ghi\n\n---\n\n2. abc\n3. def\n4. ghi\n\n---\n\n999. abc\n145. def\n69. ghi\n\n---\n\n0. abc\n\n---\n\n1. abc\n\n---\n\n2. abc\n\n---\n\n999. abc\n\n---\n\n0. abc\n1. def\n\n---\n\n1. abc\n2. def\n\n---\n\n\n1. abc\n1. def\n\n---\n\n2. abc\n3. def\n\n---\n\n999. abc\n1. def\n\n---\n\n999. abc\n2. def\n'
        expected = '5. abc\n6. def\n7. ghi\n\n---\n\n0. abc\n1. def\n2. ghi\n\n---\n\n1. abc\n1. def\n1. ghi\n\n---\n\n2. abc\n3. def\n4. ghi\n\n---\n\n0. abc\n1. def\n2. ghi\n\n---\n\n0. abc\n1. def\n1. ghi\n\n---\n\n1. abc\n2. def\n3. ghi\n\n---\n\n2. abc\n3. def\n4. ghi\n\n---\n\n999. abc\n1000. def\n1001. ghi\n\n---\n\n0. abc\n\n---\n\n1. abc\n\n---\n\n2. abc\n\n---\n\n999. abc\n\n---\n\n0. abc\n1. def\n\n---\n\n1. abc\n2. def\n\n---\n\n1. abc\n1. def\n\n---\n\n2. abc\n3. def\n\n---\n\n999. abc\n1. def\n\n---\n\n999. abc\n1000. def\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="start.md", proseWrap="always", tabWidth=4
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestMultiparser_Js:
    """Tests for multiparser-js formatting."""

    def test_0000_test_9734_md(self, prettier_binary):
        """Test: 9734.md"""
        input_code = 'Markdown\n\n```js\n"test"\n```\n\n```js\n\'test\'\n```\n\n```js\n`test`\n```\n\n```js\nfalse\n```\n\n```js\ntrue\n```\n\n```js\nnull\n```\n\n```js\n[]\n```\n\n```js\n{}\n```\n\n```js\n5\n```\n\n```js\nInfinity\n```\n\n```js\nNaN\n```\n\n```js\nundefined\n```\n'
        expected = 'Markdown\n\n```js\n"test";\n```\n\n```js\n"test";\n```\n\n```js\n`test`;\n```\n\n```js\nfalse;\n```\n\n```js\ntrue;\n```\n\n```js\nnull;\n```\n\n```js\n[];\n```\n\n```js\n{\n}\n```\n\n```js\n5;\n```\n\n```js\nInfinity;\n```\n\n```js\nNaN;\n```\n\n```js\nundefined;\n```\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="9734.md", trailingComma="all"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestParagraph:
    """Tests for paragraph formatting."""

    def test_0000_special_prefix_md(self, prettier_binary):
        """Test: special-prefix.md"""
        input_code = 'abc abc abc abc abc abc abc abc abc abc abc abc abc abc abc abc abc abc abc abc - abc abc abc \n\n## Supported Rules\n\n- [no-disabled-tests](/packages/eslint-plugin-jest/docs/rules/no-disabled-tests.md) - disallow disabled tests.\n- [no-focused-tests](/packages/eslint-plugin-jest/docs/rules/no-focused-tests.md) - disallow focused tests.\n- [no-identical-title](/packages/eslint-plugin-jest/docs/rules/no-identical-title.md) - disallow identical titles.\n- [valid-expect](/packages/eslint-plugin-jest/docs/rules/valid-expect.md) - ensure expect is called correctly.\n\n## Supported Rules\n\n* [no-disabled-tests](/packages/eslint-plugin-jest/docs/rules/no-disabled-tests.md)\n  - disallow disabled tests.\n* [no-focused-tests](/packages/eslint-plugin-jest/docs/rules/no-focused-tests.md)\n  - disallow focused tests.\n* [no-identical-title](/packages/eslint-plugin-jest/docs/rules/no-identical-title.md)\n  - disallow identical titles.\n* [valid-expect](/packages/eslint-plugin-jest/docs/rules/valid-expect.md) -\n  ensure expect is called correctly.\n\nShe grew up in an isolated village in the 19th century and met her father aged 29. Oh no, why are we in a numbered list now?\n'
        expected = 'abc abc abc abc abc abc abc abc abc abc abc abc abc abc abc abc abc abc abc\nabc - abc abc abc\n\n## Supported Rules\n\n- [no-disabled-tests](/packages/eslint-plugin-jest/docs/rules/no-disabled-tests.md) -\n  disallow disabled tests.\n- [no-focused-tests](/packages/eslint-plugin-jest/docs/rules/no-focused-tests.md) -\n  disallow focused tests.\n- [no-identical-title](/packages/eslint-plugin-jest/docs/rules/no-identical-title.md) -\n  disallow identical titles.\n- [valid-expect](/packages/eslint-plugin-jest/docs/rules/valid-expect.md) -\n  ensure expect is called correctly.\n\n## Supported Rules\n\n- [no-disabled-tests](/packages/eslint-plugin-jest/docs/rules/no-disabled-tests.md)\n  - disallow disabled tests.\n- [no-focused-tests](/packages/eslint-plugin-jest/docs/rules/no-focused-tests.md)\n  - disallow focused tests.\n- [no-identical-title](/packages/eslint-plugin-jest/docs/rules/no-identical-title.md)\n  - disallow identical titles.\n- [valid-expect](/packages/eslint-plugin-jest/docs/rules/valid-expect.md) -\n  ensure expect is called correctly.\n\nShe grew up in an isolated village in the 19th century and met her father\naged 29. Oh no, why are we in a numbered list now?\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="special-prefix.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestSpec:
    """Tests for spec formatting."""

    def test_0000_example_7_md(self, prettier_binary):
        """Test: example-7.md"""
        input_code = '-\t\tfoo\n'
        expected = '-     foo\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-7.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_example_33_md(self, prettier_binary):
        """Test: example-33.md"""
        input_code = '#\tfoo\n'
        expected = '# foo\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-33.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_example_58_md(self, prettier_binary):
        """Test: example-58.md"""
        input_code = 'Foo\\\n----\n'
        expected = '## Foo\\\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-58.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_example_83_md(self, prettier_binary):
        """Test: example-83.md"""
        input_code = '# Heading\n    foo\nHeading\n------\n    foo\n----\n'
        expected = '# Heading\n\n    foo\n\n## Heading\n\n    foo\n\n---\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-83.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_example_108_md(self, prettier_binary):
        """Test: example-108.md"""
        input_code = 'foo\n---\n~~~\nbar\n~~~\n# baz\n'
        expected = '## foo\n\n```\nbar\n```\n\n# baz\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-108.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0005_example_133_md(self, prettier_binary):
        """Test: example-133.md"""
        input_code = '<del>*foo*</del>\n'
        expected = '<del>_foo_</del>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-133.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0006_example_158_md(self, prettier_binary):
        """Test: example-158.md"""
        input_code = "[Foo*bar\\]]:my_(url) 'title (with parens)'\n\n[Foo*bar\\]]\n"
        expected = '[Foo*bar\\]]: my_(url) "title (with parens)"\n\n[Foo*bar\\]]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-158.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0007_example_184_md(self, prettier_binary):
        """Test: example-184.md"""
        input_code = '   aaa\nbbb\n'
        expected = 'aaa bbb\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-184.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0008_example_209_md(self, prettier_binary):
        """Test: example-209.md"""
        input_code = '> bar\n>\nbaz\n'
        expected = '> bar\n>\n> baz\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-209.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0009_example_234_md(self, prettier_binary):
        """Test: example-234.md"""
        input_code = '1.     indented code\n\n   paragraph\n\n       more code\n'
        expected = '1.      indented code\n\n    paragraph\n\n        more code\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-234.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0010_example_260_md(self, prettier_binary):
        """Test: example-260.md"""
        input_code = '- foo\n- bar\n+ baz\n'
        expected = '- foo\n- bar\n\n* baz\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-260.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0011_example_287_md(self, prettier_binary):
        """Test: example-287.md"""
        input_code = '\\*not emphasized*\n\\<br/> not a tag\n\\[not a link](/foo)\n\\`not code`\n1\\. not a list\n\\* not a list\n\\# not a heading\n\\[foo]: /url "not a reference"\n'
        expected = '\\*not emphasized\\* \\<br/> not a tag \\[not a link](/foo) \\`not code` 1\\. not a\nlist \\* not a list \\# not a heading \\[foo]: /url "not a reference"\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-287.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0012_example_312_md(self, prettier_binary):
        """Test: example-312.md"""
        input_code = '` `` `\n'
        expected = '` `` `\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-312.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0013_example_338_md(self, prettier_binary):
        """Test: example-338.md"""
        input_code = 'foo-_(bar)_\n'
        expected = 'foo-_(bar)_\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-338.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0014_example_363_md(self, prettier_binary):
        """Test: example-363.md"""
        input_code = '__foo, __bar__, baz__\n'
        expected = '**foo, **bar**, baz**\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-363.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0015_example_388_md(self, prettier_binary):
        """Test: example-388.md"""
        input_code = '*foo**bar***\n'
        expected = '\\*foo**bar\\***\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-388.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0016_example_415_md(self, prettier_binary):
        """Test: example-415.md"""
        input_code = '***foo**\n'
        expected = '**\\*foo**\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-415.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0017_example_441_md(self, prettier_binary):
        """Test: example-441.md"""
        input_code = '**foo*bar**\n'
        expected = '**foo\\*bar**\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-441.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0018_example_466_md(self, prettier_binary):
        """Test: example-466.md"""
        input_code = '[link](<foo(and(bar))>)\n'
        expected = '[link](<foo(and(bar))>)\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-466.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0019_example_491_md(self, prettier_binary):
        """Test: example-491.md"""
        input_code = '[foo`](/uri)`\n'
        expected = '[foo`](/uri)`\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-491.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0020_example_516_md(self, prettier_binary):
        """Test: example-516.md"""
        input_code = '[bar\\\\]: /uri\n\n[bar\\\\]\n'
        expected = '[bar\\\\]: /uri\n\n[bar\\\\]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-516.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0021_example_541_md(self, prettier_binary):
        """Test: example-541.md"""
        input_code = '![foo](train.jpg)\n'
        expected = '![foo](train.jpg)\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-541.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0022_example_566_md(self, prettier_binary):
        """Test: example-566.md"""
        input_code = '<http://example.com/\\[\\>\n'
        expected = '<http://example.com/\\[\\>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-566.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0023_example_591_md(self, prettier_binary):
        """Test: example-591.md"""
        input_code = 'foo <?php echo $a; ?>\n'
        expected = 'foo <?php echo $a; ?>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-591.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0024_example_616_md(self, prettier_binary):
        """Test: example-616.md"""
        input_code = 'Multiple     spaces\n'
        expected = 'Multiple spaces\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="example-616.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestStrong:
    """Tests for strong formatting."""

    def test_0000_asterisk_md(self, prettier_binary):
        """Test: asterisk.md"""
        input_code = '**123**\n'
        expected = '**123**\n'

        result = prettier_binary.format_code(
            input_code,
            parser="markdown",
            print_width=80, stdin_file_path="asterisk.md", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


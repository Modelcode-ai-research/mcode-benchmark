"""
Integration tests for Prettier html formatting.

Auto-generated from Prettier snapshot tests.
Total: 50 tests
"""

import subprocess
import pytest


class TestAttributes:
    """Tests for attributes formatting."""

    def test_0000_case_sensitive_html(self, prettier_binary):
        """Test: case-sensitive.html"""
        input_code = '<div CaseSensitive></div>\n'
        expected = '<div CaseSensitive></div>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="case-sensitive.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_class_leading_dashes_html(self, prettier_binary):
        """Test: class-leading-dashes.html"""
        input_code = '<my-tag class="__prefix1__foo __prefix1__bar __prefix2__foo prefix2 prefix2--something --prefix2--something-else"></my-tag>\n\n<my-tag class="--prefix1--foo --prefix1--bar --prefix2--foo prefix2 prefix2__something __prefix2__something_else"></my-tag>\n'
        expected = '<my-tag\n  class="__prefix1__foo __prefix1__bar __prefix2__foo prefix2 prefix2--something --prefix2--something-else"\n></my-tag>\n\n<my-tag\n  class="--prefix1--foo --prefix1--bar --prefix2--foo prefix2 prefix2__something __prefix2__something_else"\n></my-tag>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="class-leading-dashes.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_dobule_quotes_html(self, prettier_binary):
        """Test: dobule-quotes.html"""
        input_code = '<img src="test.png" alt="John \'ShotGun\' Nelson">\n'
        expected = '<img src="test.png" alt="John \'ShotGun\' Nelson" />\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="dobule-quotes.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_smart_quotes_html(self, prettier_binary):
        """Test: smart-quotes.html"""
        input_code = '<div \n    smart-quotes=\'123 " 456\'\n    smart-quotes="123 \' 456"\n    smart-quotes=\'123 &apos;&quot; 456\'\n></div>\n'
        expected = '<div\n  smart-quotes=\'123 " 456\'\n  smart-quotes="123 \' 456"\n  smart-quotes="123 \'&quot; 456"\n></div>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="smart-quotes.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestAttributes_Iframe_Allow_Attribute_Small_Print_Width:
    """Tests for attributes_iframe-allow-attribute_small-print-width formatting."""

    def test_0000_allow_attribute_html(self, prettier_binary):
        """Test: allow-attribute.html"""
        input_code = '<iframe allow="camera \'self\'; microphone \'self\'"></iframe>\n<iframe allow="camera ; microphone"></iframe>\n<iframe allow=""></iframe>\n<iframe allow=";"></iframe>\n'
        expected = '<iframe\n  allow="\n    camera \'self\';\n    microphone \'self\';\n  "\n></iframe>\n<iframe\n  allow="\n    camera;\n    microphone;\n  "\n></iframe>\n<iframe\n  allow=""\n></iframe>\n<iframe\n  allow=""\n></iframe>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=1, stdin_file_path="allow-attribute.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestBasics:
    """Tests for basics formatting."""

    def test_0000_empty_html(self, prettier_binary):
        """Test: empty.html"""
        input_code = ''
        expected = ''

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="empty.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_html_comments_html(self, prettier_binary):
        """Test: html-comments.html"""
        input_code = '<!-- htmlhint attr-lowercase: false -->\n<html>\n  <body>\n    <a href="#">Anchor</a>\n    <div hidden class="foo" id=bar></div>\n  </body>\n</html>\n'
        expected = '<!-- htmlhint attr-lowercase: false -->\n<html>\n  <body>\n    <a href="#">Anchor</a>\n    <div hidden class="foo" id="bar"></div>\n  </body>\n</html>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="html-comments.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_issue_9368_3_html(self, prettier_binary):
        """Test: issue-9368-3.html"""
        input_code = 'a track<strong>pad</strong>, or a <strong>gyro</strong>scope.\n'
        expected = 'a track<strong>pad</strong>, or a <strong>gyro</strong>scope.\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="issue-9368-3.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_with_colon_html(self, prettier_binary):
        """Test: with-colon.html"""
        input_code = "<!-- unknown tag with colon -->\n<div>\n<foo:bar>\n<div> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block </div>\n<div> block </div><DIV> BLOCK </DIV> <div> block </div><div> block </div><div> block </div>\n<pre> pre pr\ne</pre>\n<textarea> pre-wrap pr\ne-wrap </textarea>\n<span> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline </span>\n<span> inline </span><span> inline </span> <span> inline </span><span> inline </span>\n<html:div> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block </html:div>\n<html:DIV> block </html:DIV><HTML:DIV> BLOCK </HTML:DIV> <html:div> block </html:div><html:div> block </html:div><html:div> block </html:div>\n<html:pre> pre pr\ne</html:pre>\n<html:textarea> pre-wrap pr\ne-wrap </html:textarea>\n<html:span> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline </html:span>\n<html:span> inline </html:span><html:span> inline </html:span> <html:span> inline </html:span><html:span> inline </html:span></foo:bar>\n</div>\n\n<!-- block tag with colon -->\n<div>\n<foo:div>\n<div> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block </div>\n<div> block </div><DIV> BLOCK </DIV> <div> block </div><div> block </div><div> block </div>\n<pre> pre pr\ne</pre>\n<textarea> pre-wrap pr\ne-wrap </textarea>\n<span> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline </span>\n<span> inline </span><span> inline </span> <span> inline </span><span> inline </span>\n<html:div> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block </html:div>\n<html:DIV> block </html:DIV><HTML:DIV> BLOCK </HTML:DIV> <html:div> block </html:div><html:div> block </html:div><html:div> block </html:div>\n<html:pre> pre pr\ne</html:pre>\n<html:textarea> pre-wrap pr\ne-wrap </html:textarea>\n<html:span> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline </html:span>\n<html:span> inline </html:span><html:span> inline </html:span> <html:span> inline </html:span><html:span> inline </html:span></foo:div>\n</div>\n\n<!-- inline tag with colon -->\n<div>\n<foo:span>\n<div> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block </div>\n<div> block </div><DIV> BLOCK </DIV> <div> block </div><div> block </div><div> block </div>\n<pre> pre pr\ne</pre>\n<textarea> pre-wrap pr\ne-wrap </textarea>\n<span> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline </span>\n<span> inline </span><span> inline </span> <span> inline </span><span> inline </span>\n<html:div> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block </html:div>\n<html:DIV> block </html:DIV><HTML:DIV> BLOCK </HTML:DIV> <html:div> block </html:div><html:div> block </html:div><html:div> block </html:div>\n<html:pre> pre pr\ne</html:pre>\n<html:textarea> pre-wrap pr\ne-wrap </html:textarea>\n<html:span> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline </html:span>\n<html:span> inline </html:span><html:span> inline </html:span> <html:span> inline </html:span><html:span> inline </html:span></foo:span>\n</div>\n\n<!-- unknown -->\n<div>\n<foo-bar>\n<div> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block </div>\n<div> block </div><DIV> BLOCK </DIV> <div> block </div><div> block </div><div> block </div>\n<pre> pre pr\ne</pre>\n<textarea> pre-wrap pr\ne-wrap </textarea>\n<span> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline </span>\n<span> inline </span><span> inline </span> <span> inline </span><span> inline </span>\n<html:div> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block </html:div>\n<html:DIV> block </html:DIV><HTML:DIV> BLOCK </HTML:DIV> <html:div> block </html:div><html:div> block </html:div><html:div> block </html:div>\n<html:pre> pre pr\ne</html:pre>\n<html:textarea> pre-wrap pr\ne-wrap </html:textarea>\n<html:span> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline </html:span>\n<html:span> inline </html:span><html:span> inline </html:span> <html:span> inline </html:span><html:span> inline </html:span></foo-bar>\n</div>\n\n<!-- without colon -->\n<div>\n<div>\n<div> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block </div>\n<div> block </div><DIV> BLOCK </DIV> <div> block </div><div> block </div><div> block </div>\n<pre> pre pr\ne</pre>\n<textarea> pre-wrap pr\ne-wrap </textarea>\n<span> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline </span>\n<span> inline </span><span> inline </span> <span> inline </span><span> inline </span>\n<html:div> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block </html:div>\n<html:DIV> block </html:DIV><HTML:DIV> BLOCK </HTML:DIV> <html:div> block </html:div><html:div> block </html:div><html:div> block </html:div>\n<html:pre> pre pr\ne</html:pre>\n<html:textarea> pre-wrap pr\ne-wrap </html:textarea>\n<html:span> looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline </html:span>\n<html:span> inline </html:span><html:span> inline </html:span> <html:span> inline </html:span><html:span> inline </html:span></div>\n</div>\n\n<!-- #7236 -->\n<with:colon>\n  <div><h1> text  text  text  text  text  text  text  text  text  text  text  text  text  text </h1></div>\n  <script>\n  const func = function() { console.log('Hello, there');}\n  </script>\n  </with:colon>\n\n<!-- script like -->\n<with:colon>\n<style>.a{color:#f00}</style>\n  <SCRIPT>\n  const func = function() { console.log('Hello, there');}\n  </SCRIPT>\n<STYLE>.A{COLOR:#F00}</STYLE>\n<html:script>const func = function() { console.log('Hello, there');}</html:script>\n<html:style>.a{color:#f00}</html:style>\n<svg><style>.a{color:#f00}</style></svg>\n<svg><style>.a{color:#f00}</style></svg>\n</with:colon>\n<html:script>const func = function() { console.log('Hello, there');}</html:script>\n<html:style>.a{color:#f00}</html:style>\n"
        expected = '<!-- unknown tag with colon -->\n<div>\n  <foo:bar>\n    <div>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block\n    </div>\n    <div>block</div>\n    <div>BLOCK</div>\n    <div>block</div>\n    <div>block</div>\n    <div>block</div>\n    <pre>\n pre pr\ne</pre\n    >\n    <textarea>\n pre-wrap pr\ne-wrap </textarea\n    >\n    <span>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline\n    </span>\n    <span> inline </span><span> inline </span> <span> inline </span\n    ><span> inline </span>\n    <html:div>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block\n    </html:div>\n    <html:DIV> block </html:DIV><HTML:DIV> BLOCK </HTML:DIV>\n    <html:div> block </html:div><html:div> block </html:div\n    ><html:div> block </html:div>\n    <html:pre> pre pr e</html:pre>\n    <html:textarea> pre-wrap pr e-wrap </html:textarea>\n    <html:span>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline\n    </html:span>\n    <html:span> inline </html:span><html:span> inline </html:span>\n    <html:span> inline </html:span><html:span> inline </html:span></foo:bar\n  >\n</div>\n\n<!-- block tag with colon -->\n<div>\n  <foo:div>\n    <div>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block\n    </div>\n    <div>block</div>\n    <div>BLOCK</div>\n    <div>block</div>\n    <div>block</div>\n    <div>block</div>\n    <pre>\n pre pr\ne</pre\n    >\n    <textarea>\n pre-wrap pr\ne-wrap </textarea\n    >\n    <span>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline\n    </span>\n    <span> inline </span><span> inline </span> <span> inline </span\n    ><span> inline </span>\n    <html:div>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block\n    </html:div>\n    <html:DIV> block </html:DIV><HTML:DIV> BLOCK </HTML:DIV>\n    <html:div> block </html:div><html:div> block </html:div\n    ><html:div> block </html:div>\n    <html:pre> pre pr e</html:pre>\n    <html:textarea> pre-wrap pr e-wrap </html:textarea>\n    <html:span>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline\n    </html:span>\n    <html:span> inline </html:span><html:span> inline </html:span>\n    <html:span> inline </html:span><html:span> inline </html:span></foo:div\n  >\n</div>\n\n<!-- inline tag with colon -->\n<div>\n  <foo:span>\n    <div>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block\n    </div>\n    <div>block</div>\n    <div>BLOCK</div>\n    <div>block</div>\n    <div>block</div>\n    <div>block</div>\n    <pre>\n pre pr\ne</pre\n    >\n    <textarea>\n pre-wrap pr\ne-wrap </textarea\n    >\n    <span>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline\n    </span>\n    <span> inline </span><span> inline </span> <span> inline </span\n    ><span> inline </span>\n    <html:div>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block\n    </html:div>\n    <html:DIV> block </html:DIV><HTML:DIV> BLOCK </HTML:DIV>\n    <html:div> block </html:div><html:div> block </html:div\n    ><html:div> block </html:div>\n    <html:pre> pre pr e</html:pre>\n    <html:textarea> pre-wrap pr e-wrap </html:textarea>\n    <html:span>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline\n    </html:span>\n    <html:span> inline </html:span><html:span> inline </html:span>\n    <html:span> inline </html:span><html:span> inline </html:span></foo:span\n  >\n</div>\n\n<!-- unknown -->\n<div>\n  <foo-bar>\n    <div>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block\n    </div>\n    <div>block</div>\n    <div>BLOCK</div>\n    <div>block</div>\n    <div>block</div>\n    <div>block</div>\n    <pre>\n pre pr\ne</pre\n    >\n    <textarea>\n pre-wrap pr\ne-wrap </textarea\n    >\n    <span>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline\n    </span>\n    <span> inline </span><span> inline </span> <span> inline </span\n    ><span> inline </span>\n    <html:div>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block\n    </html:div>\n    <html:DIV> block </html:DIV><HTML:DIV> BLOCK </HTML:DIV>\n    <html:div> block </html:div><html:div> block </html:div\n    ><html:div> block </html:div>\n    <html:pre> pre pr e</html:pre>\n    <html:textarea> pre-wrap pr e-wrap </html:textarea>\n    <html:span>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline\n    </html:span>\n    <html:span> inline </html:span><html:span> inline </html:span>\n    <html:span> inline </html:span><html:span> inline </html:span></foo-bar\n  >\n</div>\n\n<!-- without colon -->\n<div>\n  <div>\n    <div>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block\n    </div>\n    <div>block</div>\n    <div>BLOCK</div>\n    <div>block</div>\n    <div>block</div>\n    <div>block</div>\n    <pre>\n pre pr\ne</pre\n    >\n    <textarea>\n pre-wrap pr\ne-wrap </textarea\n    >\n    <span>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline\n    </span>\n    <span> inline </span><span> inline </span> <span> inline </span\n    ><span> inline </span>\n    <html:div>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog block\n    </html:div>\n    <html:DIV> block </html:DIV><HTML:DIV> BLOCK </HTML:DIV>\n    <html:div> block </html:div><html:div> block </html:div\n    ><html:div> block </html:div>\n    <html:pre> pre pr e</html:pre>\n    <html:textarea> pre-wrap pr e-wrap </html:textarea>\n    <html:span>\n      looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooog inline\n    </html:span>\n    <html:span> inline </html:span><html:span> inline </html:span>\n    <html:span> inline </html:span><html:span> inline </html:span>\n  </div>\n</div>\n\n<!-- #7236 -->\n<with:colon>\n  <div>\n    <h1>\n      text text text text text text text text text text text text text text\n    </h1>\n  </div>\n  <script>\n    const func = function () {\n      console.log("Hello, there");\n    };\n  </script>\n</with:colon>\n\n<!-- script like -->\n<with:colon>\n  <style>\n    .a {\n      color: #f00;\n    }\n  </style>\n  <script>\n    const func = function () {\n      console.log("Hello, there");\n    };\n  </script>\n  <style>\n    .A {\n      color: #f00;\n    }\n  </style>\n  <html:script\n    >const func = function() { console.log(\'Hello, there\');}</html:script\n  >\n  <html:style\n    >.a{color:#f00}</html:style\n  >\n  <svg>\n    <style>\n      .a {\n        color: #f00;\n      }\n    </style>\n  </svg>\n  <svg>\n    <style>\n      .a {\n        color: #f00;\n      }\n    </style>\n  </svg>\n</with:colon>\n<html:script\n  >const func = function() { console.log(\'Hello, there\');}</html:script\n>\n<html:style\n  >.a{color:#f00}</html:style\n>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="with-colon.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestComments:
    """Tests for comments formatting."""

    def test_0000_before_text_html(self, prettier_binary):
        """Test: before-text.html"""
        input_code = '<!-- hello -->\n\n123\n'
        expected = '<!-- hello -->\n\n123\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="before-text.html", htmlWhitespaceSensitivity="strict"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_bogus_html(self, prettier_binary):
        """Test: bogus.html"""
        input_code = '<? hello ?>\n<!- world ->\n'
        expected = '<? hello ?>\n<!- world ->\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="bogus.html", htmlWhitespaceSensitivity="ignore"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_bogus_html(self, prettier_binary):
        """Test: bogus.html"""
        input_code = '<? hello ?>\n<!- world ->\n'
        expected = '<? hello ?>\n<!- world ->\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="bogus.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_conditional_html(self, prettier_binary):
        """Test: conditional.html"""
        input_code = '<!DOCTYPE html>\n<html>\n  <body>\n\n    <!--[if IE 5]>This is IE 5<br><![endif]-->\n    <!--[if IE 6]>This is IE 6<br><![endif]-->\n    <!--[if IE 7]>This is IE 7<br><![endif]-->\n    <!--[if IE 8]>This is IE 8<br><![endif]-->\n    <!--[if IE 9]>This is IE 9<br><![endif]-->\n\n  </body>\n</html>\n\n<!DOCTYPE html>\n<!--[if lt IE 9]><html lang="zh-CN"><![endif]-->\n<html lang="zh-CN">\n  <head></head>\n  <body></body>\n</html>\n\n<!DOCTYPE html>\n<!--[if lt IE 9]><html lang="zh-CN"><div><![endif]-->\n<html lang="zh-CN">\n  <head></head>\n  <body></body>\n</html>\n\n<!DOCTYPE html>\n<!--[if lt IE 9]><html lang="zh-CN"><div></div><![endif]-->\n<html lang="zh-CN">\n  <head></head>\n  <body></body>\n</html>\n\n<body width="100%" align="center">\n  <center  >                                        \n    <!--[if (gte mso 9)|(IE)]><table cellpadding="0" cellspacing="0" border="0" width="600" align="center"><tr><td><![endif]-->\n    <div>  </div>\n    <!--[if (gte mso 9)|(IE)]></td></tr></table><![endif]-->\n  </center  >\n</body>\n\n<!DOCTYPE html>\n<!--[if lt IE 9]><html class="legacy-ie"><![endif]-->\n<!--[if gte IE 9]><!--><html><!--<![endif]-->\n  <head></head>\n  <body></body>\n</html>\n\n<!DOCTYPE html>\n<!--[if lt IE 9]><html class="legacy-ie"><![endif]-->\n<!--[if gte IE 9]><!--><html hello><!--<![endif]-->\n  <head></head>\n  <body></body>\n</html>\n\n<!DOCTYPE html>\n<!--[if lt IE 9]><html class="legacy-ie"><head><![endif]-->\n<!--[if gte IE 9]><!--><html><head><!--<![endif]-->\n  </head>\n  <body></body>\n</html>\n\n<!DOCTYPE html>\n<!--[if lt IE 9]><html class="legacy-ie"><![endif]-->\n<!--[if gte IE 9\n]><!--><html><!--<![endif]-->\n  <head></head>\n  <body></body>\n</html>\n'
        expected = '<!doctype html>\n<html>\n  <body>\n    <!--[if IE 5\n      ]>This\n      is\n      IE\n      5<br\n    /><![endif]-->\n    <!--[if IE 6\n      ]>This\n      is\n      IE\n      6<br\n    /><![endif]-->\n    <!--[if IE 7\n      ]>This\n      is\n      IE\n      7<br\n    /><![endif]-->\n    <!--[if IE 8\n      ]>This\n      is\n      IE\n      8<br\n    /><![endif]-->\n    <!--[if IE 9\n      ]>This\n      is\n      IE\n      9<br\n    /><![endif]-->\n  </body>\n</html>\n\n<!doctype html>\n<!--[if lt IE 9]><html lang="zh-CN"><![endif]-->\n<html\n  lang="zh-CN"\n>\n  <head></head>\n  <body></body>\n</html>\n\n<!doctype html>\n<!--[if lt IE 9]><html lang="zh-CN"><div><![endif]-->\n<html\n  lang="zh-CN"\n>\n  <head></head>\n  <body></body>\n</html>\n\n<!doctype html>\n<!--[if lt IE 9]><html lang="zh-CN"><div></div><![endif]-->\n<html\n  lang="zh-CN"\n>\n  <head></head>\n  <body></body>\n</html>\n\n<body\n  width="100%"\n  align="center"\n>\n  <center>\n    <!--[if (gte mso 9)|(IE)]><table cellpadding="0" cellspacing="0" border="0" width="600" align="center"><tr><td><![endif]-->\n    <div></div>\n    <!--[if (gte mso 9)|(IE)]></td></tr></table><![endif]-->\n  </center>\n</body>\n\n<!doctype html>\n<!--[if lt IE 9]><html class="legacy-ie"><![endif]-->\n<!--[if gte IE 9]><!--><html><!--<![endif]-->\n  <head></head>\n  <body></body>\n</html>\n\n<!doctype html>\n<!--[if lt IE 9]><html class="legacy-ie"><![endif]-->\n<!--[if gte IE 9]><!--><html\n  hello\n><!--<![endif]-->\n  <head></head>\n  <body></body>\n</html>\n\n<!doctype html>\n<!--[if lt IE 9]><html class="legacy-ie"><head><![endif]-->\n<!--[if gte IE 9]><!-->\n<html>\n  <head>\n    <!--<![endif]-->\n  </head>\n  <body></body>\n</html>\n\n<!doctype html>\n<!--[if lt IE 9]><html class="legacy-ie"><![endif]-->\n<!--[if gte IE 9]><!--><html><!--<![endif]-->\n  <head></head>\n  <body></body>\n</html>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=1, stdin_file_path="conditional.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_for_debugging_html(self, prettier_binary):
        """Test: for_debugging.html"""
        input_code = '<!DOCTYPE html>\n<html>\n  <body>\n\n<!-- Do not display this at the moment\n<img border="0" src="pic_trulli.jpg" alt="Trulli">\n-->\n\n  <!-- Do not display this at the moment\n  <img border="0" src="pic_trulli.jpg" alt="Trulli">\n  -->\n\n    <!-- Do not display this at the moment\n    <img border="0" src="pic_trulli.jpg" alt="Trulli">\n    -->\n\n  </body>\n</html>\n'
        expected = '<!doctype html>\n<html>\n  <body>\n    <!-- Do not display this at the moment\n<img border="0" src="pic_trulli.jpg" alt="Trulli">\n-->\n\n    <!-- Do not display this at the moment\n  <img border="0" src="pic_trulli.jpg" alt="Trulli">\n  -->\n\n    <!-- Do not display this at the moment\n    <img border="0" src="pic_trulli.jpg" alt="Trulli">\n    -->\n  </body>\n</html>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width="Infinity", stdin_file_path="for_debugging.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0005_hidden_html(self, prettier_binary):
        """Test: hidden.html"""
        input_code = '<!DOCTYPE html>\n<html>\n    <body>\n\n        <!--This is a comment-->\n        <!-- This is a comment -->\n        <!--  This is a comment  -->\n        <!--   This   is   a   comment   -->\n        <p>This is a paragraph.</p>\n        <!-- Comments are not displayed in the browser -->\n\n    </body>\n</html>\n'
        expected = '<!doctype html>\n<html>\n  <body>\n    <!--This is a comment-->\n    <!-- This is a comment -->\n    <!--  This is a comment  -->\n    <!--   This   is   a   comment   -->\n    <p>This is a paragraph.</p>\n    <!-- Comments are not displayed in the browser -->\n  </body>\n</html>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="hidden.html", htmlWhitespaceSensitivity="strict"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0006_surrounding_empty_line_html(self, prettier_binary):
        """Test: surrounding-empty-line.html"""
        input_code = "<ul><!-- 123\n--><li>First</li><!-- 123\n456\n   789\n--><li>Second</li><!--\n\n\n    123\n       456\n          789\n\n\n--><li>Second</li><!--\n\n\n           123\n        456\n    789\n\n\n--></ul>\n<span><!--\n--><span>a</span><!--\n--><span>b</span><!--\n--></span>\n\n<span><!-- 1\n--><span>a</span><!-- 2\n--><span>b</span><!-- 3\n--></span>\n\n<span><!--\n1 --><span>a</span><!--\n2 --><span>b</span><!--\n3 --></span>\n\n123<!---->456\n\n123<!--x-->456\n\n<!-- A\n     B -->\n\n<!--\nThe null hero's name is {{nullHero.name}}\n\nSee console log:\n  TypeError: Cannot read property 'name' of null in [null]\n-->\n\n<!--\n    The null hero's name is {{nullHero.name}}\n\n    See console log:\n    TypeError: Cannot read property 'name' of null in [null]\n-->\n"
        expected = "<ul>\n  <!-- 123\n-->\n  <li>First</li>\n  <!-- 123\n456\n   789\n-->\n  <li>Second</li>\n  <!--\n\n\n    123\n       456\n          789\n\n\n-->\n  <li>Second</li>\n  <!--\n\n\n           123\n        456\n    789\n\n\n--></ul>\n<span>\n  <!--\n-->\n  <span>a</span>\n  <!--\n-->\n  <span>b</span>\n  <!--\n--></span>\n\n<span>\n  <!-- 1\n-->\n  <span>a</span>\n  <!-- 2\n-->\n  <span>b</span>\n  <!-- 3\n--></span>\n\n<span>\n  <!--\n1 -->\n  <span>a</span>\n  <!--\n2 -->\n  <span>b</span>\n  <!--\n3 -->\n</span>\n\n123\n<!---->\n456 123\n<!--x-->\n456\n\n<!-- A\n     B -->\n\n<!--\nThe null hero's name is {{nullHero.name}}\n\nSee console log:\n  TypeError: Cannot read property 'name' of null in [null]\n-->\n\n<!--\n    The null hero's name is {{nullHero.name}}\n\n    See console log:\n    TypeError: Cannot read property 'name' of null in [null]\n-->\n"

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="surrounding-empty-line.html", htmlWhitespaceSensitivity="ignore"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0007_surrounding_empty_line_html(self, prettier_binary):
        """Test: surrounding-empty-line.html"""
        input_code = "<ul><!-- 123\n--><li>First</li><!-- 123\n456\n   789\n--><li>Second</li><!--\n\n\n    123\n       456\n          789\n\n\n--><li>Second</li><!--\n\n\n           123\n        456\n    789\n\n\n--></ul>\n<span><!--\n--><span>a</span><!--\n--><span>b</span><!--\n--></span>\n\n<span><!-- 1\n--><span>a</span><!-- 2\n--><span>b</span><!-- 3\n--></span>\n\n<span><!--\n1 --><span>a</span><!--\n2 --><span>b</span><!--\n3 --></span>\n\n123<!---->456\n\n123<!--x-->456\n\n<!-- A\n     B -->\n\n<!--\nThe null hero's name is {{nullHero.name}}\n\nSee console log:\n  TypeError: Cannot read property 'name' of null in [null]\n-->\n\n<!--\n    The null hero's name is {{nullHero.name}}\n\n    See console log:\n    TypeError: Cannot read property 'name' of null in [null]\n-->\n"
        expected = "<ul>\n  <!-- 123\n-->\n  <li>First</li>\n  <!-- 123\n456\n   789\n-->\n  <li>Second</li>\n  <!--\n\n\n    123\n       456\n          789\n\n\n-->\n  <li>Second</li>\n  <!--\n\n\n           123\n        456\n    789\n\n\n--></ul>\n<span\n  ><!--\n--><span>a</span\n  ><!--\n--><span>b</span\n  ><!--\n--></span>\n\n<span\n  ><!-- 1\n--><span>a</span\n  ><!-- 2\n--><span>b</span\n  ><!-- 3\n--></span>\n\n<span\n  ><!--\n1 --><span>a</span\n  ><!--\n2 --><span>b</span\n  ><!--\n3 --></span\n>\n\n123<!---->456 123<!--x-->456\n\n<!-- A\n     B -->\n\n<!--\nThe null hero's name is {{nullHero.name}}\n\nSee console log:\n  TypeError: Cannot read property 'name' of null in [null]\n-->\n\n<!--\n    The null hero's name is {{nullHero.name}}\n\n    See console log:\n    TypeError: Cannot read property 'name' of null in [null]\n-->\n"

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="surrounding-empty-line.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestCss:
    """Tests for css formatting."""

    def test_0000_empty_html(self, prettier_binary):
        """Test: empty.html"""
        input_code = '<style></style>\n'
        expected = '<style></style>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="empty.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_scss_html(self, prettier_binary):
        """Test: scss.html"""
        input_code = '<style type="text/x-scss">\n  $font-stack:    Helvetica, sans-serif;\n  $primary-color: #333;\n\n  body {\n    font: 100% $font-stack;\n    color: $primary-color;\n  }\n</style>\n\n<style lang="scss">\n  $font-stack:    Helvetica, sans-serif;\n  $primary-color: #333;\n\n  body {\n    font: 100% $font-stack;\n    color: $primary-color;\n  }\n</style>\n\n<style lang="scss">\n.someElement {\n    @include bp-medium {\n      display: flex;\n    }\n    \n    @include bp-large {\n      margin-top: 10px;\n      margin-bottom: 10px;\n    }\n}\n</style>\n'
        expected = '<style type="text/x-scss">\n  $font-stack: Helvetica, sans-serif;\n  $primary-color: #333;\n\n  body {\n    font: 100% $font-stack;\n    color: $primary-color;\n  }\n</style>\n\n<style lang="scss">\n  $font-stack: Helvetica, sans-serif;\n  $primary-color: #333;\n\n  body {\n    font: 100% $font-stack;\n    color: $primary-color;\n  }\n</style>\n\n<style lang="scss">\n  .someElement {\n    @include bp-medium {\n      display: flex;\n    }\n\n    @include bp-large {\n      margin-top: 10px;\n      margin-bottom: 10px;\n    }\n  }\n</style>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="scss.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestCursor:
    """Tests for cursor formatting."""

    def test_0000_cursor_1_html(self, prettier_binary):
        """Test: cursor-1.html"""
        input_code = '<!-- At the time of adding this test, the cursor positioning we end up with\n     here seems clearly wrong.\n     I\'m adding the test case anyway to demonstrate the brokenness and ensure\n     that if a future changes fixes it, it\'ll be obvious from the PR diff that\n     the fix happened.\n     Remove this comment if and when we fix it! -->\n<div>bla bla\n\n\n</div>\n<script type="module">\n      import lib from \'./lib.js\';\n  \n        function myFunction() { return \'foo\'; }\n  </script>\n'
        expected = '<!-- At the time of adding this test, the cursor positioning we end up with\n     here seems clearly wrong.\n     I\'m adding the test case anyway to demonstrate the brokenness and ensure\n     that if a future changes fixes it, it\'ll be obvious from the PR diff that\n     the fix happened.\n     Remove this comment if and when we fix it! -->\n<div>bla bla</div>\n<script type="module">\n  import lib from "./lib.js";\n\n  function myFunction() {\n    return "foo";\n  }\n</script>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="cursor-1.html", cursorOffset=354
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_cursor_5_html(self, prettier_binary):
        """Test: cursor-5.html"""
        input_code = '<div>bla bla\n\n\n</div>\n<script type="module">\n      import lib from \'./lib.js\';\n  \n        function myFunction() { return \'foo\'; }\n  </script>\n'
        expected = '<div>bla bla</div>\n<script type="module">\n  import lib from "./lib.js";\n\n  function myFunction() {\n    return "foo";\n  }\n</script>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="cursor-5.html", cursorOffset=65
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestFront_Matter:
    """Tests for front-matter formatting."""

    def test_0000_empty2_html(self, prettier_binary):
        """Test: empty2.html"""
        input_code = '---\n---\n\n<div>\n---\n</div>\n'
        expected = '---\n---\n\n<div>---</div>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="empty2.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestHandlebars_Venerable:
    """Tests for handlebars-venerable formatting."""

    def test_0000_template_html(self, prettier_binary):
        """Test: template.html"""
        input_code = '<script id="entry-template" type="text/x-handlebars-template">\n<div class="entry">\n<h1>{{title}}</h1>\n<div class="body">{{body}}</div></div>\n</script>\n\n<script type="text/x-handlebars-template">\n  {{component arg1=\'hey\' arg2=(helper this.arg7 this.arg4) arg3=anotherone arg6=this.arg8}}\n</script>\n'
        expected = '<script id="entry-template" type="text/x-handlebars-template">\n  <div class=\'entry\'>\n    <h1>{{title}}</h1>\n    <div class=\'body\'>{{body}}</div></div>\n</script>\n\n<script type="text/x-handlebars-template">\n  {{component\n    arg1=\'hey\'\n    arg2=(helper this.arg7 this.arg4)\n    arg3=anotherone\n    arg6=this.arg8\n  }}\n</script>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="template.html", singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestJs:
    """Tests for js formatting."""

    def test_0000_empty_html(self, prettier_binary):
        """Test: empty.html"""
        input_code = '<script></script>\n'
        expected = '<script></script>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="empty.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_something_else_html(self, prettier_binary):
        """Test: something-else.html"""
        input_code = '<script type="text/template">\n <div>\n    </div>\n</script>\n'
        expected = '<script type="text/template">\n  <div>\n     </div>\n</script>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="something-else.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestMultiparser_Css:
    """Tests for multiparser_css formatting."""

    def test_0000_html_with_css_style_html(self, prettier_binary):
        """Test: html-with-css-style.html"""
        input_code = '<!DOCTYPE html>\n<html lang="en">\n<head>\n    <style>\n    blink{\n\n        display:  none ;}\n    </style>\n</head>\n<body></body>\n</html>\n\n'
        expected = '<!doctype html>\n<html lang="en">\n  <head>\n    <style>\n      blink {\n        display: none;\n      }\n    </style>\n  </head>\n  <body></body>\n</html>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="html-with-css-style.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestMultiparser_Unknown:
    """Tests for multiparser_unknown formatting."""

    def test_0000_unknown_lang_html(self, prettier_binary):
        """Test: unknown-lang.html"""
        input_code = '<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>Document</title>\n</head>\n<body>\n  <style lang="unknown">\n.prettier {\ncontent:\n"awesome"\n          }\n</style>\n\n<script lang="unknown">\nprettier.is\n                  .awesome(\n)\n</script>\n\n<script type="unknown">\nprettier.is\n                  .awesome(\n)\n</script>\n\n<script type="unknown" lang="unknown">\nprettier.is\n                  .awesome(\n)\n</script>\n</body>\n</html>\n'
        expected = '<!doctype html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8" />\n    <meta name="viewport" content="width=device-width, initial-scale=1.0" />\n    <title>Document</title>\n  </head>\n  <body>\n    <style lang="unknown">\n      .prettier {\n      content:\n      "awesome"\n                }\n    </style>\n\n    <script lang="unknown">\n      prettier.is\n                        .awesome(\n      )\n    </script>\n\n    <script type="unknown">\n      prettier.is\n                        .awesome(\n      )\n    </script>\n\n    <script type="unknown" lang="unknown">\n      prettier.is\n                        .awesome(\n      )\n    </script>\n  </body>\n</html>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="unknown-lang.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestPragma:
    """Tests for pragma formatting."""

    def test_0000_with_pragma_html(self, prettier_binary):
        """Test: with-pragma.html"""
        input_code = '\n\n<!-- @format -->\n<!doctype html>\n<html>\n            </html>\n'
        expected = '<!-- @format -->\n<!doctype html>\n<html></html>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="with-pragma.html", insertPragma=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestScript:
    """Tests for script formatting."""

    def test_0000_babel_html(self, prettier_binary):
        """Test: babel.html"""
        input_code = '<script type="text/babel" data-presets="react" data-type="module">\nimport { h, \n         render } from \'https://unpkg.com/preact?module\';\nrender(\n<h1>Hello World!</h1>,\n         document.body\n);\n</script>\n\n<script type="text/jsx" data-presets="react" data-type="module">\nimport { h, \n         render } from \'https://unpkg.com/preact?module\';\nrender(\n<h1>Hello World!</h1>,\n         document.body\n);\n</script>\n\n<script type="text/babel">\n<!--\nalert(1)\n-->\n</script>\n'
        expected = '<script type="text/babel" data-presets="react" data-type="module">\n  import { h, render } from "https://unpkg.com/preact?module";\n  render(<h1>Hello World!</h1>, document.body);\n</script>\n\n<script type="text/jsx" data-presets="react" data-type="module">\n  import { h, render } from "https://unpkg.com/preact?module";\n  render(<h1>Hello World!</h1>, document.body);\n</script>\n\n<script type="text/babel">\n  <!--\n  alert(1);\n  -->\n</script>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="babel.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_script_html(self, prettier_binary):
        """Test: script.html"""
        input_code = '<script type="application/ld+json">\n  {   "json": true }\n</script>\n<script type="application/json">\n  {   "json":true  }\n</script>\n<script type="importmap">\n  {   "json":true  }\n</script>\n<script type="systemjs-importmap">\n  {   "json":true  }\n</script><script type="invalid">\n  {   "json":false  }\n</script>\n<script type="text/html">\n  <div>\n  <p>foo</p>\n  </div>\n</script>\n\n<script\n  async=""\n  id=""\n  src="/_next/static/development/pages/_app.js?ts=1565732195968"\n></script><script></script>\n\n<!-- #8147 -->\n<script lang="vbscript">\nFunction hello()\nEnd Function\n</script>\n\n<script lang="unknown">\n</script>\n\n<script type="speculationrules">\n  {\n   "prerender": [\n  {"source": "list", "urls": ["https://a.test/foo"]}\n  ]\n  }\n  </script>\n'
        expected = '<script type="application/ld+json">\n  { "json": true }\n</script>\n<script type="application/json">\n  { "json": true }\n</script>\n<script type="importmap">\n  { "json": true }\n</script>\n<script type="systemjs-importmap">\n  { "json": true }\n</script>\n<script type="invalid">\n  {   "json":false  }\n</script>\n<script type="text/html">\n  <div>\n    <p>foo</p>\n  </div>\n</script>\n\n<script\n  async=""\n  id=""\n  src="/_next/static/development/pages/_app.js?ts=1565732195968"\n></script>\n<script></script>\n\n<!-- #8147 -->\n<script lang="vbscript">\n  Function hello()\n  End Function\n</script>\n\n<script lang="unknown"></script>\n\n<script type="speculationrules">\n  {\n    "prerender": [{ "source": "list", "urls": ["https://a.test/foo"] }]\n  }\n</script>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="script.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestSvg:
    """Tests for svg formatting."""

    def test_0000_svg_html(self, prettier_binary):
        """Test: svg.html"""
        input_code = '<!DOCTYPE html>\n<html>\n  <head>\n    <title>SVG</title>\n  </head>\n  <body>\n    <svg width="100" height="100">\n      <circle cx="50" cy="50" r="40" stroke="green" stroke-width="4" fill="yellow" />\n    </svg>\n  </body>\n</html>\n\n<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">\n<defs /> \n\n <g>\n  <g><polygon points="5,5 195,10 185,185 10,195" />\n      <text>    Text</text></g>\n  </g>\n\n  <!-- Common use case: embed HTML text into SVG -->\n  <foreignObject x="20" y="20" width="160" height="160">\n    <!--\n      In the context of SVG embeded into HTML, the XHTML namespace could be avoided, but it is mandatory in the context of an SVG document\n    -->\n    <div xmlns="http://www.w3.org/1999/xhtml">\n    <p>\n  123\n      </p>\n      <span>\n        123\n        </span>\n    </div>\n  </foreignObject>\n</svg>\n'
        expected = '<!doctype html>\n<html>\n  <head>\n    <title>SVG</title>\n  </head>\n  <body>\n    <svg width="100" height="100">\n      <circle\n        cx="50"\n        cy="50"\n        r="40"\n        stroke="green"\n        stroke-width="4"\n        fill="yellow"\n      />\n    </svg>\n  </body>\n</html>\n\n<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">\n  <defs />\n\n  <g>\n    <g>\n      <polygon points="5,5 195,10 185,185 10,195" />\n      <text>Text</text>\n    </g>\n  </g>\n\n  <!-- Common use case: embed HTML text into SVG -->\n  <foreignObject x="20" y="20" width="160" height="160">\n    <!--\n      In the context of SVG embeded into HTML, the XHTML namespace could be avoided, but it is mandatory in the context of an SVG document\n    -->\n    <div xmlns="http://www.w3.org/1999/xhtml">\n      <p>123</p>\n      <span> 123 </span>\n    </div>\n  </foreignObject>\n</svg>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="svg.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestSvg_Embeded:
    """Tests for svg_embeded formatting."""

    def test_0000_svg_html(self, prettier_binary):
        """Test: svg.html"""
        input_code = '<!DOCTYPE html>\n<html>\n  <head>\n    <title>SVG</title>\n  </head>\n  <body>\n<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">\n<script>\ndocument.addEventListener(\n\'DOMContentLoaded\', () => {\n  const element = document.getElementById(\'foo\')\n   if (element) {\nelement.fillStyle = \'currentColor\'\n}\n});\n</script>\n<style >\n    polygon { fill: black }\n\n    div {\n  color: white;\n      font:18px serif;\n      height: 100%;\n      overflow: auto;\n    }\n  </style>\n</svg>\n  </body>\n</html>\n'
        expected = '<!doctype html>\n<html>\n  <head>\n    <title>SVG</title>\n  </head>\n  <body>\n    <svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">\n      <script>\n        document.addEventListener(\n        \'DOMContentLoaded\', () => {\n          const element = document.getElementById(\'foo\')\n           if (element) {\n        element.fillStyle = \'currentColor\'\n        }\n        });\n      </script>\n      <style>\n          polygon { fill: black }\n\n          div {\n        color: white;\n            font:18px serif;\n            height: 100%;\n            overflow: auto;\n          }\n      </style>\n    </svg>\n  </body>\n</html>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="svg.html", embeddedLanguageFormatting="off"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTags:
    """Tests for tags formatting."""

    def test_0000_case_sensitive_html(self, prettier_binary):
        """Test: case-sensitive.html"""
        input_code = '<CaseSensitive CaseSensitive="true">hello world</CaseSensitive>\n'
        expected = '<CaseSensitive CaseSensitive="true">hello world</CaseSensitive>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width="Infinity", stdin_file_path="case-sensitive.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_closing_at_start_html(self, prettier_binary):
        """Test: closing-at-start.html"""
        input_code = '<div>\n    aaaaaaaaaa\n    <a\n      href="longlonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglong"\n      >bbbbbbbbbb</a\n    >\n    cccccccccc\n</div>\n<div>\n    aaaaaaaaaa\n    <a\n      href="longlonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglong"\n      >bbbbbbbbbb</a\n    >cccccccccc\n</div>\n'
        expected = '<div>\n  aaaaaaaaaa\n  <a\n    href="longlonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglong"\n    >bbbbbbbbbb</a\n  >\n  cccccccccc\n</div>\n<div>\n  aaaaaaaaaa\n  <a\n    href="longlonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglong"\n    >bbbbbbbbbb</a\n  >cccccccccc\n</div>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="closing-at-start.html", htmlWhitespaceSensitivity="strict"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_custom_element_html(self, prettier_binary):
        """Test: custom-element.html"""
        input_code = '<app-foo></app-foo>\n<app-bar></app-bar>\n'
        expected = '<app-foo></app-foo>\n<app-bar></app-bar>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="custom-element.html", htmlWhitespaceSensitivity="ignore"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_custom_element_html(self, prettier_binary):
        """Test: custom-element.html"""
        input_code = '<app-foo></app-foo>\n<app-bar></app-bar>\n'
        expected = '<app-foo></app-foo>\n<app-bar></app-bar>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="custom-element.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_marquee_html(self, prettier_binary):
        """Test: marquee.html"""
        input_code = '<marquee>This text will scroll from right to left</marquee>\n\n<marquee direction="up">This text will scroll from bottom to top</marquee>\n\n<marquee\n  direction="down"\n  width="250"\n  height="200"\n  behavior="alternate"\n  style="border:solid">\n  <marquee behavior="alternate"> This text will bounce </marquee>\n</marquee>\n'
        expected = '<marquee>\n  This\n  text\n  will\n  scroll\n  from\n  right\n  to\n  left\n</marquee>\n\n<marquee\n  direction="up"\n>\n  This\n  text\n  will\n  scroll\n  from\n  bottom\n  to\n  top\n</marquee>\n\n<marquee\n  direction="down"\n  width="250"\n  height="200"\n  behavior="alternate"\n  style="\n    border: solid;\n  "\n>\n  <marquee\n    behavior="alternate"\n  >\n    This\n    text\n    will\n    bounce\n  </marquee>\n</marquee>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=1, stdin_file_path="marquee.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0005_menu_html(self, prettier_binary):
        """Test: menu.html"""
        input_code = '<menu>\n  <li><button onclick="copy()">Copy</button></li>\n  <li><button onclick="cut()">Cut</button></li>\n  <li><button onclick="paste()">Paste</button></li>\n</menu>\n'
        expected = '<menu>\n  <li><button onclick="copy()">Copy</button></li>\n  <li><button onclick="cut()">Cut</button></li>\n  <li><button onclick="paste()">Paste</button></li>\n</menu>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width="Infinity", stdin_file_path="menu.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0006_openging_at_end_html(self, prettier_binary):
        """Test: openging-at-end.html"""
        input_code = '<p\n  >Want to write us a letter? Use our<a\n    ><b\n      ><a>mailing address</a></b\n    ></a\n  >.</p\n>\n\n<p\n  >Want to write us a letter? Use our<a\n  href="contacts.html#Mailing_address"\n    ><b\n      ><a>mailing address</a></b\n    ></a\n  >.</p\n>\n\n<p\n  >Want to write us a letter? Use our<a\n  href="contacts.html#Mailing_address"\n  href1="contacts.html#Mailing_address"\n  href2="contacts.html#Mailing_address"\n  href3="contacts.html#Mailing_address"\n  href4="contacts.html#Mailing_address"\n    ><b\n      ><a>mailing address</a></b\n    ></a\n  >.</p\n>\n'
        expected = '<p\n  >Want to write us a letter? Use our<a\n    ><b><a>mailing address</a></b></a\n  >.</p\n>\n\n<p\n  >Want to write us a letter? Use our<a href="contacts.html#Mailing_address"\n    ><b><a>mailing address</a></b></a\n  >.</p\n>\n\n<p\n  >Want to write us a letter? Use our<a\n    href="contacts.html#Mailing_address"\n    href1="contacts.html#Mailing_address"\n    href2="contacts.html#Mailing_address"\n    href3="contacts.html#Mailing_address"\n    href4="contacts.html#Mailing_address"\n    ><b><a>mailing address</a></b></a\n  >.</p\n>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="openging-at-end.html", htmlWhitespaceSensitivity="strict"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0007_option_html(self, prettier_binary):
        """Test: option.html"""
        input_code = '<select><option>Blue</option><option>Green</option><optgroup label="Darker"><option>Dark Blue</option><option>Dark Green</option></optgroup></select>\n<input list=colors>\n<datalist id=colors><option>Blue</option><option>Green</option></datalist>\n'
        expected = '<select>\n  <option>Blue</option>\n  <option>Green</option>\n  <optgroup label="Darker">\n    <option>Dark Blue</option>\n    <option>Dark Green</option>\n  </optgroup>\n</select>\n<input list="colors" />\n<datalist id="colors">\n  <option>Blue</option>\n  <option>Green</option>\n</datalist>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="option.html", htmlWhitespaceSensitivity="ignore"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0008_option_html(self, prettier_binary):
        """Test: option.html"""
        input_code = '<select><option>Blue</option><option>Green</option><optgroup label="Darker"><option>Dark Blue</option><option>Dark Green</option></optgroup></select>\n<input list=colors>\n<datalist id=colors><option>Blue</option><option>Green</option></datalist>\n'
        expected = '<select>\n  <option>Blue</option>\n  <option>Green</option>\n  <optgroup label="Darker">\n    <option>Dark Blue</option>\n    <option>Dark Green</option>\n  </optgroup>\n</select>\n<input list="colors" />\n<datalist id="colors">\n  <option>Blue</option>\n  <option>Green</option>\n</datalist>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="option.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0009_pre_html(self, prettier_binary):
        """Test: pre.html"""
        input_code = '<pre>\n--------------------------------------------------------------------------------\n\n\n                                      *         *       *\n                                     **        **      ***\n                                     **        **       *\n   ****    ***  ****               ********  ********                   ***  ****\n  * ***  *  **** **** *    ***    ********  ********  ***        ***     **** **** *\n *   ****    **   ****    * ***      **        **      ***      * ***     **   ****\n**    **     **          *   ***     **        **       **     *   ***    **\n**    **     **         **    ***    **        **       **    **    ***   **\n**    **     **         ********     **        **       **    ********    **\n**    **     **         *******      **        **       **    *******     **\n**    **     **         **           **        **       **    **          **\n*******      ***        ****    *    **        **       **    ****    *   ***\n******        ***        *******      **        **      *** *  *******     ***\n**                        *****                          ***    *****\n**\n**\n **\n\n--------------------------------------------------------------------------------\n</pre>\n<pre>\n\n        Text in a pre element\n\n    is displayed in a fixed-width\n\n   font, and it preserves\n\n   both             spaces and\n\n   line breaks\n\n</pre>\n<pre>     Foo     Bar     </pre>\n<pre>\n     Foo     Bar\n</pre>\n<pre>Foo     Bar\n</pre>\n<pre>\n     Foo     Bar</pre>\n<figure role="img" aria-labelledby="cow-caption">\n  <pre>\n___________________________\n< I\'m an expert in my field. >\n---------------------------\n     \\   ^__^\n      \\  (oo)\\_______\n         (__)\\       )\\/\\\n             ||----w |\n             ||     ||\n___________________________\n  </pre>\n  <figcaption id="cow-caption">\n    A cow saying, "I\'m an expert in my field." The cow is illustrated using preformatted text characters.\n  </figcaption>\n</figure>\n<pre data-attr-1="foo" data-attr-2="foo" data-attr-3="foo" data-attr-4="foo" data-attr-5="foo" data-attr-6="foo">\n     Foo     Bar\n</pre>\n<div>\n  <div>\n    <div>\n      <div>\n        <pre>\n          ______\n          STRING\n          ______\n        </pre>\n      </div>\n    </div>\n  </div>\n</div>\n<pre></pre>\n\n<pre><code #foo></code></pre>\n\n<details>\n  <pre><!--Comments-->\n  </pre></details>\n\n<details><pre>\n  <!--Comments-->\n</pre>\n</details>\n\n<!-- #6028 -->\n<pre><br></pre>\n<PRE><HR></PRE>\n<pre><br/></pre>\n<PRE><HR/></PRE>\n<pre><br /></pre>\n<PRE><HR /></PRE>\n<pre><span></span></pre>\n<PRE><DIV></DIV></PRE>\n<pre><br/>long long long text long long long text long long long text long long long text <br></pre>\n<pre><br>long long long text long long long text long long long text long long long text <BR/></pre>\n'
        expected = '<pre>\n--------------------------------------------------------------------------------\n\n\n                                      *         *       *\n                                     **        **      ***\n                                     **        **       *\n   ****    ***  ****               ********  ********                   ***  ****\n  * ***  *  **** **** *    ***    ********  ********  ***        ***     **** **** *\n *   ****    **   ****    * ***      **        **      ***      * ***     **   ****\n**    **     **          *   ***     **        **       **     *   ***    **\n**    **     **         **    ***    **        **       **    **    ***   **\n**    **     **         ********     **        **       **    ********    **\n**    **     **         *******      **        **       **    *******     **\n**    **     **         **           **        **       **    **          **\n*******      ***        ****    *    **        **       **    ****    *   ***\n******        ***        *******      **        **      *** *  *******     ***\n**                        *****                          ***    *****\n**\n**\n **\n\n--------------------------------------------------------------------------------\n</pre>\n<pre>\n\n        Text in a pre element\n\n    is displayed in a fixed-width\n\n   font, and it preserves\n\n   both             spaces and\n\n   line breaks\n\n</pre>\n<pre>\n     Foo     Bar     </pre\n>\n<pre>\n     Foo     Bar\n</pre>\n<pre>\nFoo     Bar\n</pre>\n<pre>\n     Foo     Bar</pre\n>\n<figure\n  role="img"\n  aria-labelledby="cow-caption"\n>\n  <pre>\n___________________________\n< I\'m an expert in my field. >\n---------------------------\n     \\   ^__^\n      \\  (oo)\\_______\n         (__)\\       )\\/\\\n             ||----w |\n             ||     ||\n___________________________\n  </pre>\n  <figcaption\n    id="cow-caption"\n  >\n    A\n    cow\n    saying,\n    "I\'m\n    an\n    expert\n    in\n    my\n    field."\n    The\n    cow\n    is\n    illustrated\n    using\n    preformatted\n    text\n    characters.\n  </figcaption>\n</figure>\n<pre\n  data-attr-1="foo"\n  data-attr-2="foo"\n  data-attr-3="foo"\n  data-attr-4="foo"\n  data-attr-5="foo"\n  data-attr-6="foo"\n>\n     Foo     Bar\n</pre>\n<div>\n  <div>\n    <div>\n      <div>\n        <pre>\n          ______\n          STRING\n          ______\n        </pre>\n      </div>\n    </div>\n  </div>\n</div>\n<pre></pre>\n\n<pre><code #foo></code></pre>\n\n<details>\n  <pre><!--Comments-->\n  </pre>\n</details>\n\n<details>\n  <pre>\n  <!--Comments-->\n</pre>\n</details>\n\n<!-- #6028 -->\n<pre><br></pre>\n<pre><HR></pre>\n<pre><br/></pre>\n<pre><HR/></pre>\n<pre><br /></pre>\n<pre><HR /></pre>\n<pre><span></span></pre>\n<pre><DIV></DIV></pre>\n<pre><br/>long long long text long long long text long long long text long long long text <br></pre>\n<pre><br>long long long text long long long text long long long text long long long text <BR/></pre>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=1, stdin_file_path="pre.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0010_seach_html(self, prettier_binary):
        """Test: seach.html"""
        input_code = '<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="UTF-8">\n  <meta http-equiv="X-UA-Compatible" content="IE=edge">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>Document</title>\n</head>\n<body>\n<header>\n  <h1><a href="/">My fancy blog</a></h1>\n  ...\n  <search>\n    <form action="search.php">\n      <label for="query">Find an article</label>\n      <input id="query" name="q" type="search">\n      <button type="submit">Go!</button>\n    </form>\n  </search>\n\n  <SEARCH></SEARCH>\n</header>\n</body>\n</html>\n'
        expected = '<!doctype html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8" />\n    <meta http-equiv="X-UA-Compatible" content="IE=edge" />\n    <meta name="viewport" content="width=device-width, initial-scale=1.0" />\n    <title>Document</title>\n  </head>\n  <body>\n    <header>\n      <h1><a href="/">My fancy blog</a></h1>\n      ...\n      <search>\n        <form action="search.php">\n          <label for="query">Find an article</label>\n          <input id="query" name="q" type="search" />\n          <button type="submit">Go!</button>\n        </form>\n      </search>\n\n      <search></search>\n    </header>\n  </body>\n</html>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width="Infinity", stdin_file_path="seach.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0011_tags_html(self, prettier_binary):
        """Test: tags.html"""
        input_code = '<br/>\n<br />\n<br  />\n<br\n/>\n<br attribute-a />\n<br very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-long-attribute />\n<br attribute-a="value" />\n<br\n  attribute-a="value"\n/>\n<br very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-long-attribute="value" />\n<br very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-long-attribute="very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-long-value" />\n<br attribute-a="value" attribute-b="value" attribute-c="value" attribute-d="value" attribute-e="value" attribute-f="value" />\n<div>string</div>\n<div>very very very very very very very very very very very very very very very very long string</div>\n<div very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-long-attribute>string</div>\n<div very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-long-attribute="value">string</div>\n<div attribute="very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-long-value">string</div>\n<div attribute="value">very very very very very very very very very very very very very very very very long string</div>\n<div attribute="value" attributea="value" attributeb="value" attributec="value" attributed="value" attributef="value">string</div>\n<div attribute="value" attributea="value" attributeb="value" attributec="value" attributed="value" attributef="value">very very very very very very very very very very very very very very very very long string</div>\n<video width="320" height="240" controls>\n  <source src="movie.mp4" type="video/mp4">\n  <source src="movie.ogg" type="video/ogg">\n  Your browser does not support the video tag.\n</video>\n<div><div>string</div></div>\n<div><div>string</div><div>string</div></div>\n<div><div><div>string</div></div><div>string</div></div>\n<div><div>string</div><div><div>string</div></div></div>\n<div><div></div></div>\n<div><div></div><div></div></div>\n<div><div><div><div><div><div><div>string</div></div></div></div></div></div></div>\n<div>\n  <div>string</div>\n</div>\n<div>\n\n  <div>string</div>\n\n</div>\n<div>\n\n  <div>string</div>\n\n  <div>string</div>\n\n</div>\n<ul\n  >123<li\n    class="foo"\n    id="bar"\n  >First</li\n  >456<li\n    class="baz"\n  >Second</li\n  >789</ul\n>\n<span>*<b>200</b></span>\n<img src="longlonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglong" />123\n<div>123<meta attr/>456</div>\n<p>x<span a="b"></span></p>\n<p>x<meta a></p>\n<p>x<meta></p>\n<span></span>\n\n<label aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa></label> |\n<span></span>\n<br />\n<button xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n  >12345678901234567890</button\n> <br /><br />\n\n<button bind-disabled="isUnchanged" on-click="onSave($event)"\n  >Disabled Cancel</button\n>\n<br /><br />\n<button xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n  >12345678901234567890</button\n> <br /><br />\n\n<button bind-disabled="isUnchanged" on-click="onSave($event)"\n  >Disabled Cancel</button\n>\n<br /><br />\n<p>"<span [innerHTML]="title"></span>" is the <i>property bound</i> title.</p>\n<li>12345678901234567890123456789012345678901234567890123456789012345678901234567890</li>\n<div>\n<app-nav></app-nav>\n<router-outlet></router-outlet>\n<app-footer></app-footer>\n\n<app-nav [input]="something"></app-nav>\n<router-outlet></router-outlet>\n<app-footer></app-footer>\n\n<app-primary-navigation></app-primary-navigation>\n<router-outlet></router-outlet>\n<app-footer [input]="something"></app-footer>\n</div>\n<x:root><SPAN>tag name in other namespace should also lower cased</SPAN></x:root>\n<div>\n  Lorem ipsum dolor sit amet, consectetur adipiscing elit,\n  "<strong>seddoeiusmod</strong>".\n</div>\n<div>\n  Lorem ipsum dolor sit amet, consectetur adipiscing elit,\n  <strong>seddoeiusmod</strong>.\n</div>\n<span>\n  <i class="fa fa-refresh fa-spin" />\n  <i class="fa fa-refresh fa-spin" />\n  <i class="fa fa-refresh fa-spin" />\n</span>\n\n<!-- #5810 -->\n<table><tr>\n</tr>\n</table><div>Should not insert empty line before this div</div>\n\n<!-- self-closing -->\n<span><input type="checkbox"/> </span>\n<span><span><input type="checkbox"/></span></span>\n<span><input type="checkbox"/></span>\n'
        expected = '<br />\n<br />\n<br />\n<br />\n<br attribute-a />\n<br\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-long-attribute\n/>\n<br attribute-a="value" />\n<br attribute-a="value" />\n<br\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-long-attribute="value"\n/>\n<br\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-long-attribute="very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-long-value"\n/>\n<br\n  attribute-a="value"\n  attribute-b="value"\n  attribute-c="value"\n  attribute-d="value"\n  attribute-e="value"\n  attribute-f="value"\n/>\n<div>string</div>\n<div\n  >very very very very very very very very very very very very very very very\n  very long string</div\n>\n<div\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-long-attribute\n  >string</div\n>\n<div\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-long-attribute="value"\n  >string</div\n>\n<div\n  attribute="very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-long-value"\n  >string</div\n>\n<div attribute="value"\n  >very very very very very very very very very very very very very very very\n  very long string</div\n>\n<div\n  attribute="value"\n  attributea="value"\n  attributeb="value"\n  attributec="value"\n  attributed="value"\n  attributef="value"\n  >string</div\n>\n<div\n  attribute="value"\n  attributea="value"\n  attributeb="value"\n  attributec="value"\n  attributed="value"\n  attributef="value"\n  >very very very very very very very very very very very very very very very\n  very long string</div\n>\n<video width="320" height="240" controls>\n  <source src="movie.mp4" type="video/mp4" />\n  <source src="movie.ogg" type="video/ogg" />\n  Your browser does not support the video tag.\n</video>\n<div><div>string</div></div>\n<div><div>string</div><div>string</div></div>\n<div\n  ><div><div>string</div></div\n  ><div>string</div></div\n>\n<div\n  ><div>string</div><div><div>string</div></div></div\n>\n<div><div></div></div>\n<div><div></div><div></div></div>\n<div\n  ><div\n    ><div\n      ><div\n        ><div\n          ><div><div>string</div></div></div\n        ></div\n      ></div\n    ></div\n  ></div\n>\n<div>\n  <div>string</div>\n</div>\n<div>\n  <div>string</div>\n</div>\n<div>\n  <div>string</div>\n\n  <div>string</div>\n</div>\n<ul\n  >123<li class="foo" id="bar">First</li\n  >456<li class="baz">Second</li\n  >789</ul\n>\n<span>*<b>200</b></span>\n<img\n  src="longlonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglong"\n/>123\n<div>123<meta attr />456</div>\n<p>x<span a="b"></span></p>\n<p>x<meta a /></p>\n<p>x<meta /></p>\n<span></span>\n\n<label\n  aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n></label>\n|\n<span></span>\n<br />\n<button xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx>12345678901234567890</button>\n<br /><br />\n\n<button bind-disabled="isUnchanged" on-click="onSave($event)"\n  >Disabled Cancel</button\n>\n<br /><br />\n<button xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx>12345678901234567890</button>\n<br /><br />\n\n<button bind-disabled="isUnchanged" on-click="onSave($event)"\n  >Disabled Cancel</button\n>\n<br /><br />\n<p>"<span [innerHTML]="title"></span>" is the <i>property bound</i> title.</p>\n<li\n  >12345678901234567890123456789012345678901234567890123456789012345678901234567890</li\n>\n<div>\n  <app-nav></app-nav>\n  <router-outlet></router-outlet>\n  <app-footer></app-footer>\n\n  <app-nav [input]="something"></app-nav>\n  <router-outlet></router-outlet>\n  <app-footer></app-footer>\n\n  <app-primary-navigation></app-primary-navigation>\n  <router-outlet></router-outlet>\n  <app-footer [input]="something"></app-footer>\n</div>\n<x:root\n  ><span>tag name in other namespace should also lower cased</span></x:root\n>\n<div>\n  Lorem ipsum dolor sit amet, consectetur adipiscing elit,\n  "<strong>seddoeiusmod</strong>".\n</div>\n<div>\n  Lorem ipsum dolor sit amet, consectetur adipiscing elit,\n  <strong>seddoeiusmod</strong>.\n</div>\n<span>\n  <i class="fa fa-refresh fa-spin" />\n  <i class="fa fa-refresh fa-spin" />\n  <i class="fa fa-refresh fa-spin" />\n</span>\n\n<!-- #5810 -->\n<table><tr> </tr> </table\n><div>Should not insert empty line before this div</div>\n\n<!-- self-closing -->\n<span><input type="checkbox" /> </span>\n<span\n  ><span><input type="checkbox" /></span\n></span>\n<span><input type="checkbox" /></span>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="tags.html", htmlWhitespaceSensitivity="strict"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0012_tags2_html(self, prettier_binary):
        """Test: tags2.html"""
        input_code = '<div>before<noscript>noscript long long long long long long long long</noscript>after</div>\n\n<div>before<details><summary>summary long long long long </summary>details</details>after</div>\n\n<div>before<dialog open>dialog long long long long  long long long long </dialog>after</div>\n\n<div>before<object data="horse.wav"><param name="autoplay" value="true"/><param name="autoplay" value="true"/></object>after</div>\n\n<div>before<meter min="0" max="1" low=".4" high=".7" optimum=".5" value=".2"></meter>after</div>\n\n<div>before<progress value=".5" max="1"></progress>after</div>\n'
        expected = '<div>\n  before\n  <noscript>noscript long long long long long long long long</noscript>\n  after\n</div>\n\n<div>\n  before\n  <details>\n    <summary>summary long long long long</summary>\n    details\n  </details>\n  after\n</div>\n\n<div>\n  before\n  <dialog open>dialog long long long long long long long long</dialog>\n  after\n</div>\n\n<div>\n  before\n  <object data="horse.wav">\n    <param name="autoplay" value="true" />\n    <param name="autoplay" value="true" />\n  </object>\n  after\n</div>\n\n<div>\n  before\n  <meter min="0" max="1" low=".4" high=".7" optimum=".5" value=".2"></meter>\n  after\n</div>\n\n<div>\n  before\n  <progress value=".5" max="1"></progress>\n  after\n</div>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="tags2.html", htmlWhitespaceSensitivity="ignore"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0013_tags2_html(self, prettier_binary):
        """Test: tags2.html"""
        input_code = '<div>before<noscript>noscript long long long long long long long long</noscript>after</div>\n\n<div>before<details><summary>summary long long long long </summary>details</details>after</div>\n\n<div>before<dialog open>dialog long long long long  long long long long </dialog>after</div>\n\n<div>before<object data="horse.wav"><param name="autoplay" value="true"/><param name="autoplay" value="true"/></object>after</div>\n\n<div>before<meter min="0" max="1" low=".4" high=".7" optimum=".5" value=".2"></meter>after</div>\n\n<div>before<progress value=".5" max="1"></progress>after</div>\n'
        expected = '<div>\n  before<noscript>noscript long long long long long long long long</noscript\n  >after\n</div>\n\n<div>\n  before\n  <details>\n    <summary>summary long long long long</summary>\n    details\n  </details>\n  after\n</div>\n\n<div>\n  before\n  <dialog open>dialog long long long long long long long long</dialog>\n  after\n</div>\n\n<div>\n  before<object data="horse.wav">\n    <param name="autoplay" value="true" />\n    <param name="autoplay" value="true" /></object\n  >after\n</div>\n\n<div>\n  before<meter\n    min="0"\n    max="1"\n    low=".4"\n    high=".7"\n    optimum=".5"\n    value=".2"\n  ></meter\n  >after\n</div>\n\n<div>before<progress value=".5" max="1"></progress>after</div>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="tags2.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0014_textarea_html(self, prettier_binary):
        """Test: textarea.html"""
        input_code = '<div>\n  <div>\n    <div>\n      <div>\n        <div>\n          <div>\n            <div>\n              <div>\n                <div>\n                  <div>\n                    <div>\n                      <div>\n                        <textarea rows="10" cols="45" name="text">\n                        String\n                        </textarea>\n                      </div>\n                    </div>\n                  </div>\n                </div>\n              </div>\n            </div>\n          </div>\n        </div>\n      </div>\n    </div>\n  </div>\n</div>\n<textarea></textarea>\n\n<div><textarea>lorem ipsum</textarea></div>\n'
        expected = '<div>\n  <div>\n    <div>\n      <div>\n        <div>\n          <div>\n            <div>\n              <div>\n                <div>\n                  <div>\n                    <div>\n                      <div>\n                        <textarea\n                          rows="10"\n                          cols="45"\n                          name="text"\n                        >\n                        String\n                        </textarea>\n                      </div>\n                    </div>\n                  </div>\n                </div>\n              </div>\n            </div>\n          </div>\n        </div>\n      </div>\n    </div>\n  </div>\n</div>\n<textarea></textarea>\n\n<div>\n  <textarea>\nlorem ipsum</textarea\n  >\n</div>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=1, stdin_file_path="textarea.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0015_unsupported_html(self, prettier_binary):
        """Test: unsupported.html"""
        input_code = '<center></center>\n'
        expected = '<center></center>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width="Infinity", stdin_file_path="unsupported.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestWhitespace:
    """Tests for whitespace formatting."""

    def test_0000_display_inline_block_html(self, prettier_binary):
        """Test: display-inline-block.html"""
        input_code = '<button>Click here! Click here! Click here! Click here! Click here! Click here!</button>\n<button>\nClick here! Click here! Click here! Click here! Click here! Click here!\n</button>\n<div>\n<button>Click here! Click here! Click here! Click here! Click here! Click here!</button><button>Click here! Click here! Click here! Click here! Click here! Click here!</button>\n</div>\n<div>\n<button>Click here! Click here! Click here! Click here! Click here! Click here!</button>\n<button>Click here! Click here! Click here! Click here! Click here! Click here!</button>\n</div>\n<video src="brave.webm"><track kind=subtitles src=brave.en.vtt srclang=en label="English"><track kind=subtitles src=brave.en.vtt srclang=en label="English"></video>\n'
        expected = '<button>\n  Click here! Click here! Click here! Click here! Click here! Click here!\n</button>\n<button>\n  Click here! Click here! Click here! Click here! Click here! Click here!\n</button>\n<div>\n  <button>\n    Click here! Click here! Click here! Click here! Click here! Click here!</button\n  ><button>\n    Click here! Click here! Click here! Click here! Click here! Click here!\n  </button>\n</div>\n<div>\n  <button>\n    Click here! Click here! Click here! Click here! Click here! Click here!\n  </button>\n  <button>\n    Click here! Click here! Click here! Click here! Click here! Click here!\n  </button>\n</div>\n<video src="brave.webm">\n  <track kind="subtitles" src="brave.en.vtt" srclang="en" label="English" />\n  <track kind="subtitles" src="brave.en.vtt" srclang="en" label="English" />\n</video>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="display-inline-block.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_inline_nodes_html(self, prettier_binary):
        """Test: inline-nodes.html"""
        input_code = '<p>Lorem ipsum dolor sit amet, consectetur adipiscing elit. Fusce cursus massa vel augue \nvestibulum facilisis in porta turpis. Ut faucibus lectus sit amet urna consectetur dignissim.\nSam vitae neque quis ex dapibus faucibus at sed ligula. Nulla sit amet aliquet nibh.\nVestibulum at congue mi. Suspendisse vitae odio vitae massa hendrerit mattis sed eget dui.\nSed eu scelerisque neque. Donec <b>maximus</b> rhoncus pellentesque. Aenean purus turpis, vehicula \neuismod ante vel, ultricies eleifend dui. Class aptent taciti sociosqu ad litora torquent per \nconubia nostra, per inceptos himenaeos. Donec in ornare velit.</p>\n\n<p>Lorem ipsum dolor sit amet, consectetur adipiscing elit. Fusce cursus massa vel augue \nvestibulum facilisis in porta turpis. Ut faucibus lectus sit amet urna consectetur dignissim.\nSam vitae neque quis ex dapibus faucibus at sed ligula. Nulla sit amet aliquet nibh.\nVestibulum at congue mi. Suspendisse vitae odio vitae massa hendrerit mattis sed eget dui.\nSed eu scelerisque neque. Donec <a href="#"><b>maximus</b></a> rhoncus pellentesque. Aenean purus turpis, vehicula \neuismod ante vel, ultricies eleifend dui. Class aptent taciti sociosqu ad litora torquent per \nconubia nostra, per inceptos himenaeos. Donec in ornare velit.</p>\n'
        expected = '<p>\n  Lorem ipsum dolor sit amet, consectetur adipiscing elit. Fusce cursus massa\n  vel augue vestibulum facilisis in porta turpis. Ut faucibus lectus sit amet\n  urna consectetur dignissim. Sam vitae neque quis ex dapibus faucibus at sed\n  ligula. Nulla sit amet aliquet nibh. Vestibulum at congue mi. Suspendisse\n  vitae odio vitae massa hendrerit mattis sed eget dui. Sed eu scelerisque\n  neque. Donec <b>maximus</b> rhoncus pellentesque. Aenean purus turpis,\n  vehicula euismod ante vel, ultricies eleifend dui. Class aptent taciti\n  sociosqu ad litora torquent per conubia nostra, per inceptos himenaeos. Donec\n  in ornare velit.\n</p>\n\n<p>\n  Lorem ipsum dolor sit amet, consectetur adipiscing elit. Fusce cursus massa\n  vel augue vestibulum facilisis in porta turpis. Ut faucibus lectus sit amet\n  urna consectetur dignissim. Sam vitae neque quis ex dapibus faucibus at sed\n  ligula. Nulla sit amet aliquet nibh. Vestibulum at congue mi. Suspendisse\n  vitae odio vitae massa hendrerit mattis sed eget dui. Sed eu scelerisque\n  neque. Donec <a href="#"><b>maximus</b></a> rhoncus pellentesque. Aenean purus\n  turpis, vehicula euismod ante vel, ultricies eleifend dui. Class aptent taciti\n  sociosqu ad litora torquent per conubia nostra, per inceptos himenaeos. Donec\n  in ornare velit.\n</p>\n'

        result = prettier_binary.format_code(
            input_code,
            parser="html",
            print_width=80, stdin_file_path="inline-nodes.html"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


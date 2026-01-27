"""
Integration tests for Prettier scss formatting.

Auto-generated from Prettier snapshot tests.
Total: 50 tests
"""

import subprocess
import pytest


class TestComments:
    """Tests for comments formatting."""

    def test_0000_test_4594_scss(self, prettier_binary):
        """Test: 4594.scss"""
        input_code = ".foo,\n// Comment\n.bar {\n  // Comment\n  color: red; // Comment\n}\n\n$my-list:\n  'foo', // Comment\n  'bar'; // Comment\n\n$my-map: (\n  'foo': 1, // Comment\n  'bar': 2, // Comment\n  'buz': calc(1 + 2), // Buz\n  'baz': 4, // Baz\n);\n\n[href]:hover &, // Comment\n[href]:focus &, // Comment\n[href]:active & {\n  .tooltip {\n    opacity: 1;\n  }\n}\n\n@import\n  // Comment\n  'mixins',\n  'variables',\n  // Comment\n  'reset',\n  'scaffolding',\n  'type',\n  // Comment\n  'bar',\n  'tabs';\n"
        expected = '.foo,\n// Comment\n.bar {\n  // Comment\n  color: red; // Comment\n}\n\n$my-list:\n  "foo",\n  // Comment\n  "bar"; // Comment\n\n$my-map: (\n  "foo": 1,\n  // Comment\n  "bar": 2,\n  // Comment\n  "buz": calc(1 + 2),\n  // Buz\n  "baz": 4, // Baz\n);\n\n[href]:hover &, // Comment\n[href]:focus &, // Comment\n[href]:active & {\n  .tooltip {\n    opacity: 1;\n  }\n}\n\n@import // Comment\n  "mixins",\n  "variables",\n  // Comment\n  "reset",\n  "scaffolding", "type",\n  // Comment\n  "bar",\n  "tabs";\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="4594.scss"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_test_14544_scss(self, prettier_binary):
        """Test: 14544.scss"""
        input_code = '$blah: (\n\t"a": 42,\n\t/* test test test test test test test test test test test test test test test*/\n\t/* test test test test test test test test test test test test test test test*/\n\t"b": 43,\n\t"c": 44,\n)\n'
        expected = '$blah: (\n  "a": 42,\n  /* test test test test test test test test test test test test test test test*/\n  /* test test test test test test test test test test test test test test test*/\n  "b": 43,\n  "c": 44,\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="14544.scss"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_at_rule_scss(self, prettier_binary):
        """Test: at-rule.scss"""
        input_code = '@at-root .foo\n// .bar\n{\n\n}\n\n@at-root\n// .bar\n.foo\n{\n\n}'
        expected = '@at-root .foo\n// .bar\n{\n}\n\n@at-root // .bar\n.foo {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="at-rule.scss"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_bug_scss(self, prettier_binary):
        """Test: bug.scss"""
        input_code = "@font-face  {\n  src: url(if(\n    $bootstrap-sass-asset-helper,\n    twbs-font-path('#{$icon-font-path}#{$icon-font-name}.eot'),\n    '#{$icon-font-path}#{$icon-font-name}.eot'\n  ));\n}\n\n// Catchall baseclass\n/* Catchall baseclass */\n.glyphicon {\n}\n"
        expected = '@font-face {\n  src: url(if(\n    $bootstrap-sass-asset-helper,\n    twbs-font-path("#{$icon-font-path}#{$icon-font-name}.eot"),\n    "#{$icon-font-path}#{$icon-font-name}.eot"\n  ));\n}\n\n// Catchall baseclass\n/* Catchall baseclass */\n.glyphicon {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="bug.scss"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_custom_properties_scss(self, prettier_binary):
        """Test: custom-properties.scss"""
        input_code = '/* custom properties set & @apply rule */\n:root {\n    /* comments 192 */ --centered /* comments 193 */ : /* comments 194 */ {\n        display: flex;\n        align-items: center;\n        justify-content: center;\n    };\n}\n'
        expected = '/* custom properties set & @apply rule */\n:root {\n  /* comments 192 */\n  --centered/* comments 193 */ : /* comments 194 */ {\n    display: flex;\n    align-items: center;\n    justify-content: center;\n  };\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="custom-properties.scss"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0005_in_value_scss(self, prettier_binary):
        """Test: in-value.scss"""
        input_code = '.real-world-example {\n  background: radial-gradient(\n      circle at left 0% bottom $position,\n      transparent,\n      transparent $diameter,\n      #fbfbfb calc(#{$diameter} + 1px) // Add 1px for edge-smoothing.\n    );\n}\n\n.simplification { \n  foo: (\n    calc() // not a comment anymore\n  );\n}\n'
        expected = '.real-world-example {\n  background: radial-gradient(\n    circle at left 0% bottom $position,\n    transparent,\n    transparent $diameter,\n    #fbfbfb calc(#{$diameter} + 1px) // Add 1px for edge-smoothing.\n  );\n}\n\n.simplification {\n  foo: (\n    calc() // not a comment anymore\n  );\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="in-value.scss"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0006_maps_scss(self, prettier_binary):
        """Test: maps.scss"""
        input_code = "$my-map: (\n  'foo': 1, // Foo\n  'bar': 2, // Bar\n);\n"
        expected = '$my-map: (\n  "foo": 1,\n  // Foo\n  "bar": 2, // Bar\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="maps.scss"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0007_mixed_2_scss(self, prettier_binary):
        """Test: mixed-2.scss"""
        input_code = '/* DO NOT ADD EXTRA CODE TO THIS FILE */\n@import "a";\n//*\n@import \'b\';\n/* block */\n/*no-space block*/\n'
        expected = '/* DO NOT ADD EXTRA CODE TO THIS FILE */\n@import "a";\n//*\n@import "b";\n/* block */\n/*no-space block*/\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="mixed-2.scss"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0008_prettier_ignore_scss(self, prettier_binary):
        """Test: prettier-ignore.scss"""
        input_code = '\nfoo {\n  /* prettier-ignore */\n  thing:     foo;\n  -ms-thing: foo;\n}\n'
        expected = 'foo {\n  /* prettier-ignore */\n  thing:     foo;\n  -ms-thing: foo;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="prettier-ignore.scss"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0009_trailing_star_slash_scss(self, prettier_binary):
        """Test: trailing_star_slash.scss"""
        input_code = '@media (max-width: 1) {}\na {\n  // element.style */\n}\n'
        expected = '@media (max-width: 1) {\n}\na {\n  // element.style */\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="trailing_star_slash.scss"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestConfiguration:
    """Tests for configuration formatting."""

    def test_0000_use_scss(self, prettier_binary):
        """Test: use.scss"""
        input_code = '@use "@fylgja/base" with (\n  $family-main: (\n  Rubik,\n    Roboto,\n    system-ui,\n    sans-serif,\n  ),\n  $font-weight: 350,\n  $h1-font-weight: 500,\n  $h2-font-weight: 500,\n  $h3-font-weight: 500\n);\n\n@use \'library\' with (\n  $black: #222,\n  $border-radius: 0.1rem\n);\n'
        expected = '@use "@fylgja/base" with (\n  $family-main: (\n    Rubik,\n    Roboto,\n    system-ui,\n    sans-serif\n  ),\n  $font-weight: 350,\n  $h1-font-weight: 500,\n  $h2-font-weight: 500,\n  $h3-font-weight: 500\n);\n\n@use "library" with (\n  $black: #222,\n  $border-radius: 0.1rem\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="use.scss", trailingComma="none"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestDirectives:
    """Tests for directives formatting."""

    def test_0000_test_3021_scss(self, prettier_binary):
        """Test: 3021.scss"""
        input_code = '@warn "Warn (#{$message}).";\n@warn  "Warn (#{$message}).";\n@warn   "Warn (#{$message}).";\n@warn #{$message};\n@warn "Very long long long long long long long long long long long long long line (#{$message}).";\n@warn\n  "Very long long long long long long long long long long long long long line (#{$message}).";\n@error "Error (#{$message}).";\n@error  "Error (#{$message}).";\n@error   "Error (#{$message}).";\n@error #{$message};\n@error "Very long long long long long long long long long long long long long line Error (#{$message}).";\n@error\n  "Very long long long long long long long long long long long long long line Error (#{$message}).";\n\n'
        expected = '@warn "Warn (#{$message}).";\n@warn "Warn (#{$message}).";\n@warn "Warn (#{$message}).";\n@warn #{$message};\n@warn "Very long long long long long long long long long long long long long line (#{$message}).";\n@warn "Very long long long long long long long long long long long long long line (#{$message}).";\n@error "Error (#{$message}).";\n@error "Error (#{$message}).";\n@error "Error (#{$message}).";\n@error #{$message};\n@error "Very long long long long long long long long long long long long long line Error (#{$message}).";\n@error "Very long long long long long long long long long long long long long line Error (#{$message}).";\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="3021.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_directives_scss(self, prettier_binary):
        """Test: directives.scss"""
        input_code = '@qux .foo\n// .bar \n\n{}\n'
        expected = '@qux .foo\n// .bar\n{\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="directives.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestEscape:
    """Tests for escape formatting."""

    def test_0000_test_4149_scss(self, prettier_binary):
        """Test: 4149.scss"""
        input_code = '@media only screen and (max-width: 767px) {\n  @include widths(2 3 4, \\@small);\n}\n\n$widths-breakpoint-separator: \\@small;\n'
        expected = '@media only screen and (max-width: 767px) {\n  @include widths(2 3 4, \\@small);\n}\n\n$widths-breakpoint-separator: \\@small;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="4149.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestFlag:
    """Tests for flag formatting."""

    def test_0000_test_2799_scss(self, prettier_binary):
        """Test: 2799.scss"""
        input_code = '$default: #111111 !default;\n$default: #111111   !default;\n$default: #111111\n!default;\n$default: "very-long-long-long-long-long-long-long-long-long-long-long-value" !default;\n$default: "very-long-long-long-long-long-long-long-long-long-long-long-value"   !default;\n$default: "very-long-long-long-long-long-long-long-long-long-long-long-value"\n!default;\n\n$global: #111111 !global;\n$global: #111111   !global;\n$global: #111111\n!global;\n$global: "very-long-long-long-long-long-long-long-long-long-long-long-value" !global;\n$global: "very-long-long-long-long-long-long-long-long-long-long-long-value"   !global;\n$global: "very-long-long-long-long-long-long-long-long-long-long-long-value"\n!global;\n'
        expected = '$default: #111111 !default;\n$default: #111111 !default;\n$default: #111111 !default;\n$default: "very-long-long-long-long-long-long-long-long-long-long-long-value" !default;\n$default: "very-long-long-long-long-long-long-long-long-long-long-long-value" !default;\n$default: "very-long-long-long-long-long-long-long-long-long-long-long-value" !default;\n\n$global: #111111 !global;\n$global: #111111 !global;\n$global: #111111 !global;\n$global: "very-long-long-long-long-long-long-long-long-long-long-long-value" !global;\n$global: "very-long-long-long-long-long-long-long-long-long-long-long-value" !global;\n$global: "very-long-long-long-long-long-long-long-long-long-long-long-value" !global;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="2799.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestFunction:
    """Tests for function formatting."""

    def test_0000_test_3748_scss(self, prettier_binary):
        """Test: 3748.scss"""
        input_code = '.card-column-simple {\n  @include breakpoint( getBp( md ) ) {\n    padding: $spacing_content-sm $spacing_content-md;\n  }\n\n  @include breakpoint (getBp(md)) {\n    &:nth-child(2n + 3) {\n      clear: both;\n    }\n  }\n\n  @include breakpoint (getBp(xl)) {\n    &:nth-child(2n + 3) {\n      clear: none;\n    }\n    &:nth-child(3n + 4) {\n      clear: both;\n    }\n  }\n}\n'
        expected = '.card-column-simple {\n  @include breakpoint(getBp(md)) {\n    padding: $spacing_content-sm $spacing_content-md;\n  }\n\n  @include breakpoint(getBp(md)) {\n    &:nth-child(2n + 3) {\n      clear: both;\n    }\n  }\n\n  @include breakpoint(getBp(xl)) {\n    &:nth-child(2n + 3) {\n      clear: none;\n    }\n    &:nth-child(3n + 4) {\n      clear: both;\n    }\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="3748.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_test_5636_scss(self, prettier_binary):
        """Test: 5636.scss"""
        input_code = '// #5636\ndiv {\n  margin: - pow(2, 2) * 100px;\n}\n'
        expected = '// #5636\ndiv {\n  margin: - pow(2, 2) * 100px;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="5636.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_test_15369_scss(self, prettier_binary):
        """Test: 15369.scss"""
        input_code = 'div {\n  margin: -double(-double(1em));\n  margin: -double(- double(1em));\n  margin: - double(-double(1em));\n}\n\n@function -double($value) {\n  @return $value * 2;\n}\n'
        expected = 'div {\n  margin: -double(-double(1em));\n  margin: -double(- double(1em));\n  margin: - double(-double(1em));\n}\n\n@function -double($value) {\n  @return $value * 2;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="15369.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_arbitrary_arguments_scss(self, prettier_binary):
        """Test: arbitrary-arguments.scss"""
        input_code = 'body {\n  test: foo(return-list($list)...);\n}\nbody {\n  test: foo(bar($list)...);\n}\nbody {\n  test: foo($list...);\n}\n@mixin syntax-colors($args...) {\n  @debug meta.keywords($args);\n  // (string: #080, comment: #800, variable: $60b)\n\n  @each $name, $color in meta.keywords($args) {\n    pre span.stx-#{$name} {\n      color: $color;\n    }\n  }\n}\n$form-selectors: "input.name", "input.address", "input.zip" !default;\n@include order(150px, $form-selectors...);\n@mixin linear-gradient($direction, $gradients...) {\n  background-color: nth($gradients, 1);\n  background-image: linear-gradient($direction, $gradients...);\n}\n$parameters: (\n  \'c\': \'kittens\',\n  \'a\': true,\n  \'b\': 42\n);\n$value: dummy($parameters...);\n\nbody {\n  background-color: rgba(50, 50, 50, 50);\n  background-color: rgba(50 50 50 50...);\n  background-color: rgba(50 50 .50 50...);\n  background-color: rgba(50 50 50. .50...);\n  // Input is not technically valid ( output is ), but still nice to know that the `.` gets dropped as it would for `50.`\n  background-color: rgba(50 50 50 50....);\n  width: min(50px 20px 30px...);\n}\n'
        expected = 'body {\n  test: foo(return-list($list)...);\n}\nbody {\n  test: foo(bar($list)...);\n}\nbody {\n  test: foo($list...);\n}\n@mixin syntax-colors($args...) {\n  @debug meta.keywords($args);\n  // (string: #080, comment: #800, variable: $60b)\n\n  @each $name, $color in meta.keywords($args) {\n    pre span.stx-#{$name} {\n      color: $color;\n    }\n  }\n}\n$form-selectors: "input.name", "input.address", "input.zip" !default;\n@include order(150px, $form-selectors...);\n@mixin linear-gradient($direction, $gradients...) {\n  background-color: nth($gradients, 1);\n  background-image: linear-gradient($direction, $gradients...);\n}\n$parameters: (\n  "c": "kittens",\n  "a": true,\n  "b": 42,\n);\n$value: dummy($parameters...);\n\nbody {\n  background-color: rgba(50, 50, 50, 50);\n  background-color: rgba(50 50 50 50...);\n  background-color: rgba(50 50 0.5 50...);\n  background-color: rgba(50 50 50 0.5...);\n  // Input is not technically valid ( output is ), but still nice to know that the `.` gets dropped as it would for `50.`\n  background-color: rgba(50 50 50 50...);\n  width: min(50px 20px 30px...);\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="arbitrary-arguments.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_arbitrary_arguments_comment_scss(self, prettier_binary):
        """Test: arbitrary-arguments-comment.scss"""
        input_code = '@include bar (\n    rgba(\n    50 \n    50 \n    .50 \n    50            ...\n    // comment\n  )\n)\n'
        expected = '@include bar(\n  rgba(\n    50 50 0.5 50... // comment\n  )\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="arbitrary-arguments-comment.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0005_function_in_url_scss(self, prettier_binary):
        """Test: function-in-url.scss"""
        input_code = "@function concat($strings...) {\n  $result: '';\n  @each $string in $strings {\n    $sum: $result + $string;\n  }\n  @return $result;\n}\n\na {\n backround: url(concat('http://', 'example.com', '/image.png'));\n}\n"
        expected = '@function concat($strings...) {\n  $result: "";\n  @each $string in $strings {\n    $sum: $result + $string;\n  }\n  @return $result;\n}\n\na {\n  backround: url(concat("http://", "example.com", "/image.png"));\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="function-in-url.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestInline_Url:
    """Tests for inline-url formatting."""

    def test_0000_inline_url_scss(self, prettier_binary):
        """Test: inline_url.scss"""
        input_code = '.stringContentIsNotModifiedEvenIfInvalid {\n  background: url(\'@images\');\n  background: url("$images");\n  background: url(\'/+0PX!/"\\a?~^[]{} $%#\');\n  background: url("/+0PX!/\'\\a?~^[]{} $%#");\n  background: url(\n    "whitespace-around-string"\n  );\n}\n\n.validUnquotedUrls {\n  background: url(\n    whitespace-around-string\n  );\n  background-image: url(/images/product/simple_product_manager/breadcrumb/chevron_right.png);\n  background-image: url(data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mO4/B8AAqgB0yr7dJgAAAAASUVORK5CYII=);\n  background-image: url(data:application/font-woff;charset=utf-8;base64,ThisIsNormalBut/+0ThisIsLowerCased);\n  background: url(data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mO4/B8AAqgB0yr7dJgAAAAASUVORK5CYII=) center center no-repeat;\n  background: url(data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20width=%229%22%20height=%229%22%3E%3Cpath%20d=%22M0%203h3%22%20stroke=%22red%22/%3E%3C/svg%3E);\n  offset-path: url(#path);\n  background: url(data/+0ThisShouldNotBeLowerCased);\n  background: url(https://foo/A*3I8oSY6AKRMAAAAAAAAAAABkARQnAQ);\n  background: url(https://example.com/some/quite,long,url,with,commas.jpg);\n  background: url(http://123.example.com);\n}\n@import url(https://fonts.googleapis.com/css?family=Roboto:100,300,400,500,700,900&display=swap);\n\n.validUnqotedUrlsThatAreParsedByLess {\n  background: url(@foo);\n}\n\n.validUnquotedUrlsThatAreParsedBySass {\n  background: url($foo);\n  background: url($foo+$bar);\n  background: url($foo*3);\n  background: url($foo/$bar);\n}\n\n.invalidUnquotedUrlsButWeParseThemAnyway {\n  background: url(--var(foo-bar,#dadce0));\n  -fb-sprite: url(fbglyph:cross-outline, fig-white);\n}\n\n.number {\n  background-image: url(http://123.com);\n  background: url(path/to/123.jpg);\n  background: url(#123.foo);\n  background: no-repeat center/80% url(http://123.com);\n  background: no-repeat center/80% url(path/to/123.jpg);\n  background: no-repeat center/80% url(#123.foo);\n}\n'
        expected = '.stringContentIsNotModifiedEvenIfInvalid {\n  background: url("@images");\n  background: url("$images");\n  background: url(\'/+0PX!/"\\a?~^[]{} $%#\');\n  background: url("/+0PX!/\'\\a?~^[]{} $%#");\n  background: url("whitespace-around-string");\n}\n\n.validUnquotedUrls {\n  background: url(whitespace-around-string);\n  background-image: url(/images/product/simple_product_manager/breadcrumb/chevron_right.png);\n  background-image: url(data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mO4/B8AAqgB0yr7dJgAAAAASUVORK5CYII=);\n  background-image: url(data:application/font-woff;charset=utf-8;base64,ThisIsNormalBut/+0ThisIsLowerCased);\n  background: url(data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mO4/B8AAqgB0yr7dJgAAAAASUVORK5CYII=)\n    center center no-repeat;\n  background: url(data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20width=%229%22%20height=%229%22%3E%3Cpath%20d=%22M0%203h3%22%20stroke=%22red%22/%3E%3C/svg%3E);\n  offset-path: url(#path);\n  background: url(data/+0ThisShouldNotBeLowerCased);\n  background: url(https://foo/A*3I8oSY6AKRMAAAAAAAAAAABkARQnAQ);\n  background: url(https://example.com/some/quite,long,url,with,commas.jpg);\n  background: url(http://123.example.com);\n}\n@import url(https://fonts.googleapis.com/css?family=Roboto:100,300,400,500,700,900&display=swap);\n\n.validUnqotedUrlsThatAreParsedByLess {\n  background: url(@foo);\n}\n\n.validUnquotedUrlsThatAreParsedBySass {\n  background: url($foo);\n  background: url($foo + $bar);\n  background: url($foo*3);\n  background: url($foo/$bar);\n}\n\n.invalidUnquotedUrlsButWeParseThemAnyway {\n  background: url(--var(foo-bar, #dadce0));\n  -fb-sprite: url(fbglyph:cross-outline, fig-white);\n}\n\n.number {\n  background-image: url(http://123.com);\n  background: url(path/to/123.jpg);\n  background: url(#123.foo);\n  background: no-repeat center/80% url(http://123.com);\n  background: no-repeat center/80% url(path/to/123.jpg);\n  background: no-repeat center/80% url(#123.foo);\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="inline_url.scss"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestMap:
    """Tests for map formatting."""

    def test_0000_test_2554_scss(self, prettier_binary):
        """Test: 2554.scss"""
        input_code = '$map: (key: value, other-key: other-value);\n$map: (key: value, other-key: other-value) !default;\n$map: (key: value, other-key: other-value)  !default;\n$map: (key: value, other-key: other-value)\n!default;\n$map:\n(key: value, other-key: other-value)\n!default;\n$map: ( key : value , other-key : other-value);\n$map: (  key  :  value  ,  other-key  :  other-value  );\n$map: (\n  key: value,\n  other-key: other-value\n);\n$map: (\nkey: value,\nother-key: other-value\n);\n$map: (\nkey\n:\nvalue,\nother-key\n:\nother-value\n);\n$map: (\nkey\n:\nvalue\n,\nother-key\n:\nother-value\n);\n$map: (very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-key: very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-value, very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-key: very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-value);\n$map: ( very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-key : very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-value , very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-key : very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-value );\n$map: (  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-key  :  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-value  ,  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-key: very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-value  );\n$map: (\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-key: very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-value,\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-key: very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-value\n);\n$map: (\nvery-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-key: very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-value,\nvery-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-key: very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-value\n);\n$map:\n(\nvery-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-key\n:\nvery-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-value\n,\nvery-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-key\n:\nvery-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-value\n);\n$map: (\n  key: (#d82d2d, #666),\n  other-key: (#52bf4a, #fff),\n  other-other-key: (#c23435, #fff)\n);\n$map: (\nkey: (#d82d2d, #666),\nother-key: (#52bf4a, #fff),\nother-other-key: (#c23435, #fff)\n);\n$map: (\n  key : ( #d82d2d , #666 ),\n  other-key : ( #52bf4a , #fff ),\n  other-other-key : ( #c23435 , #fff )\n);\n$map: (\n  key  : (  #d82d2d  ,  #666  )  ,\n  other-key  :  (  #52bf4a  ,  #fff  ),\n  other-other-key  :  (  #c23435  ,  #fff  )\n);\n$map: (\nkey\n:\n(\n#d82d2d,\n#666\n)\n,\nother-key\n:\n(\n#52bf4a,\n#fff\n)\n,\nother-other-key\n:\n(\n#c23435\n,\n#fff\n)\n);\n$map: map-merge($map, ($key: $value));\n$map: map-merge( $map , ( $key : $value ) );\n$map: map-merge(  $map  ,  (  $key  :  $value  )  );\n$map: map-merge(\n  $map,\n  ($key:  $value)\n);\n$map: map-merge(\n$map,\n($key:  $value)\n);\n$map:\nmap-merge(\n$map\n,\n(\n$key\n:\n$value\n)\n);\n'
        expected = '$map: (\n  key: value,\n  other-key: other-value\n);\n$map: (\n  key: value,\n  other-key: other-value\n) !default;\n$map: (\n  key: value,\n  other-key: other-value\n) !default;\n$map: (\n  key: value,\n  other-key: other-value\n) !default;\n$map: (\n  key: value,\n  other-key: other-value\n) !default;\n$map: (\n  key: value,\n  other-key: other-value\n);\n$map: (\n  key: value,\n  other-key: other-value\n);\n$map: (\n  key: value,\n  other-key: other-value\n);\n$map: (\n  key: value,\n  other-key: other-value\n);\n$map: (\n  key: value,\n  other-key: other-value\n);\n$map: (\n  key: value,\n  other-key: other-value\n);\n$map: (\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-key:\n    very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-value,\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-key:\n    very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-value\n);\n$map: (\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-key:\n    very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-value,\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-key:\n    very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-value\n);\n$map: (\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-key:\n    very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-value,\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-key:\n    very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-value\n);\n$map: (\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-key:\n    very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-value,\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-key:\n    very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-value\n);\n$map: (\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-key:\n    very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-value,\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-key:\n    very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-value\n);\n$map: (\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-key:\n    very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-value,\n  very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-key:\n    very-very-very-very-very-very-very-very-very-very-very-very-very-very-very-verylong-other-value\n);\n$map: (\n  key: (\n    #d82d2d,\n    #666\n  ),\n  other-key: (\n    #52bf4a,\n    #fff\n  ),\n  other-other-key: (\n    #c23435,\n    #fff\n  )\n);\n$map: (\n  key: (\n    #d82d2d,\n    #666\n  ),\n  other-key: (\n    #52bf4a,\n    #fff\n  ),\n  other-other-key: (\n    #c23435,\n    #fff\n  )\n);\n$map: (\n  key: (\n    #d82d2d,\n    #666\n  ),\n  other-key: (\n    #52bf4a,\n    #fff\n  ),\n  other-other-key: (\n    #c23435,\n    #fff\n  )\n);\n$map: (\n  key: (\n    #d82d2d,\n    #666\n  ),\n  other-key: (\n    #52bf4a,\n    #fff\n  ),\n  other-other-key: (\n    #c23435,\n    #fff\n  )\n);\n$map: (\n  key: (\n    #d82d2d,\n    #666\n  ),\n  other-key: (\n    #52bf4a,\n    #fff\n  ),\n  other-other-key: (\n    #c23435,\n    #fff\n  )\n);\n$map: map-merge(\n  $map,\n  (\n    $key: $value\n  )\n);\n$map: map-merge(\n  $map,\n  (\n    $key: $value\n  )\n);\n$map: map-merge(\n  $map,\n  (\n    $key: $value\n  )\n);\n$map: map-merge(\n  $map,\n  (\n    $key: $value\n  )\n);\n$map: map-merge(\n  $map,\n  (\n    $key: $value\n  )\n);\n$map: map-merge(\n  $map,\n  (\n    $key: $value\n  )\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="2554.scss", trailingComma="none"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_test_3235_scss(self, prettier_binary):
        """Test: 3235.scss"""
        input_code = 'a {\n  transition-timing-function: func1(\n      func2(\n          func3(\n              "veryVeryVeryVeryVeryLongValue",\n              "veryVeryVeryVeryVeryLongValue",\n              "veryVeryVeryVeryVeryLongValue",\n              "veryVeryVeryVeryVeryLongValue",\n          ),\n          "veryVeryVeryVeryVeryLongValue",\n          "veryVeryVeryVeryVeryLongValue",\n          "veryVeryVeryVeryVeryLongValue",\n      ),\n      "veryVeryVeryVeryVeryLongValue",\n      "veryVeryVeryVeryVeryLongValue",\n      func3(\n          "veryVeryVeryVeryVeryLongValue",\n          "veryVeryVeryVeryVeryLongValue",\n          "veryVeryVeryVeryVeryLongValue",\n          "veryVeryVeryVeryVeryLongValue"\n      )\n  );\n}\n\n$empty-map: ();\n$empty-nested-map: (\nnested-key: (empty-key: (color: red)),\nempty-key: (),\nempty-key: (),\nempty-key: ()\n);\n\n$o-grid-default-config: (\ncolumns: 12,\ngutter: 10px,\nmin-width: 240px,\nmax-width: 1330px,\nlayouts: (\nS:  370px,\nM:  610px,\nL:  850px,\nXL: 1090px\n),\nfluid: true,\ndebug: false,\nfixed-layout: M,\nenhanced-experience: true\n);\n\n$a: ();\n$b: unquote(\'\');\n$c: null;\n$d: (null);\n\n$threads-properties: map-merge($threads-properties,  ($border-label: ()));\n$o-grid-default-config: (layouts: (S:  370px));\n\n$map: (\nkey: (value),\nother-key: (key: other-other-value)\n);\n'
        expected = 'a {\n  transition-timing-function: func1(\n    func2(\n      func3(\n        "veryVeryVeryVeryVeryLongValue",\n        "veryVeryVeryVeryVeryLongValue",\n        "veryVeryVeryVeryVeryLongValue",\n        "veryVeryVeryVeryVeryLongValue"\n      ),\n      "veryVeryVeryVeryVeryLongValue",\n      "veryVeryVeryVeryVeryLongValue",\n      "veryVeryVeryVeryVeryLongValue"\n    ),\n    "veryVeryVeryVeryVeryLongValue",\n    "veryVeryVeryVeryVeryLongValue",\n    func3(\n      "veryVeryVeryVeryVeryLongValue",\n      "veryVeryVeryVeryVeryLongValue",\n      "veryVeryVeryVeryVeryLongValue",\n      "veryVeryVeryVeryVeryLongValue"\n    )\n  );\n}\n\n$empty-map: ();\n$empty-nested-map: (\n  nested-key: (\n    empty-key: (\n      color: red\n    )\n  ),\n  empty-key: (),\n  empty-key: (),\n  empty-key: ()\n);\n\n$o-grid-default-config: (\n  columns: 12,\n  gutter: 10px,\n  min-width: 240px,\n  max-width: 1330px,\n  layouts: (\n    S: 370px,\n    M: 610px,\n    L: 850px,\n    XL: 1090px\n  ),\n  fluid: true,\n  debug: false,\n  fixed-layout: M,\n  enhanced-experience: true\n);\n\n$a: ();\n$b: unquote("");\n$c: null;\n$d: (null);\n\n$threads-properties: map-merge(\n  $threads-properties,\n  (\n    $border-label: ()\n  )\n);\n$o-grid-default-config: (\n  layouts: (\n    S: 370px\n  )\n);\n\n$map: (\n  key: (\n    value\n  ),\n  other-key: (\n    key: other-other-value\n  )\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="3235.scss", trailingComma="none"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_test_15193_scss(self, prettier_binary):
        """Test: 15193.scss"""
        input_code = "$foo: (\n    'property1': (),\n    // comment 1\n    // comment 2\n\n    'property2': 1,\n    /** comment 1 */\n    /* comment 2 */\n);\n"
        expected = '$foo: (\n  "property1": (),\n  // comment 1\n  // comment 2\n  "property2": 1,\n  /** comment 1 */ /* comment 2 */\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="15193.scss", trailingComma="none"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_comment_scss(self, prettier_binary):
        """Test: comment.scss"""
        input_code = '$map: (\n  /* comment */\n  key1: value,\n\n  // comment\n  key2: value,\n\n  /* comment */ /* comment */\n  key3: value,\n\n  /* comment */\n  key4: (\n    key: value,\n    key: value,\n    key: value,\n    key: value,\n    key: value,\n  ),\n);\n'
        expected = '$map: (\n  /* comment */ key1: value,\n\n  // comment\n  key2: value,\n\n  /* comment */ /* comment */ key3: value,\n\n  /* comment */\n  key4: (\n      key: value,\n      key: value,\n      key: value,\n      key: value,\n      key: value\n    )\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="comment.scss", trailingComma="none"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_key_values_scss(self, prettier_binary):
        """Test: key-values.scss"""
        input_code = "$map: (\n  ('key': 'value', 'key': 'value','key': 'value','key': 'value','key': 'value',):\n  ('key': 'value',),\n  ('key': 'value', 'key': 'value','key': 'value','key': 'value','key': 'value',):\n  ('list'),\n  ('list', 'list', 'list', 'list', 'list', 'list', 'list', 'list', 'list', 'list'):\n  ('list'),\n  ('list', 'list', 'list', 'list', 'list', 'list', 'list', 'list', 'list', 'list'):\n  ('key': 'value',),\n  ('key': 'value', 'key': 'value','key': 'value','key': 'value','key': 'value',):\n  1,\n);\n"
        expected = '$map: (\n  (\n    "key": "value",\n    "key": "value",\n    "key": "value",\n    "key": "value",\n    "key": "value"\n  ): (\n      "key": "value"\n    ),\n  (\n    "key": "value",\n    "key": "value",\n    "key": "value",\n    "key": "value",\n    "key": "value"\n  ): (\n      "list"\n    ),\n  (\n    "list",\n    "list",\n    "list",\n    "list",\n    "list",\n    "list",\n    "list",\n    "list",\n    "list",\n    "list"\n  ): (\n      "list"\n    ),\n  (\n    "list",\n    "list",\n    "list",\n    "list",\n    "list",\n    "list",\n    "list",\n    "list",\n    "list",\n    "list"\n  ): (\n      "key": "value"\n    ),\n  (\n    "key": "value",\n    "key": "value",\n    "key": "value",\n    "key": "value",\n    "key": "value"\n  ): 1\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="key-values.scss", trailingComma="none"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestMap_Function_Argument:
    """Tests for map_function-argument formatting."""

    def test_0000_functional_argument_scss(self, prettier_binary):
        """Test: functional-argument.scss"""
        input_code = '//simple test\n$display-breakpoints: map-deep-merge(\n  (\n    "print-only": "only print",\n    "screen-only": "only screen",\n    "xs-only": "only screen and (max-width: #{map-get($grid-breakpoints, "sm") - 1})",\n    "sm-only": "only screen and (min-width: #{map-get($grid-breakpoints, "sm")}) and (max-width: #{map-get($grid-breakpoints, "md") - 1})",\n  ),\n  $display-breakpoints\n);\n\n\n//list test\n@each\n$size\nin\n$sizes {\n.icon\n#{$size}\n{\nborder\n:\n"#{$size + "px"}"\nsolid\nred;\n}\n}\n\n@each\n$size\nin\n$sizes {\n.icon-#{$size}\n{\nborder\n:\n"#{$size + "px"}"\nsolid\nred;\n}\n}\n\n//map test\n$font-weights\n:\n("regular": 400\n,\n"medium": 500,\n"bold":\n700);\n@each\n$name,\n$boldness\nin\n$icons {\n.text\n#{\n$name\n} {\ncolor: red;\nfont-weight:\n"#{$boldness}"\n}\n}\n\n$font-weights\n:\n("regular": 400\n,\n"medium": 500,\n"bold":\n700);\n@each\n$name,\n$boldness\nin\n$icons {\n.text-#{\n$name\n} {\ncolor: red;\nfont-weight:\n"#{$boldness}"\n}\n}\n'
        expected = '//simple test\n$display-breakpoints: map-deep-merge(\n  (\n    "print-only": "only print",\n    "screen-only": "only screen",\n    "xs-only":\n      "only screen and (max-width: #{map-get($grid-breakpoints, "sm") - 1})",\n    "sm-only":\n      "only screen and (min-width: #{map-get($grid-breakpoints, "sm")}) and (max-width: #{map-get($grid-breakpoints, "md") - 1})",\n  ),\n  $display-breakpoints\n);\n\n//list test\n@each $size in $sizes {\n  .icon #{$size} {\n    border: "#{$size + "px"}" solid red;\n  }\n}\n\n@each $size in $sizes {\n  .icon-#{$size} {\n    border: "#{$size + "px"}" solid red;\n  }\n}\n\n//map test\n$font-weights: (\n  "regular": 400,\n  "medium": 500,\n  "bold": 700,\n);\n@each $name, $boldness in $icons {\n  .text #{ $name } {\n    color: red;\n    font-weight: "#{$boldness}";\n  }\n}\n\n$font-weights: (\n  "regular": 400,\n  "medium": 500,\n  "bold": 700,\n);\n@each $name, $boldness in $icons {\n  .text-#{ $name } {\n    color: red;\n    font-weight: "#{$boldness}";\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="functional-argument.scss"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestMath:
    """Tests for math formatting."""

    def test_0000_test_3945_scss(self, prettier_binary):
        """Test: 3945.scss"""
        input_code = '\n.foo {\n  prop: -($grid-gutter-width / 2);\n  prop1: -(  $grid-gutter-width  /  2  );\n  prop2: -$grid-gutter-width / 2;\n  prop3: +($grid-gutter-width / 2);\n  prop4: 10px/8px; /* Plain CSS, no division */\n  prop5: $width / 2; /* Uses a variable, does division */\n  prop6: round(1.5) / 2; /* Uses a function, does division */\n  prop7: (500px / 2); /* Uses parentheses, does division */\n  prop8: 5px + 8px / 2px; //* Uses +, does division */\n  prop9: (italic bold 10px/8px); /* In a list, parentheses don\'t count */\n  prop10: #010203 + #040506;\n  prop11: #010203 * 2;\n  prop12: rgba(255, 0, 0, 0.75) + rgba(0, 255, 0, 0.75);\n  prop13: progid:DXImageTransform.Microsoft.gradient(enabled=\'false\', startColorstr=\'#{ie-hex-str($green)}\', endColorstr=\'#{ie-hex-str($translucent-red)}\');\n  prop14: e + -resize;\n  prop15: sans- + "serif";\n  prop16: 1em + (2em * 3);\n  prop17: rotate(-2deg);\n  prop18:  rotate(  -2deg  )  ;\n  _:_;\n  prop19: 10 - ($grid-gutter-width / 2);\n  prop20: 10 + -($grid-gutter-width / 2);\n  prop21:  10  +  -  (  $grid-gutter-width  /  2  )  ;\n  prop22: - ( $grid-gutter-width / 2 ) ;\n  prop23:  -  (  $grid-gutter-width  /  2  )  ;\n  prop24: -$grid-gutter-width;\n  prop25: + ( $grid-gutter-width / 2 ) ;\n  prop26:  +  (  $grid-gutter-width  /  2  )  ;\n  prop27: +$grid-gutter-width;\n  prop28: --($grid-gutter-width / 2);\n  prop28: ++($grid-gutter-width / 2);\n  prop29:  rotate(  -  2deg  )  ;\n}\n\n$last:nth($juggler,length($juggler));\n$x:if($last%2==0,1/2,3/2);\n$new:pow($last,$x);\n$sequence:1,1 1,2 1,1 2 1 1, 1 1 1 2 2 1;\n$new-entry:();\n$new-entry : ( ) ;\n$new-entry  :  (  )  ;\n$new-entry\n:\n(\n)\n;\n\nbody:before {\n  content: quote(to-string(fibonacci(100), \' \\A \'));\n  white-space: pre-wrap;\n}\n\nwidth: ((100% - (($numPerRow - 1) * $margin)) / $numPerRow);\nwidth\n:\n(\n(\n100%\n-\n(\n(\n$numPerRow\n-\n1\n)\n*\n$margin\n)\n)\n/\n$numPerRow\n)\n;\n\na:nth-child(#{$numPerRow}n) {\n  margin-right: 0;\n  margin-bottom: 0;\n}\n\n@function em($pixels, $context: $browser-context) {\n  @return #{ $pixels / $context }em\n}\n\n.navigation {\n  @extend %updated-#{$flag};\n  @extend .selected-#{$flag};\n  @extend %#{$item};\n}\n\n.icon-#{$icon-name} {\n  background-image: \'/images/#{$icon-name}.svg\';\n}\n\n$extmods:(eot:"?",svg:"#" + str-replace($name," ","_"));\n\n@mixin keyframes {@-moz-keyframes{@content;}@-webkit-keyframes{@content;}}\n\n@function gcd($a,$b){\n  // From: http://rosettacode.org/wiki/Greatest_common_divisor#JavaScript\n  @if ($b != 0) {\n    @return gcd($b,$a % $b);\n  }@else{\n    @return abs($a);\n  }\n}\n\n$colors: (\nprimary: (\nbase: #00abc9,\nlight: #daf1f6,\ndark: #12799a\n),\nsecondary: (\nbase: #424d55,\nlight: #ccc,\nlightest: #efefef,\ndark: #404247\n),\nsuccess: (\nbase: #bbd33e,\nlight: #eaf0c6\n)\n);\n\n@function color($color, $tone: "base") {\n@return map-get(map-get($colors, $color), $tone);\n}\n'
        expected = '.foo {\n  prop: -($grid-gutter-width / 2);\n  prop1: -($grid-gutter-width / 2);\n  prop2: -$grid-gutter-width / 2;\n  prop3: +($grid-gutter-width / 2);\n  prop4: 10px/8px; /* Plain CSS, no division */\n  prop5: $width / 2; /* Uses a variable, does division */\n  prop6: round(1.5) / 2; /* Uses a function, does division */\n  prop7: (500px / 2); /* Uses parentheses, does division */\n  prop8: 5px + 8px / 2px; //* Uses +, does division */\n  prop9: (italic bold 10px/8px); /* In a list, parentheses don\'t count */\n  prop10: #010203 + #040506;\n  prop11: #010203 * 2;\n  prop12: rgba(255, 0, 0, 0.75) + rgba(0, 255, 0, 0.75);\n  prop13: progid:DXImageTransform.Microsoft.gradient(enabled=\'false\', startColorstr=\'#{ie-hex-str($green)}\', endColorstr=\'#{ie-hex-str($translucent-red)}\');\n  prop14: e + -resize;\n  prop15: sans- + "serif";\n  prop16: 1em + (2em * 3);\n  prop17: rotate(-2deg);\n  prop18: rotate(-2deg);\n  _: _;\n  prop19: 10 - ($grid-gutter-width / 2);\n  prop20: 10 + -($grid-gutter-width / 2);\n  prop21: 10 + -($grid-gutter-width / 2);\n  prop22: -($grid-gutter-width / 2);\n  prop23: -($grid-gutter-width / 2);\n  prop24: -$grid-gutter-width;\n  prop25: +($grid-gutter-width / 2);\n  prop26: +($grid-gutter-width / 2);\n  prop27: +$grid-gutter-width;\n  prop28: --($grid-gutter-width / 2);\n  prop28: ++($grid-gutter-width / 2);\n  prop29: rotate(-2deg);\n}\n\n$last: nth($juggler, length($juggler));\n$x: if($last%2==0, 1/2, 3/2);\n$new: pow($last, $x);\n$sequence:\n  1,\n  1 1,\n  2 1,\n  1 2 1 1,\n  1 1 1 2 2 1;\n$new-entry: ();\n$new-entry: ();\n$new-entry: ();\n$new-entry: ();\n\nbody:before {\n  content: quote(to-string(fibonacci(100), " \\A "));\n  white-space: pre-wrap;\n}\n\nwidth: ((100% - (($numPerRow - 1) * $margin)) / $numPerRow);\nwidth: ((100% - (($numPerRow - 1) * $margin)) / $numPerRow);\n\na:nth-child(#{$numPerRow}n) {\n  margin-right: 0;\n  margin-bottom: 0;\n}\n\n@function em($pixels, $context: $browser-context) {\n  @return #{$pixels / $context}em;\n}\n\n.navigation {\n  @extend %updated-#{$flag};\n  @extend .selected-#{$flag};\n  @extend %#{$item};\n}\n\n.icon-#{$icon-name} {\n  background-image: "/images/#{$icon-name}.svg";\n}\n\n$extmods: (\n  eot: "?",\n  svg: "#" + str-replace($name, " ", "_")\n);\n\n@mixin keyframes {\n  @-moz-keyframes {\n    @content;\n  }\n  @-webkit-keyframes {\n    @content;\n  }\n}\n\n@function gcd($a, $b) {\n  // From: http://rosettacode.org/wiki/Greatest_common_divisor#JavaScript\n  @if ($b != 0) {\n    @return gcd($b, $a % $b);\n  } @else {\n    @return abs($a);\n  }\n}\n\n$colors: (\n  primary: (\n    base: #00abc9,\n    light: #daf1f6,\n    dark: #12799a\n  ),\n  secondary: (\n    base: #424d55,\n    light: #ccc,\n    lightest: #efefef,\n    dark: #404247\n  ),\n  success: (\n    base: #bbd33e,\n    light: #eaf0c6\n  )\n);\n\n@function color($color, $tone: "base") {\n  @return map-get(map-get($colors, $color), $tone);\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="3945.scss", trailingComma="none"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestMixin:
    """Tests for mixin formatting."""

    def test_0000_test_4635_scss(self, prettier_binary):
        """Test: 4635.scss"""
        input_code = '\n@mixin placeholder {\n  &::placeholder {@content}\n}\n\n.container {\n  @include placeholder {\n    color: $color-silver;\n  }\n}\n'
        expected = '@mixin placeholder {\n  &::placeholder {\n    @content;\n  }\n}\n\n.container {\n  @include placeholder {\n    color: $color-silver;\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="4635.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_test_5208_scss(self, prettier_binary):
        """Test: 5208.scss"""
        input_code = '// Ignore escape "\\" in SCSS mixins\n@mixin margin-bottom-1\\/3 {\n  margin-bottom: 0.8rem;\n}\n\nlabel {\n  @include margin-bottom-1\\/3;\n}\n'
        expected = '// Ignore escape "\\" in SCSS mixins\n@mixin margin-bottom-1\\/3 {\n  margin-bottom: 0.8rem;\n}\n\nlabel {\n  @include margin-bottom-1\\/3;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="5208.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_test_5636_scss(self, prettier_binary):
        """Test: 5636.scss"""
        input_code = '.foo {\n  @include transition(min-height ($spacer/2) ease-in-out);\n}\n\n.bar {\n  @include transition(min-height, $spacer/2, ease-in-out);\n}\n'
        expected = '.foo {\n  @include transition(min-height ($spacer/2) ease-in-out);\n}\n\n.bar {\n  @include transition(min-height, $spacer/2, ease-in-out);\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="5636.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestNo_Semicolon:
    """Tests for no-semicolon formatting."""

    def test_0000_include_scss(self, prettier_binary):
        """Test: include.scss"""
        input_code = '@mixin foo() {\n  a {\n    color: #f99;\n  }\n}\n\n@include foo() /* comment*/\n'
        expected = '@mixin foo() {\n  a {\n    color: #f99;\n  }\n}\n\n@include foo(); /* comment*/\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="include.scss"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_url_scss(self, prettier_binary):
        """Test: url.scss"""
        input_code = '@import ur\n  l(//fonts.googleapis.com/css?family=Open+Sans:400,400italic);\n'
        expected = '@import ur\n  l(; //fonts.googleapis.com/css?family=Open+Sans:400,400italic);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="url.scss"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestQuotes:
    """Tests for quotes formatting."""

    def test_0000_escape_in_string_scss(self, prettier_binary):
        """Test: escape-in-string.scss"""
        input_code = '$description: "Lorem ipsum dolor sit \\"amet\\", consectetur adipiscing elit, " +\n  "sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.";\n'
        expected = '$description: \'Lorem ipsum dolor sit "amet", consectetur adipiscing elit, \' +\n  \'sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.\';\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="escape-in-string.scss", singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_forward_with_scss(self, prettier_binary):
        """Test: forward-with.scss"""
        input_code = "@forward 'foo.scss' with ($components: red);\n"
        expected = "@forward 'foo.scss' with (\n  $components: red\n);\n"

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="forward-with.scss", singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_quotes_scss(self, prettier_binary):
        """Test: quotes.scss"""
        input_code = '@use "library";\n\n@use "library" with (\n  $black: #222,\n  $border-radius: 0.1rem,\n  $font-family: "Helvetica, sans-serif"\n);\n\n@use "library" as *;\n\n@use "library" as f;\n\n@use "sass:map";\n\n@forward "library";\n\n@forward "library" show border, $border-color;\n\n@forward "library" hide gradient;\n\n@forward "library" as btn-*;\n\n@forward "library" as btn*;\n'
        expected = "@use 'library';\n\n@use 'library' with (\n  $black: #222,\n  $border-radius: 0.1rem,\n  $font-family: 'Helvetica, sans-serif'\n);\n\n@use 'library' as *;\n\n@use 'library' as f;\n\n@use 'sass:map';\n\n@forward 'library';\n\n@forward 'library' show border, $border-color;\n\n@forward 'library' hide gradient;\n\n@forward 'library' as btn-*;\n\n@forward 'library' as btn*;\n"

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="quotes.scss", singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestScss:
    """Tests for scss formatting."""

    def test_0000_test_3757_scss(self, prettier_binary):
        """Test: 3757.scss"""
        input_code = '$buttonConfig: "save" 50px, \'cancel\' 50px, "help" 100PX;\n\n$locale: "en_us";\nhtml[lang=#{$locale}] {\n  font-size: 10px;\n}\n$alertClass: "error";\np.message-#{$alertClass} {\n  color: red;\n}\n$mediumBreakpoint: 768px;\n@media (max-width: #{$mediumBreakpoint}) {\n  a {\n    font-size: 18px;\n  }\n}\n\np {\n  @media (max-width: 768px) {\n    font-size: 150%;\n\n    @media (orientation: landscape) {\n        line-height: 75%;\n    }\n  }\n}\n\n.popularAnimal {\n    background: gray;\n}\n.GoodBoy {\n    color: green;\n}\n.dog {\n  @extend .popularAnimal;\n  @extend .GoodBoy;\n  color: white;\n}\n\n%animal {\n  background: gray;\n}\n.cat {\n  @extend %animal;\n  color: white;\n}\n.dog {\n  @extend %animal;\n  color: black;\n}\n\n%mfw-standing-out {\n  font-size: 150%;\n  font-style: italic;\n  padding: 25px;\n}\n%mfwSlightlyShadowed {\n  @include box-shadow(black 2px 2px 10px); // from Compass\n}\n%MFWRounded {\n  @include border-radius(25px); // from Compass\n}\n#join-button {\n  @extend %mfw-standing-out;\n  @extend %mfwSlightlyShadowed;\n  @extend %MFWRounded;\n  background: green;\n  color: white;\n}\n\na {\n  &:hover {\n    color: red;\n  }\n}\np {\n  body.no-touch & {\n    display: none;\n  }\n}\n.foo.bar .baz.bang, .bip.qux {\n  $selector: &;\n}\n@mixin does-parent-exist {\n  @if & {\n    &:hover {\n      color: red;\n    }\n  } @else {\n    a {\n      color: red;\n    }\n  }\n}\n\np {\n  @if 1 + 1 == 2 {\n    border: 1px solid;\n  }\n  @if 5 < 3 {\n    border: 2px dotted;\n  }\n  @if null {\n    border: 3px double;\n  }\n}\n\n$mosterType: monster;\np {\n  @if $mosterType == ocean {\n    color: blue;\n  } @else if $mosterType == matador {\n    color: red;\n  } @else if $mosterType == monster {\n    color: green;\n  } @else if $mosterType == nightKing {\n    color: green;\n  } @else if $mosterType == VeryWickedWolf {\n    color: green;\n  } @else {\n    color: black;\n  }\n}\n\n@for $i from 1 through 3 {\n  .item-#{$i} {\n    width: 2em * $i;\n  }\n}\n\n@each $animal in puma, sea-slug, cheerfulDog, BigSalamander, "string", \'another-string\', "camelCaseString", "PascalCaseString" {\n  .#{$animal}-icon {\n    background-image: url(\'/images/#{$animal}.png\');\n  }\n}\n\n$i: 6;\n@while $i > 0 {\n  .item-#{$i} {\n    width: 2em * $i;\n  }\n  $i: $i - 2;\n}\n\n@mixin cool-border($width: 10px, $coolStyle: \'solid\', $AwesomeColor: "black") {\n  border: $width $coolStyle $AwesomeColor;\n}\n\np {\n  @include cool-border(1px, "solid", $fff);\n}\np {\n  @include cool-border($width: 1px, $coolStyle: \'solid\', $AwesomeColor: #fff);\n}\np {\n  @include coolBorder();\n}\n\n@mixin coolBorder() {\n  border: 10px solid #fff;\n}\np {\n  @include coolBorder(1px, "solid", $fff);\n}\n\n@mixin CoolBorder() {\n  border: 10px solid #fff;\n}\np {\n  @include CoolBorder(1px, "solid", $fff);\n}\n\n@mixin box-shadow($shadows...) {\n  -moz-box-shadow: $shadows;\n  -webkit-box-shadow: $shadows;\n  box-shadow: $shadows;\n}\n.shadows {\n  @include box-shadow(0px 4px 5px #666, 2px 6px 10px #999);\n}\n\n@mixin apply-to-ie6-only {\n  * html {\n    @content;\n  }\n}\n@include apply-to-ie6-only {\n  #logo {\n    background-image: url(/logo.gif);\n  }\n}\n\n@mixin applyToIe6Only {\n  * html {\n    @content;\n  }\n}\n@include applyToIe6Only {\n  #logo {\n    background-image: url(/logo.gif);\n  }\n}\n\n@mixin ApplyToIe6Only {\n  * html {\n    @content;\n  }\n}\n@include ApplyToIe6Only {\n  #logo {\n    background-image: url(/logo.gif);\n  }\n}\n\n@mixin config-icon-colors($prefix, $colors...) {\n  @each $i in $colors {\n    .#{$prefix}#{nth($i, 1)} {\n      color: nth($i, 2);\n    }\n  }\n}\n@include config-icon-colors(\n  "icon-",\n  "save" green,\n  "cancel" gray,\n  "delete" red,\n  \'wait\' blue\n);\n\n@function my-calculation-function($some-number, $anotherNumber, $BigNumber){\n  @return $some-number + $anotherNumber + $BigNumber;\n}\n@function myCalculationFunction($some-number, $anotherNumber, $BigNumber){\n  @return $some-number + $anotherNumber + $BigNumber;\n}\n@function AnotherMyCalculationFunction($some-number, $anotherNumber, $BigNumber: 100px){\n  @return $some-number + $anotherNumber + $BigNumber;\n}\n@function border($borders...) {\n  @return $borders;\n}\n.foo {\n  padding: my-calculation-function(10px, 5px, 100px);\n  margin: myCalculationFunction($some-number: 10px, $anotherNumber: 5px, $BigNumber: 100px);\n  width: AnotherMyCalculationFunction(10px, 5px);\n  border: border(25px, 35px);\n}\n'
        expected = '$buttonConfig:\n  "save" 50px,\n  "cancel" 50px,\n  "help" 100px;\n\n$locale: "en_us";\nhtml[lang="#{$locale}"] {\n  font-size: 10px;\n}\n$alertClass: "error";\np.message-#{$alertClass} {\n  color: red;\n}\n$mediumBreakpoint: 768px;\n@media (max-width: #{$mediumBreakpoint}) {\n  a {\n    font-size: 18px;\n  }\n}\n\np {\n  @media (max-width: 768px) {\n    font-size: 150%;\n\n    @media (orientation: landscape) {\n      line-height: 75%;\n    }\n  }\n}\n\n.popularAnimal {\n  background: gray;\n}\n.GoodBoy {\n  color: green;\n}\n.dog {\n  @extend .popularAnimal;\n  @extend .GoodBoy;\n  color: white;\n}\n\n%animal {\n  background: gray;\n}\n.cat {\n  @extend %animal;\n  color: white;\n}\n.dog {\n  @extend %animal;\n  color: black;\n}\n\n%mfw-standing-out {\n  font-size: 150%;\n  font-style: italic;\n  padding: 25px;\n}\n%mfwSlightlyShadowed {\n  @include box-shadow(black 2px 2px 10px); // from Compass\n}\n%MFWRounded {\n  @include border-radius(25px); // from Compass\n}\n#join-button {\n  @extend %mfw-standing-out;\n  @extend %mfwSlightlyShadowed;\n  @extend %MFWRounded;\n  background: green;\n  color: white;\n}\n\na {\n  &:hover {\n    color: red;\n  }\n}\np {\n  body.no-touch & {\n    display: none;\n  }\n}\n.foo.bar .baz.bang,\n.bip.qux {\n  $selector: &;\n}\n@mixin does-parent-exist {\n  @if & {\n    &:hover {\n      color: red;\n    }\n  } @else {\n    a {\n      color: red;\n    }\n  }\n}\n\np {\n  @if 1 + 1 == 2 {\n    border: 1px solid;\n  }\n  @if 5 < 3 {\n    border: 2px dotted;\n  }\n  @if null {\n    border: 3px double;\n  }\n}\n\n$mosterType: monster;\np {\n  @if $mosterType == ocean {\n    color: blue;\n  } @else if $mosterType == matador {\n    color: red;\n  } @else if $mosterType == monster {\n    color: green;\n  } @else if $mosterType == nightKing {\n    color: green;\n  } @else if $mosterType == VeryWickedWolf {\n    color: green;\n  } @else {\n    color: black;\n  }\n}\n\n@for $i from 1 through 3 {\n  .item-#{$i} {\n    width: 2em * $i;\n  }\n}\n\n@each $animal in puma, sea-slug, cheerfulDog, BigSalamander, "string",\n  "another-string", "camelCaseString", "PascalCaseString"\n{\n  .#{$animal}-icon {\n    background-image: url("/images/#{$animal}.png");\n  }\n}\n\n$i: 6;\n@while $i > 0 {\n  .item-#{$i} {\n    width: 2em * $i;\n  }\n  $i: $i - 2;\n}\n\n@mixin cool-border($width: 10px, $coolStyle: "solid", $AwesomeColor: "black") {\n  border: $width $coolStyle $AwesomeColor;\n}\n\np {\n  @include cool-border(1px, "solid", $fff);\n}\np {\n  @include cool-border($width: 1px, $coolStyle: "solid", $AwesomeColor: #fff);\n}\np {\n  @include coolBorder();\n}\n\n@mixin coolBorder() {\n  border: 10px solid #fff;\n}\np {\n  @include coolBorder(1px, "solid", $fff);\n}\n\n@mixin CoolBorder() {\n  border: 10px solid #fff;\n}\np {\n  @include CoolBorder(1px, "solid", $fff);\n}\n\n@mixin box-shadow($shadows...) {\n  -moz-box-shadow: $shadows;\n  -webkit-box-shadow: $shadows;\n  box-shadow: $shadows;\n}\n.shadows {\n  @include box-shadow(0px 4px 5px #666, 2px 6px 10px #999);\n}\n\n@mixin apply-to-ie6-only {\n  * html {\n    @content;\n  }\n}\n@include apply-to-ie6-only {\n  #logo {\n    background-image: url(/logo.gif);\n  }\n}\n\n@mixin applyToIe6Only {\n  * html {\n    @content;\n  }\n}\n@include applyToIe6Only {\n  #logo {\n    background-image: url(/logo.gif);\n  }\n}\n\n@mixin ApplyToIe6Only {\n  * html {\n    @content;\n  }\n}\n@include ApplyToIe6Only {\n  #logo {\n    background-image: url(/logo.gif);\n  }\n}\n\n@mixin config-icon-colors($prefix, $colors...) {\n  @each $i in $colors {\n    .#{$prefix}#{nth($i, 1)} {\n      color: nth($i, 2);\n    }\n  }\n}\n@include config-icon-colors(\n  "icon-",\n  "save" green,\n  "cancel" gray,\n  "delete" red,\n  "wait" blue\n);\n\n@function my-calculation-function($some-number, $anotherNumber, $BigNumber) {\n  @return $some-number + $anotherNumber + $BigNumber;\n}\n@function myCalculationFunction($some-number, $anotherNumber, $BigNumber) {\n  @return $some-number + $anotherNumber + $BigNumber;\n}\n@function AnotherMyCalculationFunction(\n  $some-number,\n  $anotherNumber,\n  $BigNumber: 100px\n) {\n  @return $some-number + $anotherNumber + $BigNumber;\n}\n@function border($borders...) {\n  @return $borders;\n}\n.foo {\n  padding: my-calculation-function(10px, 5px, 100px);\n  margin: myCalculationFunction(\n    $some-number: 10px,\n    $anotherNumber: 5px,\n    $BigNumber: 100px\n  );\n  width: AnotherMyCalculationFunction(10px, 5px);\n  border: border(25px, 35px);\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="3757.scss", trailingComma="none"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_test_3930_scss(self, prettier_binary):
        """Test: 3930.scss"""
        input_code = '$longVariable: (\n(mobile $mobile) (tablet $tablet) (desktop $desktop) (wide $wide)\n);\n\n$list-space: "item-1" "item-2" "item-3";\n$list-space:"item-1""item-2""item-3";\n$list-space:  "item-1"  "item-2"  "item-3"  ;\n$list-space: "item-1"\n  "item-2"\n  "item-3";\n$list-space\n:\n"item-1"\n"item-2"\n"item-3"\n;\n$list-space\n\n:\n\n"item-1"\n\n"item-2"\n\n"item-3"\n\n;\n$list-comma: "item-1", "item-2", "item-3";\n$list-comma:"item-1","item-2","item-3";\n$list-comma:  "item-1"  ,  "item-2"  ,  "item-3"  ;\n$list-comma: "item-1",\n  "item-2",\n  "item-3";\n$list-comma\n:\n"item-1"\n,\n"item-2"\n,\n"item-3"\n;\n$list-comma\n\n:\n\n"item-1"\n\n,\n\n"item-2"\n\n,\n\n"item-3"\n\n;\n$list: "item-1.1" "item-1.2" "item-1.3", "item-2.1" "item-2.2" "item-2.3", "item-3.1" "item-3.2" "item-3.3";\n$list:"item-1.1""item-1.2""item-1.3","item-2.1""item-2.2""item-2.3","item-3.1""item-3.2""item-3.3";\n$list:  "item-1.1"  "item-1.2"  "item-1.3"  ,  "item-2.1"  "item-2.2"  "item-2.3"  ,  "item-3.1"  "item-3.2"  "item-3.3"  ;\n$list: "item-1.1" "item-1.2" "item-1.3",\n  "item-2.1" "item-2.2" "item-2.3",\n  "item-3.1" "item-3.2" "item-3.3";\n$list\n:\n"item-1.1"\n"item-1.2"\n"item-1.3"\n,\n"item-2.1"\n"item-2.2"\n"item-2.3"\n,\n"item-3.1"\n"item-3.2"\n"item-3.3"\n;\n$list\n\n:\n\n"item-1.1"\n\n"item-1.2"\n\n"item-1.3"\n\n,\n\n"item-2.1"\n\n"item-2.2"\n\n"item-2.3"\n\n,\n\n"item-3.1"\n\n"item-3.2"\n\n"item-3.3"\n\n;\n$list: (("item-1.1", "item-1.2", "item-1.3"), ("item-2.1", "item-2.2", "item-2.3"), ("item-3.1", "item-3.2", "item-3.3"));\n$list:(("item-1.1","item-1.2","item-1.3"),("item-2.1","item-2.2","item-2.3"),("item-3.1","item-3.2","item-3.3"));\n$list:  (  (  "item-1.1"  ,  "item-1.2"  ,  "item-1.3"  )  ,  (  "item-2.1"  ,  "item-2.2"  ,  "item-2.3"  )  ,  (  "item-3.1"  ,  "item-3.2"  ,  "item-3.3"  )  )  ;\n$list: (\n  ("item-1.1", "item-1.2", "item-1.3"),\n  ("item-2.1", "item-2.2", "item-2.3"),\n  ("item-3.1", "item-3.2", "item-3.3")\n);\n$list\n:\n(\n(\n"item-1.1"\n,\n"item-1.2"\n,\n"item-1.3"\n)\n,\n(\n"item-2.1"\n,\n"item-2.2"\n,\n"item-2.3"\n)\n,\n(\n"item-3.1"\n,\n"item-3.2"\n,\n"item-3.3"\n)\n)\n;\n$list\n\n:\n\n(\n\n(\n\n"item-1.1"\n\n,\n\n"item-1.2"\n\n,\n\n"item-1.3"\n\n)\n\n,\n\n(\n\n"item-2.1"\n\n,\n\n"item-2.2"\n\n,\n\n"item-2.3"\n\n)\n\n,\n\n(\n\n"item-3.1"\n\n,\n\n"item-3.2"\n\n,\n\n"item-3.3"\n\n)\n\n)\n\n;\n\n$var: (0 0) (0 0) (0 0) (0 0) (0 0) (0 0) (0 0) (0 0) (0 0) (0 0) (0 0) (0 0) (0 0) (0 0);\n$space-scale: (0, "0") (0.25, "0-25") (0.5, "0-5") (0.75, "0-75") (1, "1") (1.25, "1-25") (1.5, "1-5") (1.75, "1-75") (2, "2") (2.25, "2-25") (2.5, "2-5") (2.75, "2-75") (3, "3") (3.25, "3-25") (3.5, "3-5") (3.75, "3-75") (4, "4");\n\n\n'
        expected = '$longVariable: (\n  (mobile $mobile) (tablet $tablet) (desktop $desktop) (wide $wide)\n);\n\n$list-space: "item-1" "item-2" "item-3";\n$list-space: "item-1" "item-2" "item-3";\n$list-space: "item-1" "item-2" "item-3";\n$list-space: "item-1" "item-2" "item-3";\n$list-space: "item-1" "item-2" "item-3";\n$list-space: "item-1" "item-2" "item-3";\n$list-comma: "item-1", "item-2", "item-3";\n$list-comma: "item-1", "item-2", "item-3";\n$list-comma: "item-1", "item-2", "item-3";\n$list-comma: "item-1", "item-2", "item-3";\n$list-comma: "item-1", "item-2", "item-3";\n$list-comma: "item-1", "item-2", "item-3";\n$list:\n  "item-1.1" "item-1.2" "item-1.3",\n  "item-2.1" "item-2.2" "item-2.3",\n  "item-3.1" "item-3.2" "item-3.3";\n$list:\n  "item-1.1" "item-1.2" "item-1.3",\n  "item-2.1" "item-2.2" "item-2.3",\n  "item-3.1" "item-3.2" "item-3.3";\n$list:\n  "item-1.1" "item-1.2" "item-1.3",\n  "item-2.1" "item-2.2" "item-2.3",\n  "item-3.1" "item-3.2" "item-3.3";\n$list:\n  "item-1.1" "item-1.2" "item-1.3",\n  "item-2.1" "item-2.2" "item-2.3",\n  "item-3.1" "item-3.2" "item-3.3";\n$list:\n  "item-1.1" "item-1.2" "item-1.3",\n  "item-2.1" "item-2.2" "item-2.3",\n  "item-3.1" "item-3.2" "item-3.3";\n$list:\n  "item-1.1" "item-1.2" "item-1.3",\n  "item-2.1" "item-2.2" "item-2.3",\n  "item-3.1" "item-3.2" "item-3.3";\n$list: (\n  ("item-1.1", "item-1.2", "item-1.3"),\n  ("item-2.1", "item-2.2", "item-2.3"),\n  ("item-3.1", "item-3.2", "item-3.3")\n);\n$list: (\n  ("item-1.1", "item-1.2", "item-1.3"),\n  ("item-2.1", "item-2.2", "item-2.3"),\n  ("item-3.1", "item-3.2", "item-3.3")\n);\n$list: (\n  ("item-1.1", "item-1.2", "item-1.3"),\n  ("item-2.1", "item-2.2", "item-2.3"),\n  ("item-3.1", "item-3.2", "item-3.3")\n);\n$list: (\n  ("item-1.1", "item-1.2", "item-1.3"),\n  ("item-2.1", "item-2.2", "item-2.3"),\n  ("item-3.1", "item-3.2", "item-3.3")\n);\n$list: (\n  ("item-1.1", "item-1.2", "item-1.3"),\n  ("item-2.1", "item-2.2", "item-2.3"),\n  ("item-3.1", "item-3.2", "item-3.3")\n);\n$list: (\n  ("item-1.1", "item-1.2", "item-1.3"),\n  ("item-2.1", "item-2.2", "item-2.3"),\n  ("item-3.1", "item-3.2", "item-3.3")\n);\n\n$var: (0 0) (0 0) (0 0) (0 0) (0 0) (0 0) (0 0) (0 0) (0 0) (0 0) (0 0) (0 0)\n  (0 0) (0 0);\n$space-scale: (0, "0") (0.25, "0-25") (0.5, "0-5") (0.75, "0-75") (1, "1")\n  (1.25, "1-25") (1.5, "1-5") (1.75, "1-75") (2, "2") (2.25, "2-25")\n  (2.5, "2-5") (2.75, "2-75") (3, "3") (3.25, "3-25") (3.5, "3-5")\n  (3.75, "3-75") (4, "4");\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="3930.scss", trailingComma="none"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_test_5375_scss(self, prettier_binary):
        """Test: 5375.scss"""
        input_code = '.something {\n  grid-template-columns: 1 2fr (3 + 4);\n}\n'
        expected = '.something {\n  grid-template-columns: 1 2fr (3 + 4);\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="5375.scss", trailingComma="none"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_scss_scss(self, prettier_binary):
        """Test: scss.scss"""
        input_code = '@media #{$g-breakpoint-tiny} {}\n.#{$fa-css-prefix}-glass:before { content: $fa-var-glass; }\na {height: calc(#{$foo} + 1);}\ndiv {\n  background: {\n      size: auto 60%;\n      position: bottom 2px left;\n  }\n}\na { margin: 0 { left: 10px; } }\n'
        expected = '@media #{$g-breakpoint-tiny} {\n}\n.#{$fa-css-prefix}-glass:before {\n  content: $fa-var-glass;\n}\na {\n  height: calc(#{$foo} + 1);\n}\ndiv {\n  background: {\n    size: auto 60%;\n    position: bottom 2px left;\n  }\n}\na {\n  margin: 0 {\n    left: 10px;\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="scss.scss", trailingComma="none"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTrailing_Comma:
    """Tests for trailing-comma formatting."""

    def test_0000_at_rules_scss(self, prettier_binary):
        """Test: at-rules.scss"""
        input_code = 'a {\n@include section-type-1(\n$header:\n(\nmargin: 0 0 $margin-base,\ntext-align: left,\n),\n$decoration:\n(\ntype: base,\nmargin: 0 auto -1px 0,\nprimary-color: $brand-primary,\nsecondary-color: $gray-light,\n),\n$title:\n(\nmargin: 0 0 $margin-small,\ncolor: false,\nfont-size: $font-size-h3,\nfont-weight: false,\nline-height: $line-height-h3,\n)\n);\n}\n\na {\n@include item-spotlight-properties-transition(\n"-title",\n(\nbox-shadow: 0 3px 10px rgba(0, 0, 0, 0.15),\n)\n);\n}\n'
        expected = 'a {\n  @include section-type-1(\n    $header: (\n      margin: 0 0 $margin-base,\n      text-align: left,\n    ),\n    $decoration: (\n      type: base,\n      margin: 0 auto -1px 0,\n      primary-color: $brand-primary,\n      secondary-color: $gray-light,\n    ),\n    $title: (\n      margin: 0 0 $margin-small,\n      color: false,\n      font-size: $font-size-h3,\n      font-weight: false,\n      line-height: $line-height-h3,\n    )\n  );\n}\n\na {\n  @include item-spotlight-properties-transition(\n    "-title",\n    (\n      box-shadow: 0 3px 10px rgba(0, 0, 0, 0.15),\n    )\n  );\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="at-rules.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_comments_scss(self, prettier_binary):
        """Test: comments.scss"""
        input_code = '.simplification {\n  foo: (\n    calc(), // It is a comment\n  );\n}\n\n.simplification {\n  foo: (\n    calc() // It is a comment\n  );\n}\n\n$z-indexes: (\n  header: 1035,\n  header: 1035,\n  overlay: 1202, // TODO\n  header: 1035,\n  header: 1035,\n);\n'
        expected = '.simplification {\n  foo: (\n    calc() // It is a comment\n  );\n}\n\n.simplification {\n  foo: (\n    calc() // It is a comment\n  );\n}\n\n$z-indexes: (\n  header: 1035,\n  header: 1035,\n  overlay: 1202,\n  // TODO\n  header: 1035,\n  header: 1035,\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="comments.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_declaration_scss(self, prettier_binary):
        """Test: declaration.scss"""
        input_code = 'a {\n    margin: $bar,;\n}\n'
        expected = 'a {\n  margin: $bar;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="declaration.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_issue_6920_scss(self, prettier_binary):
        """Test: issue-6920.scss"""
        input_code = "$my-map: (\n  'foo': 1, // Comment\n  'bar': 2, // Comment\n);\n"
        expected = '$my-map: (\n  "foo": 1,\n  // Comment\n  "bar": 2, // Comment\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="issue-6920.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_list_scss(self, prettier_binary):
        """Test: list.scss"""
        input_code = '$colors: hotpink deepskyblue firebrick,;\n$list: (a,);\n$list: (\'Helvetica\', \'Arial\', sans-serif,);\n$colors: (\n  "red",\n  "blue"\n);\n$config: (\n  themes: (\n    mist: (\n      header: #dcfac0,\n      content: #00968b,\n      footer: #85c79c\n    ),\n    $spring: (\n      header: #f4fac7,\n      content: #c2454e,\n      footer: #ffb158\n    )\n  )\n);\n\n$breakpoint-map: (\n  small: (\n    min-width: null,\n    max-width: 479px,\n    base-font: 16px,\n    vertical-rhythm: 1.3\n  ),\n  medium: (\n    min-width: 480px,\n    max-width: 959px,\n    base-font: 18px,\n    vertical-rhythm: 1.414\n  ),\n  large: (\n    min-width: 960px,\n    max-width: 1099px,\n    base-font: 18px,\n    vertical-rhythm: 1.5\n  ),\n  xlarge: (\n    min-width: 1100px,\n    max-width: null,\n    base-font: 21px,\n    vertical-rhythm: 1.618\n  )\n);\n'
        expected = '$colors: hotpink deepskyblue firebrick;\n$list: (a);\n$list: ("Helvetica", "Arial", sans-serif);\n$colors: ("red", "blue");\n$config: (\n  themes: (\n    mist: (\n      header: #dcfac0,\n      content: #00968b,\n      footer: #85c79c,\n    ),\n    $spring: (\n      header: #f4fac7,\n      content: #c2454e,\n      footer: #ffb158,\n    ),\n  ),\n);\n\n$breakpoint-map: (\n  small: (\n    min-width: null,\n    max-width: 479px,\n    base-font: 16px,\n    vertical-rhythm: 1.3,\n  ),\n  medium: (\n    min-width: 480px,\n    max-width: 959px,\n    base-font: 18px,\n    vertical-rhythm: 1.414,\n  ),\n  large: (\n    min-width: 960px,\n    max-width: 1099px,\n    base-font: 18px,\n    vertical-rhythm: 1.5,\n  ),\n  xlarge: (\n    min-width: 1100px,\n    max-width: null,\n    base-font: 21px,\n    vertical-rhythm: 1.618,\n  ),\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="list.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0005_map_scss(self, prettier_binary):
        """Test: map.scss"""
        input_code = "$map: (\n    small: 767px,\n    medium: 992px,\n    large: 1200px,\n);\n$map: (\n    'medium': (min-width: 800px),\n    'large': (min-width: 1000px),\n    'huge': (min-width: 1200px),\n);\n$map: ( small: 767px, medium: 992px, large: 1200px );\n"
        expected = '$map: (\n  small: 767px,\n  medium: 992px,\n  large: 1200px,\n);\n$map: (\n  "medium": (\n    min-width: 800px,\n  ),\n  "large": (\n    min-width: 1000px,\n  ),\n  "huge": (\n    min-width: 1200px,\n  ),\n);\n$map: (\n  small: 767px,\n  medium: 992px,\n  large: 1200px,\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="map.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0006_selector_list_scss(self, prettier_binary):
        """Test: selector_list.scss"""
        input_code = 'asdasldaskdhjkashdahsdkjahskdjhakjsdkjahsdhkasdhkajsdhakjsdhkajsdhjkahskjdkjahsjkdjkakjsdm,\nasdasldaskdhjkashdahsdkjahskdjhakjsdkjahsdhkasdhkajsdhakjsdhkajsdhjkahskjdkjahsjkdjkakjsdm, {\n\n}\n\n.some-class, {\n&.another-class, {\n     color: red;\n }\n}\n'
        expected = 'asdasldaskdhjkashdahsdkjahskdjhakjsdkjahsdhkasdhkajsdhakjsdhkajsdhjkahskjdkjahsjkdjkakjsdm,\nasdasldaskdhjkashdahsdkjahskdjhakjsdkjahsdhkasdhkajsdhakjsdhkajsdhjkahskjdkjahsjkdjkakjsdm {\n}\n\n.some-class {\n  &.another-class {\n    color: red;\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="selector_list.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0007_trailing_comma_scss(self, prettier_binary):
        """Test: trailing-comma.scss"""
        input_code = '$z-indexes: (\n    header: 1035,\n    overlay: 1202 // The comma shoud be printed before the comment when trailing-comma = es5\n);\n'
        expected = '$z-indexes: (\n  header: 1035,\n  overlay: 1202, // The comma shoud be printed before the comment when trailing-comma = es5\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="trailing-comma.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0008_variable_scss(self, prettier_binary):
        """Test: variable.scss"""
        input_code = '$test: 1,;\n$margin: 0, 2em, 0, 1.5em,;\n\n'
        expected = '$test: 1;\n$margin: 0, 2em, 0, 1.5em;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="scss",
            print_width=80, stdin_file_path="variable.scss", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


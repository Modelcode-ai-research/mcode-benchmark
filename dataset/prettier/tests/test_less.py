"""
Integration tests for Prettier less formatting.

Auto-generated from Prettier snapshot tests.
Total: 39 tests
"""

import subprocess
import pytest


class TestCase:
    """Tests for case formatting."""

    def test_0000_test_15460_less(self, prettier_binary):
        """Test: 15460.less"""
        input_code = '.what {\n  .make-modifier(@name, @filename) {\n    &--@{name} {\n      --bg: url("@{filename}");\n    }\n  }\n\n  .make-modifier(1A, "1a.png");\n  .make-modifier(AA, "1a.png");\n\n  // Still wrongly lowercased, because `x` is an unit\n  .make-modifier(1X, "1x.png");\n}\n'
        expected = '.what {\n  .make-modifier(@name, @filename) {\n    &--@{name} {\n      --bg: url("@{filename}");\n    }\n  }\n\n  .make-modifier(1A, "1a.png");\n  .make-modifier(AA, "1a.png");\n\n  // Still wrongly lowercased, because `x` is an unit\n  .make-modifier(1x, "1x.png");\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="15460.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_case_less(self, prettier_binary):
        """Test: case.less"""
        input_code = '// Convention in this test file:\n// - The case should be preserved for things prefixed with "Keep".\n// - The case should always be preserved for element names and attribute names\n//   in selectors, as well as function names and property keywords.\n// - Other things should mostly be lowercase.\n// - The `/*:*/` comments are just to bust the `isLikelySCSS` check.\n\n@IMPORT Keep;\n\nHTML#KeepId.KeepClass,\na[HREF=KeepAttrValue]:HOVER::FIRST-letter,\nsvg[viewBox] linearGradient,\n:Not(:NTH-child(2N+1)) {\n    COLOR: #AAbbCC;\n    BACKGROUND-image: URL("KeepString");\n    Margin: 5PX .2E10Em;\n    --Keep-custom-Prop: red;\n    background: Var(--Keep-custom-Prop);\n    animation-name: KeepAnimationName;\n    important: something !IMPORTANT;\n    font-family: INITIAL;\n    padding: UNSET;\n    border: INHERIT;\n    all: REVERT;\n    -WEBKIT-USER-SELECT: none;\n    -MOZ-USER-SELECT: none;\n    -MS-USER-SELECT: none;\n    USER-SELECT: none;\n}\n\n@keyframes KeepAnimationName {\n  FROM {\n    prop: val;\n  }\n\n  @{KeepInterpolationVar} {\n    prop: val;\n  }\n\n  TO {\n    prop: val;\n  }\n}\n\n@custom-media --KeepCustomMedia screen and (width >= 768px);\n@media (--KeepCustomMedia) {}\n\n@KeepDetachedRuleset: /*:*/ {\n  BACKGROUND: RED;\n}\n\n%KeepScssPlaceholderSelector {\n  prop: val;\n}\n\n@KeepTopLevelVar: val;\n$KeepScssVar: val;\n\n.Keep(@Keep: 12e03PX) when (@Keep=Case) /*:*/ {\n    @KeepVar: KeepName; /*:*/\n    @{KeepInterpolationVar}: val;\n    $KeepScssVar: val;\n    @extend %KeepScssPlaceholderSelector;\n\n    @{Keep}[@{Keep}][@{Keep}^=@{Keep-1A}]:@{Keep} {\n      prop: val;\n    }\n\n    &Keep & Element {\n      prop: val;\n    }\n\n    @KeepDetachedRuleset();\n\n    &:extend(.Keep ALL);\n    &:EXTEND(.Keep ALL);\n\n    .Keep;\n    .Keep();\n    .Keep(4PX)!IMPORTANT;\n    .Keep() when (@Keep=Keep);\n    .Keep() when (@Keep=12PX);\n    .Keep() when (@Keep="12px");\n    .Keep() when (@Keep="12PX");\n    .Keep() when (@Keep=Keep12PX);\n}\n\n.Keep (@Keep) when (lightness(@Keep) >= 12PX) and (@Keep > 0) {}\n.Keep (@Keep) when (lightness(@Keep) != \'12PX\') and (@Keep != "12PX") {}\n.Keep (@Keep) when (lightness(@Keep) >= Keep12PX) and (@Keep > @Keep12E5) {}\n\n.Keep(@Keep: 12PX; @Keep: @Keep12PX; ...) /*:*/ {}\n.Keep(@Keep: \'12PX\'; @Keep: "12PX"; ...) /*:*/ {}\n\n@MEDIA (MIN-WIDTH: 700PX) /*:*/ {}\n\n@MEDIA (@{Keep}: @{Keep}) {}\n\n@KEYFRAMES identifier {\n  FROM {\n    margin-top: 50px;\n  }\n  50%  {\n    margin-top: 150px;\n  }\n  TO {\n    margin-top: 100px;\n  }\n}\n\n@-WEBKIT-KEYFRAMES float-up {\n  FROM {\n    margin-top: 50px;\n  }\n  50%  {\n    margin-top: 150px;\n  }\n  TO {\n    margin-top: 100px;\n  }\n}\n\n.foo {\n  color: hsl(0.75TURN, 60%, 70%);\n}\n\np:FIRST-CHILD {\n  color: lime;\n  background-color: black;\n  padding: 5px;\n}\n\na::AFTER {\n  content: "→";\n}\n\na:AFTER {\n  content: "→";\n}\n\n::-WEBKIT-PROGRESS-BAR {\n  background-color: orange;\n}\n\nTABLE {}\n\n.foo { &-KeepSelector {} &-KeepSelector & .KeepClassSelector {} &-100\\.200 {} }\n'
        expected = '// Convention in this test file:\n// - The case should be preserved for things prefixed with "Keep".\n// - The case should always be preserved for element names and attribute names\n//   in selectors, as well as function names and property keywords.\n// - Other things should mostly be lowercase.\n// - The `/*:*/` comments are just to bust the `isLikelySCSS` check.\n\n@import Keep;\n\nHTML#KeepId.KeepClass,\na[HREF="KeepAttrValue"]:hover::first-letter,\nsvg[viewBox] linearGradient,\n:not(:nth-child(2n + 1)) {\n  color: #aabbcc;\n  background-image: URL("KeepString");\n  margin: 5px 0.2e10em;\n  --Keep-custom-Prop: red;\n  background: Var(--Keep-custom-Prop);\n  animation-name: KeepAnimationName;\n  important: something !important;\n  font-family: initial;\n  padding: unset;\n  border: inherit;\n  all: revert;\n  -webkit-user-select: none;\n  -moz-user-select: none;\n  -ms-user-select: none;\n  user-select: none;\n}\n\n@keyframes KeepAnimationName {\n  from {\n    prop: val;\n  }\n\n  @{KeepInterpolationVar} {\n    prop: val;\n  }\n\n  to {\n    prop: val;\n  }\n}\n\n@custom-media --KeepCustomMedia screen and (width >= 768px);\n@media (--KeepCustomMedia) {\n}\n\n@KeepDetachedRuleset: /*:*/ {\n  BACKGROUND: RED;\n};\n\n%KeepScssPlaceholderSelector {\n  prop: val;\n}\n\n@KeepTopLevelVar: val;\n$KeepScssVar: val;\n\n.Keep(@Keep: 12e03PX) when (@Keep=Case) /*:*/ {\n  @KeepVar: KeepName; /*:*/\n  @{KeepInterpolationVar}: val;\n  $KeepScssVar: val;\n  @extend %KeepScssPlaceholderSelector;\n\n  @{Keep}[@{Keep}][@{Keep}^=@{Keep-1A}]:@{Keep} {\n    prop: val;\n  };\n\n  &Keep & Element {\n    prop: val;\n  }\n\n  @KeepDetachedRuleset();\n\n  &:extend(.Keep ALL);\n  &:EXTEND(.Keep ALL);\n\n  .Keep;\n  .Keep();\n  .Keep(4px) !important;\n  .Keep() when (@Keep=Keep);\n  .Keep() when (@Keep=12px);\n  .Keep() when (@Keep="12px");\n  .Keep() when (@Keep="12PX");\n  .Keep() when (@Keep=Keep12PX);\n}\n\n.Keep (@Keep) when (lightness(@Keep) >= 12px) and (@Keep > 0) {\n}\n.Keep (@Keep) when (lightness(@Keep) != "12PX") and (@Keep != "12PX") {\n}\n.Keep (@Keep) when (lightness(@Keep) >= Keep12PX) and (@Keep > @Keep12E5) {\n}\n\n.Keep(@Keep: 12PX; @Keep: @Keep12PX; ...) /*:*/ {\n}\n.Keep(@Keep: \'12PX\'; @Keep: "12PX"; ...) /*:*/ {\n}\n\n@media (min-width: 700px) /*:*/ {\n}\n\n@media (@{Keep}: @{Keep}) {\n}\n\n@keyframes identifier {\n  from {\n    margin-top: 50px;\n  }\n  50% {\n    margin-top: 150px;\n  }\n  to {\n    margin-top: 100px;\n  }\n}\n\n@-webkit-keyframes float-up {\n  from {\n    margin-top: 50px;\n  }\n  50% {\n    margin-top: 150px;\n  }\n  to {\n    margin-top: 100px;\n  }\n}\n\n.foo {\n  color: hsl(0.75turn, 60%, 70%);\n}\n\np:first-child {\n  color: lime;\n  background-color: black;\n  padding: 5px;\n}\n\na::after {\n  content: "→";\n}\n\na:after {\n  content: "→";\n}\n\n::-webkit-progress-bar {\n  background-color: orange;\n}\n\nTABLE {\n}\n\n.foo {\n  &-KeepSelector {\n  }\n  &-KeepSelector & .KeepClassSelector {\n  }\n  &-100\\.200 {\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="case.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_variable_less(self, prettier_binary):
        """Test: variable.less"""
        input_code = '// Do not change case of property name if inside a variable declaration\n\n@var: {\n  notVar: 0;\n  @notVarNested: {\n    notVar: 1;\n    notVar2: 2;\n  };\n};\n\n@var    :    {\n  preserveCase: 5;\n};\n\n@var:    {\n  preserveCase: 5;\n};\n\n@var    :{\n  preserveCase: 5;\n};\n\n@var /* comment */ : /* comment */ {\n  preserveCase: 5;\n};\n\n@var: /* comment */ {\n  preserveCase: 5;\n};\n\n@var /* comment */ :{\n  preserveCase: 5;\n};\n\n@var // comment\n: // comment\n{\n  /* FIXME: should not change case */\n  preserveCase: 5;\n};\n\n@var: // comment\n{\n  preserveCase: 5;\n};\n\n@var // comment\n:{\n  /* FIXME: should not change case */\n  preserveCase: 5;\n};\n\n// Known css properties\n@var: {\n  COLoR: RED;\n};\n\n@not-var {\n  canChangeCase: @var[@notVarNested][notVar];\n  canChangeCase: @var[    @notVarNested][notVar];\n  canChangeCase: @var[@notVarNested    ][notVar];\n  canChangeCase: @var[    @notVarNested    ][notVar];\n  canChangeCase: @var[@notVarNested][notVar];\n  canChangeCase: @var[@notVarNested][    notVar];\n  canChangeCase: @var[@notVarNested][notVar    ];\n  canChangeCase: @var[@notVarNested][    notVar    ];\n  canChangeCase: @var[notVar];\n  canChangeCase: @var[    notVar];\n  canChangeCase: @var[notVar    ];\n  canChangeCase: @var[    notVar    ];\n}\n'
        expected = '// Do not change case of property name if inside a variable declaration\n\n@var: {\n  notVar: 0;\n  @notVarNested: {\n    notVar: 1;\n    notVar2: 2;\n  };\n};\n\n@var: {\n  preserveCase: 5;\n};\n\n@var: {\n  preserveCase: 5;\n};\n\n@var: {\n  preserveCase: 5;\n};\n\n@var: /* comment */ {\n  preserveCase: 5;\n};\n\n@var: /* comment */ {\n  preserveCase: 5;\n};\n\n@var: {\n  preserveCase: 5;\n};\n\n@var // comment\n: // comment\n{\n  /* FIXME: should not change case */\n  preservecase: 5;\n}\n\n@var: // comment\n{\n  preserveCase: 5;\n};\n\n@var // comment\n: {\n  /* FIXME: should not change case */\n  preservecase: 5;\n}\n\n// Known css properties\n@var: {\n  COLoR: RED;\n};\n\n@not-var {\n  canchangecase: @var[@notVarNested][notVar];\n  canchangecase: @var[@notVarNested][notVar];\n  canchangecase: @var[@notVarNested][notVar];\n  canchangecase: @var[@notVarNested][notVar];\n  canchangecase: @var[@notVarNested][notVar];\n  canchangecase: @var[@notVarNested][notVar];\n  canchangecase: @var[@notVarNested][notVar];\n  canchangecase: @var[@notVarNested][notVar];\n  canchangecase: @var[notVar];\n  canchangecase: @var[notVar];\n  canchangecase: @var[notVar];\n  canchangecase: @var[notVar];\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="variable.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestComments:
    """Tests for comments formatting."""

    def test_0000_CRLF_less(self, prettier_binary):
        """Test: CRLF.less"""
        input_code = '@nice-blue: #5B83AD;\n@light-blue: @nice-blue + #111;\n\n// Comment 1\n/*\n * Comment 2\n */\n#header {\n  // Comment 3\n  /*\n   * Comment 4\n   */\n  color: @light-blue;\n}\n\n@media only screen and (max-width: 600px) {\n  // Comment 1\n  /*\n   * Comment 5\n   */\n  body {\n    background-color: lightblue; // Comment 6\n    color: red; /* Comment 7 */\n  }\n}\n'
        expected = '@nice-blue: #5b83ad;\n@light-blue: @nice-blue + #111;\n\n// Comment 1\n/*\n * Comment 2\n */\n#header {\n  // Comment 3\n  /*\n   * Comment 4\n   */\n  color: @light-blue;\n}\n\n@media only screen and (max-width: 600px) {\n  // Comment 1\n  /*\n   * Comment 5\n   */\n  body {\n    background-color: lightblue; // Comment 6\n    color: red; /* Comment 7 */\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="CRLF.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_between_decl_less(self, prettier_binary):
        """Test: between-decl.less"""
        input_code = 'selector {\nprop: // comment\nvalue;\n\nprop: /* block */ value;\n\nprop\n: value;\n}\n\n// #5603\n.grid {\n        grid-template-areas: //\n          "header header header" //\n          "sidebar content content" //\n          "footer footer footer";\n\n        grid-template-areas:\n          "header header header" //\n          "sidebar content content" //\n          "footer footer footer";\n }\n\n// TODO: make these pretty\nselector {\nprop:\n/* block */\nvalue;\n\nprop/* block */:\nvalue;\n\nprop\n/* block */\n:\nvalue;\n\nprop/* before */: // after\nvalue;\n\n\nprop/* before */: /* after*/\nvalue;\n}\n'
        expected = 'selector {\n  prop: // comment\n    value;\n\n  prop: /* block */ value;\n\n  prop: value;\n}\n\n// #5603\n.grid {\n  grid-template-areas: //\n    "header header header" //\n    "sidebar content content" //\n    "footer footer footer";\n\n  grid-template-areas: "header header header" //\n    "sidebar content content" //\n    "footer footer footer";\n}\n\n// TODO: make these pretty\nselector {\n  prop:\n/* block */ value;\n\n  prop/* block */: value;\n\n  prop/* block */\n: value;\n\n  prop/* before */: // after\n    value;\n\n  prop/* before */: /* after*/ value;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="between-decl.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_block_less(self, prettier_binary):
        """Test: block.less"""
        input_code = '// Animation definitions cannot cross the shadow boundary,\n// and thus need to be loaded directly into the atom-text-editor scope.\n/* Kikoo */\n/**\n * Kikoo\n */\n'
        expected = '// Animation definitions cannot cross the shadow boundary,\n// and thus need to be loaded directly into the atom-text-editor scope.\n/* Kikoo */\n/**\n * Kikoo\n */\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="block.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_block_2_less(self, prettier_binary):
        """Test: block-2.less"""
        input_code = '/* Kikoo */\n/**\n * Kikoo\n */\n'
        expected = '/* Kikoo */\n/**\n * Kikoo\n */\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="block-2.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_in_value_less(self, prettier_binary):
        """Test: in-value.less"""
        input_code = '.real-world-example {\n  background: radial-gradient(\n      circle at left 0% bottom $position,\n      transparent,\n      transparent $diameter,\n      #fbfbfb calc(#{$diameter} + 1px) // Add 1px for edge-smoothing.\n    );\n}\n\n.simplification { \n  foo: (\n    calc() // not a comment anymore\n  );\n}\n'
        expected = '.real-world-example {\n  background: radial-gradient(\n    circle at left 0% bottom $position,\n    transparent,\n    transparent $diameter,\n    #fbfbfb calc(#{$diameter} + 1px) // Add 1px for edge-smoothing.\n  );\n}\n\n.simplification {\n  foo: (\n    calc() // not a comment anymore\n  );\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="in-value.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0005_issue_8130_less(self, prettier_binary):
        """Test: issue-8130.less"""
        input_code = '@import "../node_modules/foo/bar.less";\n\n// @index([\'./components/**/*.less\', \'!./**/_demo/**\'], f => `@import \'${f.path}${f.ext}\';`)\n@import \'./components/Button/Button.less\';\n@import \'./components/Form/Form.less\';\n@import \'./components/Input/Input.less\';\n// @endindex\n'
        expected = '@import "../node_modules/foo/bar.less";\n\n// @index([\'./components/**/*.less\', \'!./**/_demo/**\'], f => `@import \'${f.path}${f.ext}\';`)\n@import "./components/Button/Button.less";\n@import "./components/Form/Form.less";\n@import "./components/Input/Input.less";\n// @endindex\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="issue-8130.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0006_mixed_less(self, prettier_binary):
        """Test: mixed.less"""
        input_code = '/* DO NOT ADD EXTRA CODE TO THIS FILE */\n\n@import "a";\n\n// \'/*\' <-- this breaks formatting\n\n@import \'b\';\n// another comment\n//no-space before\n'
        expected = '/* DO NOT ADD EXTRA CODE TO THIS FILE */\n\n@import "a";\n\n// \'/*\' <-- this breaks formatting\n\n@import "b";\n// another comment\n//no-space before\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="mixed.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0007_mixed_2_less(self, prettier_binary):
        """Test: mixed-2.less"""
        input_code = '/* DO NOT ADD EXTRA CODE TO THIS FILE */\n@import "a";\n//*\n@import \'b\';\n/* block */\n/*no-space block*/\n'
        expected = '/* DO NOT ADD EXTRA CODE TO THIS FILE */\n@import "a";\n//*\n@import "b";\n/* block */\n/*no-space block*/\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="mixed-2.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0008_mixed_block_less(self, prettier_binary):
        """Test: mixed-block.less"""
        input_code = '/* DO NOT ADD EXTRA CODE TO THIS FILE */\n\n@import "a";\n\n// \'/*\' <-- this breaks formatting\n\n@import \'b\';\n/* block */\n/*no-space block*/\n'
        expected = '/* DO NOT ADD EXTRA CODE TO THIS FILE */\n\n@import "a";\n\n// \'/*\' <-- this breaks formatting\n\n@import "b";\n/* block */\n/*no-space block*/\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="mixed-block.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0009_places_less(self, prettier_binary):
        """Test: places.less"""
        input_code = 'div {\n  // a\n\n  margin-left: -@leftMargin; // b\n} // c\n\n// d\ndiv {}\n'
        expected = 'div {\n  // a\n\n  margin-left: -@leftMargin; // b\n} // c\n\n// d\ndiv {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="places.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0010_prettier_ignore_less(self, prettier_binary):
        """Test: prettier-ignore.less"""
        input_code = '// prettier-ignore\n@blue:  blue;\n@black: darkgray;\n\nfoo {\n  /* prettier-ignore */\n  thing:     foo;\n  -ms-thing: foo;\n}\n'
        expected = '// prettier-ignore\n@blue:  blue;\n@black: darkgray;\n\nfoo {\n  /* prettier-ignore */\n  thing:     foo;\n  -ms-thing: foo;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="prettier-ignore.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0011_selectors_less(self, prettier_binary):
        """Test: selectors.less"""
        input_code = '/* custom properties set & @apply rule */\n:root {\n    /* comments 192 */ --centered /* comments 193 */ : /* comments 194 */ {\n        display: flex;\n        align-items: center;\n        justify-content: center;\n    };\n}\n'
        expected = '/* custom properties set & @apply rule */\n:root {\n  /* comments 192 */\n  --centered/* comments 193 */ : /* comments 194 */ {\n    display: flex;\n    align-items: center;\n    justify-content: center;\n  };\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="selectors.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0012_trailing_star_slash_less(self, prettier_binary):
        """Test: trailing_star_slash.less"""
        input_code = '@media (max-width: 1) {}\na {\n  // element.style */\n}\n'
        expected = '@media (max-width: 1) {\n}\na {\n  // element.style */\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="trailing_star_slash.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0013_value_lists_less(self, prettier_binary):
        """Test: value-lists.less"""
        input_code = '@test-space-separated: #aaaaaa // Start with A\n  #bbbbbb // then some B\n  #cccccc; // and round it out with C\n\n@test-space-separated : #aaaaaa // Start with A\n  #bbbbbb // then some B\n  #cccccc; // and round it out with C\n\n@test-comma-separated: #aaaaaa, // Start with A\n  #bbbbbb, // then some B\n  #cccccc; // and round it out with C\n'
        expected = '@test-space-separated: #aaaaaa // Start with A\n  #bbbbbb // then some B\n  #cccccc; // and round it out with C\n\n@test-space-separated: #aaaaaa // Start with A\n  #bbbbbb // then some B\n  #cccccc; // and round it out with C\n\n@test-comma-separated:\n  #aaaaaa,\n  // Start with A\n  #bbbbbb,\n  // then some B\n  #cccccc; // and round it out with C\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="value-lists.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestCustom_Properties:
    """Tests for custom-properties formatting."""

    def test_0000_apply_rule_less(self, prettier_binary):
        """Test: apply-rule.less"""
        input_code = '/* http://tabatkins.github.io/specs/css-apply-rule/#defining */\n\n:root {\n  --toolbar-theme: {\n    background-color: hsl(120, 70%, 95%);\n    border-radius: 4px;\n    border: 1px solid var(--theme-color late);\n  };\n  --toolbar-title-theme: {\n    color: green;\n  };\n}\n\n:root {\n  --without-semi: {color:red;}\n}\n\n:root {\n  --like-a-apply-rule: {\n  color:red;} /* no semi here*/\n  --another-prop: blue;\n}\n\n:root {\n  --like-a-apply-rule: {\n  color:red;} /* no semi here*/\n  --another-one-like-a-apply-rule: {\n    color:red;\n  };\n}\n'
        expected = '/* http://tabatkins.github.io/specs/css-apply-rule/#defining */\n\n:root {\n  --toolbar-theme: {\n    background-color: hsl(120, 70%, 95%);\n    border-radius: 4px;\n    border: 1px solid var(--theme-color late);\n  };\n  --toolbar-title-theme: {\n    color: green;\n  };\n}\n\n:root {\n  --without-semi: {\n    color: red;\n  };\n}\n\n:root {\n  --like-a-apply-rule: {\n  color:red;} /* no semi here*/\n  --another-prop: blue;\n}\n\n:root {\n  --like-a-apply-rule: {\n  color:red;} /* no semi here*/\n  --another-one-like-a-apply-rule: {\n    color:red;\n  };\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="apply-rule.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestEmpty:
    """Tests for empty formatting."""

    def test_0000_empty_less(self, prettier_binary):
        """Test: empty.less"""
        input_code = '.ui-syntax-color();\n\ndetails[open] {\n}\n\ndiv {\n  box-sizing: border-box;;\n  color: red;\n}\n'
        expected = '.ui-syntax-color();\n\ndetails[open] {\n}\n\ndiv {\n  box-sizing: border-box;\n  color: red;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="empty.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestFunction_Selector:
    """Tests for function-selector formatting."""

    def test_0000_selector_less(self, prettier_binary):
        """Test: selector.less"""
        input_code = '@supports selector(\n:focus-visible // *"a"\n) {\na{color:#f00\n}\n}\n'
        expected = '@supports selector(\n  :focus-visible // *"a"\n) {\n  a {\n    color: #f00;\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="selector.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestImportant:
    """Tests for important formatting."""

    def test_0000_important_less(self, prettier_binary):
        """Test: important.less"""
        input_code = 'div {\n  max-height: none !important;\n}\n\n.important {\n  .foo() !important;\n}\n'
        expected = 'div {\n  max-height: none !important;\n}\n\n.important {\n  .foo() !important;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="important.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestInline_Javascript:
    """Tests for inline-javascript formatting."""

    def test_0000_inline_javascript_less(self, prettier_binary):
        """Test: inline-javascript.less"""
        input_code = "// Deprecated feature https://lesscss.org/usage/#less-options-enable-inline-javascript-deprecated-\n\n.calcPxMixin() {\n  @functions: ~`(function() {\n    const designWidth = 3840\n    const actualWidth = 5760\n    this.calcPx = function(_) {\n      return _ * actualWidth / designWidth + 'px'\n    }\n  })()`\n}\n"
        expected = "// Deprecated feature https://lesscss.org/usage/#less-options-enable-inline-javascript-deprecated-\n\n.calcPxMixin() {\n  @functions: ~`(function() {\n    const designWidth = 3840\n    const actualWidth = 5760\n    this.calcPx = function(_) {\n      return _ * actualWidth / designWidth + 'px'\n    }\n  })()`;\n}\n"

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="inline-javascript.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestInterpolation:
    """Tests for interpolation formatting."""

    def test_0000_interpolation_less(self, prettier_binary):
        """Test: interpolation.less"""
        input_code = '// https://github.com/shellscape/postcss-less/pull/159\n@{selector}-title{ @{prop}-size: @{color} }\n'
        expected = '// https://github.com/shellscape/postcss-less/pull/159\n@{selector}-title {\n  @{prop}-size: @{color};\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="interpolation.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_selector_less(self, prettier_binary):
        """Test: selector.less"""
        input_code = '@prefix: foo;\n\n@{prefix}-title{\n  color: red;\n}\n'
        expected = '@prefix: foo;\n\n@{prefix}-title {\n  color: red;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="selector.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestLess:
    """Tests for less formatting."""

    def test_0000_comments_less(self, prettier_binary):
        """Test: comments.less"""
        input_code = "// This comment won't be included in the CSS. \n//This comment won't be included in the CSS.\n//     This comment won't be included in the CSS.     \n\n/* But this comment will, except in compressed mode. */\n/*     But this comment will, except in compressed mode.     */\n/*But this comment will, except in compressed mode.*/\n\n/*! This comment will be included even in compressed mode. */\n\n/// Computes an exponent.\n///// Computes an exponent.\n"
        expected = "// This comment won't be included in the CSS.\n//This comment won't be included in the CSS.\n//     This comment won't be included in the CSS.\n\n/* But this comment will, except in compressed mode. */\n/*     But this comment will, except in compressed mode.     */\n/*But this comment will, except in compressed mode.*/\n\n/*! This comment will be included even in compressed mode. */\n\n/// Computes an exponent.\n///// Computes an exponent.\n"

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="comments.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_function_each_less(self, prettier_binary):
        """Test: function-each.less"""
        input_code = '// http://lesscss.org/functions/#list-functions-each\n\n@selectors: blue, green, red;\n\neach(@selectors, {\n  .sel-@{value} {\n    a: b;\n  }\n});\n\n\n// TODO: fix this\neach(@selectors, \n{\n  .sel-@{value} {\na: b;\n  }\n});\n'
        expected = '// http://lesscss.org/functions/#list-functions-each\n\n@selectors: blue, green, red;\n\neach(@selectors, {\n  .sel-@{value} {\n    a: b;\n  }\n});\n\n// TODO: fix this\neach(@selectors, \n{\n  .sel-@{value} {\na: b;\n  }\n});\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="function-each.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_issue_11483_never_append_anything_less(self, prettier_binary):
        """Test: issue-11483--never-append-anything.less"""
        input_code = '@variable: {\n  field: something;\n};\n'
        expected = '@variable: {\n  field: something;\n};\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="issue-11483--never-append-anything.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_less_less(self, prettier_binary):
        """Test: less.less"""
        input_code = '@nice-blue: #5B83AD;\n@light-blue: @nice-blue + #111;\n\n#header {\n  color: @light-blue;\n}\n\n\n#header {\n  color: #6c94be;\n}\n\n\n.bordered {\n  border-top: dotted 1px black;\n  border-bottom: solid 2px black;\n}\n\n\n#menu a {\n  color: #111;\n  .bordered;\n}\n\n.post a {\n  color: red;\n  .bordered;\n}\n\n\n#header {\n  color: black;\n}\n#header .navigation {\n  font-size: 12px;\n}\n#header .logo {\n  width: 300px;\n}\n\n\n#header {\n  color: black;\n  .navigation {\n    font-size: 12px;\n  }\n  .logo {\n    width: 300px;\n  }\n}\n\n\n.clearfix {\n  display: block;\n  zoom: 1;\n\n  &:after {\n    content: " ";\n    display: block;\n    font-size: 0;\n    height: 0;\n    clear: both;\n    visibility: hidden;\n  }\n}\n\n\n.screen-color {\n  @media screen {\n    color: green;\n    @media (min-width: 768px) {\n      color: red;\n    }\n  }\n  @media tv {\n    color: black;\n  }\n}\n\n\n@media screen {\n  .screen-color {\n    color: green;\n  }\n}\n@media screen and (min-width: 768px) {\n  .screen-color {\n    color: red;\n  }\n}\n@media tv {\n  .screen-color {\n    color: black;\n  }\n}\n\n\n#a {\n  color: blue;\n  @font-face {\n    src: made-up-url;\n  }\n  padding: 2 2 2 2;\n}\n\n\n#a {\n  color: blue;\n}\n@font-face {\n  src: made-up-url;\n}\n#a {\n  padding: 2 2 2 2;\n}\n\n\n// numbers are converted into the same units\n@conversion-1: 5cm + 10mm; // result is 6cm\n@conversion-2: 2 - 3cm - 5mm; // result is -1.5cm\n\n// conversion is impossible\n@incompatible-units: 2 + 5px - 3cm; // result is 4px\n\n// example with variables\n@base: 5%;\n@filler: @base * 2; // result is 10%\n@other: @base + @filler; // result is 15%\n\n\n@base: 2cm * 3mm; // result is 6cm\n\n\n@color: #224488 / 2; //results in #112244\nbackground-color: #112244 + #111; // result is #223355\n\n\n.weird-element {\n  content: ~"^//* some horrible but needed css hack";\n}\n\n\n@base: #f04615;\n@width: 0.5;\n\n.class {\n  width: percentage(@width); // returns `50%`\n  color: saturate(@base, 5%);\n  background-color: spin(lighten(@base, 25%), 8);\n}\n\n\n#bundle {\n  .button {\n    display: block;\n    border: 1px solid black;\n    background-color: grey;\n    &:hover {\n      background-color: white\n    }\n  }\n  .tab { /* ... */ }\n  .citation { /* ... */ }\n}\n\n\n#header a {\n  color: orange;\n  #bundle > .button;\n}\n\n\n@var: red;\n\n#page {\n  @var: white;\n  #header {\n    color: @var; // white\n  }\n}\n\n\n@var: red;\n\n#page {\n  #header {\n    color: @var; // white\n  }\n  @var: white;\n}\n\n\n/* One hell of a block\nstyle comment! */\n@var: red;\n\n// Get in line!\n@var: white;\n\n\n@import "library"; // library.less\n@import "typo.css";\n\n\na,\n.link {\n  color: #428bca;\n}\n.widget {\n  color: #fff;\n  background: #428bca;\n}\n\n\n// Variables\n@link-color:        #428bca; // sea blue\n@link-color-hover:  darken(@link-color, 10%);\n\n// Usage\na,\n.link {\n  color: @link-color;\n}\na:hover {\n  color: @link-color-hover;\n}\n.widget {\n  color: #fff;\n  background: @link-color;\n}\n\n\n// Variables\n@my-selector: banner;\n\n// Usage\n.@{my-selector} {\n  font-weight: bold;\n  line-height: 40px;\n  margin: 0 auto;\n}\n\n\n.banner {\n  font-weight: bold;\n  line-height: 40px;\n  margin: 0 auto;\n}\n\n\n// Variables\n@images: "../img";\n\n// Usage\nbody {\n  color: #444;\n  width: 100px;\n  background: url(\'/foo/@{images}/bar\');\n  background: url("@{images}/white-sand.${width}.png");\n  background: url(@images);\n}\n\n\n// Variables\n@themes: "../../src/themes";\n\n// Usage\n@import "@{themes}/tidal-wave.less";\n\n\n@property: color;\n\n.widget {\n  @{property}: #0ee;\n  background-@{property}: #999;\n}\n\n\n.widget {\n  color: #0ee;\n  background-color: #999;\n}\n\n\n@fnord:  "I am fnord.";\n@var:    "fnord";\ncontent: @@var;\n\n\ncontent: "I am fnord.";\n\n\n.lazy-eval {\n  width: @var;\n}\n\n@var: @a;\n@a: 9%;\n\n\n.lazy-eval-scope {\n  width: @var;\n  @a: 9%;\n}\n\n@var: @a;\n@a: 100%;\n\n\n.lazy-eval-scope {\n  width: 9%;\n}\n\n\n@var: 0;\n.class {\n  @var: 1;\n  .brass {\n    @var: 2;\n    three: @var;\n    @var: 3;\n  }\n  one: @var;\n}\n\n\n.class {\n  one: 1;\n}\n.class .brass {\n  three: 3;\n}\n\n\n// library\n@base-color: green;\n@dark-color: darken(@base-color, 10%);\n\n// use of library\n@import "library.less";\n@base-color: red;\n\n\nnav ul {\n  &:extend(.inline);\n  background: blue;\n}\n\n\nnav ul {\n  &:extend(.inline);\n  background: blue;\n}\n.inline {\n  color: red;\n}\n\n\nnav ul {\n  background: blue;\n}\n.inline,\nnav ul {\n  color: red;\n}\n\n\n.a:extend(.b) {}\n\n// the above block does the same thing as the below block\n.a {\n  &:extend(.b);\n}\n\n\n.c:extend(.d all) {\n  // extends all instances of ".d" e.g. ".x.d" or ".d.x"\n}\n.c:extend(.d) {\n  // extends only instances where the selector will be output as just ".d"\n}\n\n\n.e:extend(.f) {}\n.e:extend(.g) {}\n\n// the above an the below do the same thing\n.e:extend(.f, .g) {}\n\n\n.big-division,\n.big-bag:extend(.bag),\n.big-bucket:extend(.bucket) {\n  // body\n}\n\n\npre:hover,\n.some-class {\n  &:extend(div pre);\n}\n\n\npre:hover:extend(div pre),\n.some-class:extend(div pre) {}\n\n\n.bucket {\n  tr { // nested ruleset with target selector\n    color: blue;\n  }\n}\n.some-class:extend(.bucket tr) {} // nested ruleset is recognized\n\n\n.bucket tr,\n.some-class {\n  color: blue;\n}\n\n\n.bucket {\n  tr & { // nested ruleset with target selector\n    color: blue;\n  }\n}\n.some-class:extend(tr .bucket) {} // nested ruleset is recognized\n\n\ntr .bucket,\n.some-class {\n  color: blue;\n}\n\n\n.a.class,\n.class.a,\n.class > .a {\n  color: blue;\n}\n.test:extend(.class) {} // this will NOT match the any selectors above\n\n\n*.class {\n  color: blue;\n}\n.noStar:extend(.class) {} // this will NOT match the *.class selector\n\n\n*.class {\n  color: blue;\n}\n\n\nlink:hover:visited {\n  color: blue;\n}\n.selector:extend(link:visited:hover) {}\n\n\nlink:hover:visited {\n  color: blue;\n}\n\n\n:nth-child(1n+3) {\n  color: blue;\n}\n.child:extend(:nth-child(n+3)) {}\n\n\n:nth-child(1n+3) {\n  color: blue;\n}\n\n\n[title=identifier] {\n  color: blue;\n}\n[title=\'identifier\'] {\n  color: blue;\n}\n[title="identifier"] {\n  color: blue;\n}\n\n.noQuote:extend([title=identifier]) {}\n.singleQuote:extend([title=\'identifier\']) {}\n.doubleQuote:extend([title="identifier"]) {}\n\n\n[title=identifier],\n.noQuote,\n.singleQuote,\n.doubleQuote {\n  color: blue;\n}\n\n[title=\'identifier\'],\n.noQuote,\n.singleQuote,\n.doubleQuote {\n  color: blue;\n}\n\n[title="identifier"],\n.noQuote,\n.singleQuote,\n.doubleQuote {\n  color: blue;\n}\n\n\n.a.b.test,\n.test.c {\n  color: orange;\n}\n.test {\n  &:hover {\n    color: green;\n  }\n}\n\n.replacement:extend(.test all) {}\n\n\n.a.b.test,\n.test.c,\n.a.b.replacement,\n.replacement.c {\n  color: orange;\n}\n.test:hover,\n.replacement:hover {\n  color: green;\n}\n\n\n@variable: .bucket;\n@{variable} { // interpolated selector\n  color: blue;\n}\n.some-class:extend(.bucket) {} // does nothing, no match is found\n\n\n.bucket {\n  color: blue;\n}\n.some-class:extend(@{variable}) {} // interpolated selector matches nothing\n@variable: .bucket;\n\n\n.bucket {\n  color: blue;\n}\n\n\n.bucket {\n  color: blue;\n}\n@{variable}:extend(.bucket) {}\n@variable: .selector;\n\n\n.bucket, .selector {\n  color: blue;\n}\n\n\n@media print {\n  .screenClass:extend(.selector) {} // extend inside media\n  .selector { // this will be matched - it is in the same media\n    color: black;\n  }\n}\n.selector { // ruleset on top of style sheet - extend ignores it\n  color: red;\n}\n@media screen {\n  .selector {  // ruleset inside another media - extend ignores it\n    color: blue;\n  }\n}\n\n\n@media print {\n  .selector,\n  .screenClass { /*  ruleset inside the same media was extended */\n    color: black;\n  }\n}\n.selector { /* ruleset on top of style sheet was ignored */\n  color: red;\n}\n@media screen {\n  .selector { /* ruleset inside another media was ignored */\n    color: blue;\n  }\n}\n\n\n@media screen {\n  .screenClass:extend(.selector) {} // extend inside media\n  @media (min-width: 1023px) {\n    .selector {  // ruleset inside nested media - extend ignores it\n      color: blue;\n    }\n  }\n}\n\n\n@media screen and (min-width: 1023px) {\n  .selector { /* ruleset inside another nested media was ignored */\n    color: blue;\n  }\n}\n\n\n@media screen {\n  .selector {  /* ruleset inside nested media - top level extend works */\n    color: blue;\n  }\n  @media (min-width: 1023px) {\n    .selector {  /* ruleset inside nested media - top level extend works */\n      color: blue;\n    }\n  }\n}\n\n.topLevel:extend(.selector) {} /* top level extend matches everything */\n\n\n@media screen {\n  .selector,\n  .topLevel { /* ruleset inside media was extended */\n    color: blue;\n  }\n}\n@media screen and (min-width: 1023px) {\n  .selector,\n  .topLevel { /* ruleset inside nested media was extended */\n    color: blue;\n  }\n}\n\n\n.alert-info,\n.widget {\n  /* declarations */\n}\n\n.alert:extend(.alert-info, .widget) {}\n\n\n.alert-info,\n.widget,\n.alert,\n.alert {\n  /* declarations */\n}\n\n\n.animal {\n  background-color: black;\n  color: white;\n}\n\n\n.animal {\n  background-color: black;\n  color: white;\n}\n.bear {\n  background-color: brown;\n}\n\n.animal {\n  background-color: black;\n  color: white;\n}\n.bear {\n  &:extend(.animal);\n  background-color: brown;\n}\n\n\n.my-inline-block() {\n  display: inline-block;\n  font-size: 0;\n}\n.thing1 {\n  .my-inline-block;\n}\n.thing2 {\n  .my-inline-block;\n}\n\n\n.thing1 {\n  display: inline-block;\n  font-size: 0;\n}\n.thing2 {\n  display: inline-block;\n  font-size: 0;\n}\n\n\n.my-inline-block {\n  display: inline-block;\n  font-size: 0;\n}\n.thing1 {\n  &:extend(.my-inline-block);\n}\n.thing2 {\n  &:extend(.my-inline-block);\n}\n\n\n.my-inline-block,\n.thing1,\n.thing2 {\n  display: inline-block;\n  font-size: 0;\n}\n\n\nli.list > a {\n  // list styles\n}\nbutton.list-style {\n  &:extend(li.list > a); // use the same list styles\n}\n\n\n.a, #b {\n  color: red;\n}\n.mixin-class {\n  .a();\n}\n.mixin-id {\n  #b();\n}\n\n\n.a, #b {\n  color: red;\n}\n.mixin-class {\n  color: red;\n}\n.mixin-id {\n  color: red;\n}\n\n\n// these two statements do the same thing:\n.a();\n.a;\n\n\n.my-mixin {\n  color: black;\n}\n.my-other-mixin() {\n  background: white;\n}\n.class {\n  .my-mixin;\n  .my-other-mixin;\n}\n\n\n.my-mixin {\n  color: black;\n}\n.class {\n  color: black;\n  background: white;\n}\n\n\n.my-hover-mixin() {\n  &:hover {\n    border: 1px solid red;\n  }\n}\nbutton {\n  .my-hover-mixin();\n}\n\n\nbutton:hover {\n  border: 1px solid red;\n}\n\n\n#outer {\n  .inner {\n    color: red;\n  }\n}\n\n.c {\n  #outer > .inner;\n}\n\n\n// all do the same thing\n#outer > .inner;\n#outer > .inner();\n#outer .inner;\n#outer .inner();\n#outer.inner;\n#outer.inner();\n\n\n#my-library {\n  .my-mixin() {\n    color: black;\n  }\n}\n// which can be used like this\n.class {\n  #my-library > .my-mixin();\n}\n\n\n#namespace when (@mode=huge) {\n  .mixin() { /* */ }\n}\n\n#namespace {\n  .mixin() when (@mode=huge) { /* */ }\n}\n\n\n#sp_1 when (default()) {\n  #sp_2 when (default()) {\n    .mixin() when not(default()) { /* */ }\n  }\n}\n\n\n.foo (@bg: #f5f5f5, @color: #900) {\n  background: @bg;\n  color: @color;\n}\n.unimportant {\n  .foo();\n}\n.important {\n  .foo() !important;\n}\n\n\n.unimportant {\n  background: #f5f5f5;\n  color: #900;\n}\n.important {\n  background: #f5f5f5 !important;\n  color: #900 !important;\n}\n\n\n.border-radius(@radius) {\n  -webkit-border-radius: @radius;\n     -moz-border-radius: @radius;\n          border-radius: @radius;\n}\n\n\n#header {\n  .border-radius(4px);\n}\n.button {\n  .border-radius(6px);\n}\n\n\n.border-radius(@radius: 5px) {\n  -webkit-border-radius: @radius;\n     -moz-border-radius: @radius;\n          border-radius: @radius;\n}\n\n\n#header {\n  .border-radius;\n}\n\n\n.wrap() {\n  text-wrap: wrap;\n  white-space: -moz-pre-wrap;\n  white-space: pre-wrap;\n  word-wrap: break-word;\n}\n\npre { .wrap }\n\n\npre {\n  text-wrap: wrap;\n  white-space: -moz-pre-wrap;\n  white-space: pre-wrap;\n  word-wrap: break-word;\n}\n\n\n.mixin(@color) {\n  color-1: @color;\n}\n.mixin(@color; @padding: 2) {\n  color-2: @color;\n  padding-2: @padding;\n}\n.mixin(@color; @padding; @margin: 2) {\n  color-3: @color;\n  padding-3: @padding;\n  margin: @margin @margin @margin @margin;\n}\n.some .selector div {\n  .mixin(#008000);\n}\n\n\n.some .selector div {\n  color-1: #008000;\n  color-2: #008000;\n  padding-2: 2;\n}\n\n\n.mixin(@color: black; @margin: 10px; @padding: 20px) {\n  color: @color;\n  margin: @margin;\n  padding: @padding;\n}\n.class1 {\n  .mixin(@margin: 20px; @color: #33acfe);\n}\n.class2 {\n  .mixin(#efca44; @padding: 40px);\n}\n\n\n.class1 {\n  color: #33acfe;\n  margin: 20px;\n  padding: 20px;\n}\n.class2 {\n  color: #efca44;\n  margin: 10px;\n  padding: 40px;\n}\n\n\n.box-shadow(@x: 0; @y: 0; @blur: 1px; @color: #000) {\n  -webkit-box-shadow: @arguments;\n     -moz-box-shadow: @arguments;\n          box-shadow: @arguments;\n}\n.big-block {\n  .box-shadow(2px; 5px);\n}\n\n\n.big-block {\n  -webkit-box-shadow: 2px 5px 1px #000;\n     -moz-box-shadow: 2px 5px 1px #000;\n          box-shadow: 2px 5px 1px #000;\n}\n\n\n.mixin(/* ... */) {}        // matches 0-N arguments\n.mixin() {}           // matches exactly 0 arguments\n.mixin(@a: 1) {}      // matches 0-1 arguments\n.mixin(@a: 1; /* ... */) {} // matches 0-N arguments\n.mixin(@a; /* ... */) {}    // matches 1-N arguments\n\n\n.mixin(@a; @rest...) {\n   // @rest is bound to arguments after @a\n   // @arguments is bound to all arguments\n}\n\n\n.mixin(@s; @color) { /* ... */ }\n\n.class {\n  .mixin(@switch; #888);\n}\n\n\n.mixin(dark; @color) {\n  color: darken(@color, 10%);\n}\n.mixin(light; @color) {\n  color: lighten(@color, 10%);\n}\n.mixin(@_; @color) {\n  display: block;\n}\n\n\n@switch: light;\n\n.class {\n  .mixin(@switch; #888);\n}\n\n\n.class {\n  color: #a2a2a2;\n  display: block;\n}\n\n\n.mixin(@a) {\n  color: @a;\n}\n.mixin(@a; @b) {\n  color: fade(@a; @b);\n}\n\n\n.mixin() {\n  @width:  100%;\n  @height: 200px;\n}\n\n.caller {\n  .mixin();\n  width:  @width;\n  height: @height;\n}\n\n\n.caller {\n  width:  100%;\n  height: 200px;\n}\n\n\n.average(@x, @y) {\n  @average: ((@x + @y) / 2);\n}\n\ndiv {\n  .average(16px, 50px); // "call" the mixin\n  padding: @average;    // use its "return" value\n}\n\n\ndiv {\n  padding: 33px;\n}\n\n\n.mixin() {\n  @size: in-mixin;\n  @definedOnlyInMixin: in-mixin;\n}\n\n.class {\n  margin: @size @definedOnlyInMixin;\n  .mixin();\n}\n\n@size: globally-defined-value; // callers parent scope - no protection\n\n\n.class {\n  margin: in-mixin in-mixin;\n}\n\n\n.unlock(@value) { // outer mixin\n  .doSomething() { // nested mixin\n    declaration: @value;\n  }\n}\n\n#namespace {\n  .unlock(5); // unlock doSomething mixin\n  .doSomething(); //nested mixin was copied here and is usable\n}\n\n\n#namespace {\n  declaration: 5;\n}\n\n\n// declare detached ruleset\n@detached-ruleset: { background: red; };\n\n// use detached ruleset\n.top {\n    @detached-ruleset();\n}\n\n\n.top {\n  background: red;\n}\n\n\n.desktop-and-old-ie(@rules) {\n  @media screen and (min-width: 1200px) { @rules(); }\n  html.lt-ie9 &                         { @rules(); }\n}\n\nheader {\n  background-color: blue;\n\n  .desktop-and-old-ie({\n    background-color: red;\n  });\n}\n\n\nheader {\n  background-color: blue;\n}\n@media screen and (min-width: 1200px) {\n  header {\n    background-color: red;\n  }\n}\nhtml.lt-ie9 header {\n  background-color: red;\n}\n\n\n@my-ruleset: {\n    .my-selector {\n      background-color: black;\n    }\n  };\n\n\n@my-ruleset: {\n    .my-selector {\n      @media tv {\n        background-color: black;\n      }\n    }\n  };\n@media (orientation:portrait) {\n    @my-ruleset();\n}\n\n\n@media (orientation: portrait) and tv {\n  .my-selector {\n    background-color: black;\n  }\n}\n\n\n// detached ruleset with a mixin\n@detached-ruleset: {\n    .mixin() {\n        color:blue;\n    }\n};\n// call detached ruleset\n.caller {\n    @detached-ruleset();\n    .mixin();\n}\n\n\n.caller {\n  color: blue;\n}\n\n\n@detached-ruleset: {\n    @color:blue; // this variable is private\n};\n.caller {\n    color: @color; // syntax error\n}\n\n\n@detached-ruleset: {\n  caller-variable: @caller-variable; // variable is undefined here\n  .caller-mixin(); // mixin is undefined here\n};\n\nselector {\n  // use detached ruleset\n  @detached-ruleset();\n\n  // define variable and mixin needed inside the detached ruleset\n  @caller-variable: value;\n  .caller-mixin() {\n    variable: declaration;\n  }\n}\n\n\nselector {\n  caller-variable: value;\n  variable: declaration;\n}\n\n\n@variable: global;\n@detached-ruleset: {\n  // will use global variable, because it is accessible\n  // from detached-ruleset definition\n  variable: @variable;\n};\n\nselector {\n  @detached-ruleset();\n  @variable: value; // variable defined in caller - will be ignored\n}\n\n\nselector {\n  variable: global;\n}\n\n\n@detached-1: { scope-detached: @one @two; };\n.one {\n  @one: visible;\n  .two {\n    @detached-2: @detached-1; // copying/renaming ruleset\n    @two: visible; // ruleset can not see this variable\n  }\n}\n\n.use-place {\n  .one > .two();\n  @detached-2();\n}\n\n\n#space {\n  .importer-1() {\n    @detached: { scope-detached: @variable; }; // define detached ruleset\n  }\n}\n\n.importer-2() {\n  @variable: value; // unlocked detached ruleset CAN see this variable\n  #space > .importer-1(); // unlock/import detached ruleset\n}\n\n.use-place {\n  .importer-2(); // unlock/import detached ruleset second time\n   @detached();\n}\n\n\n.use-place {\n  scope-detached: value;\n}\n\n@my-ruleset:{.my-selector{@media tv{background-color:black;}}};\n\n.foo {\n  background: #900;\n}\n@import "this-is-valid.less";\n\n\n@import "foo";      // foo.less is imported\n@import "foo.less"; // foo.less is imported\n@import "foo.php";  // foo.php imported as a less file\n@import "foo.css";  // statement left in place, as-is\n\n\n.navbar:extend(.navbar all) {}\n\n\n@import (less) "foo.css";\n\n\n@import (css) "foo.less";\n\n\n@import "foo.less";\n\n\n@import (once) "foo.less";\n@import (once) "foo.less"; // this statement will be ignored\n\n\n// file: foo.less\n.a {\n  color: green;\n}\n// file: main.less\n@import (multiple) "foo.less";\n@import (multiple) "foo.less";\n\n\n.a {\n  color: green;\n}\n.a {\n  color: green;\n}\n\n\n.mixin (@a) when (lightness(@a) >= 50%) {\n  background-color: black;\n}\n.mixin (@a) when (lightness(@a) < 50%) {\n  background-color: white;\n}\n.mixin (@a) {\n  color: @a;\n}\n\n\n.class1 { .mixin(#ddd) }\n.class2 { .mixin(#555) }\n\n\n.class1 {\n  background-color: black;\n  color: #ddd;\n}\n.class2 {\n  background-color: white;\n  color: #555;\n}\n\n\n.truth (@a) when (@a) { /* ... */ }\n.truth (@a) when (@a = true) { /* ... */ }\n\n\n.class {\n  .truth(40); // Will not match any of the above definitions.\n}\n\n\n@media: mobile;\n\n.mixin (@a) when (@media = mobile) { /* ... */ }\n.mixin (@a) when (@media = desktop) { /* ... */ }\n\n.max (@a; @b) when (@a > @b) { width: @a }\n.max (@a; @b) when (@a < @b) { width: @b }\n\n\n.mixin (@a) when (isnumber(@a)) and (@a > 0) { /* ... */ }\n\n\n.mixin (@a) when (@a > 10), (@a < -10) { /* ... */ }\n\n\n.mixin (@b) when not (@b > 0) { /* ... */ }\n\n\n.mixin (@a; @b: 0) when (isnumber(@b)) { /* ... */ }\n.mixin (@a; @b: black) when (iscolor(@b)) { /* ... */ }\n\n\n.mixin (@a) when (@a > 0) { /* ... */  }\n.mixin (@a) when (default()) { /* ... */ } // matches only if first mixin does not, i.e. when @a <= 0\n\n\n.my-optional-style() when (@my-option = true) {\n  button {\n    color: white;\n  }\n}\n.my-optional-style();\n\n\nbutton when (@my-option = true) {\n  color: white;\n}\n\n\n& when (@my-option = true) {\n  button {\n    color: white;\n  }\n  a {\n    color: blue;\n  }\n}\n\n\n.loop(@counter) when (@counter > 0) {\n  .loop((@counter - 1));    // next iteration\n  width: (10px * @counter); // code for each iteration\n}\n\ndiv {\n  .loop(5); // launch the loop\n}\n\n\ndiv {\n  width: 10px;\n  width: 20px;\n  width: 30px;\n  width: 40px;\n  width: 50px;\n}\n\n\n.generate-columns(4);\n\n.generate-columns(@n, @i: 1) when (@i =< @n) {\n  .column-@{i} {\n    width: (@i * 100% / @n);\n  }\n  .generate-columns(@n, (@i + 1));\n}\n\n\n.column-1 {\n  width: 25%;\n}\n.column-2 {\n  width: 50%;\n}\n.column-3 {\n  width: 75%;\n}\n.column-4 {\n  width: 100%;\n}\n\n\n.mixin() {\n  box-shadow+: inset 0 0 10px #555;\n}\n.myclass {\n  .mixin();\n  box-shadow+: 0 0 20px black;\n}\n\n\n.myclass {\n  box-shadow: inset 0 0 10px #555, 0 0 20px black;\n}\n\n\n.mixin() {\n  transform+_: scale(2);\n}\n.myclass {\n  .mixin();\n  transform+_: rotate(15deg);\n}\n\n\n.myclass {\n  transform: scale(2) rotate(15deg);\n}\n\n\na {\n  color: blue;\n  &:hover {\n    color: green;\n  }\n}\n\n\na {\n  color: blue;\n}\n\na:hover {\n  color: green;\n}\n\n\n.button {\n  &-ok {\n    background-image: url("ok.png");\n  }\n  &-cancel {\n    background-image: url("cancel.png");\n  }\n\n  &-custom {\n    background-image: url("custom.png");\n  }\n}\n\n\n.button-ok {\n  background-image: url("ok.png");\n}\n.button-cancel {\n  background-image: url("cancel.png");\n}\n.button-custom {\n  background-image: url("custom.png");\n}\n\n\n.link {\n  & + & {\n    color: red;\n  }\n\n  & & {\n    color: green;\n  }\n\n  && {\n    color: blue;\n  }\n\n  &, &ish {\n    color: cyan;\n  }\n}\n\n\n.link + .link {\n  color: red;\n}\n.link .link {\n  color: green;\n}\n.link.link {\n  color: blue;\n}\n.link, .linkish {\n  color: cyan;\n}\n\n\n.grand {\n  .parent {\n    & > & {\n      color: red;\n    }\n\n    & & {\n      color: green;\n    }\n\n    && {\n      color: blue;\n    }\n\n    &, &ish {\n      color: cyan;\n    }\n  }\n}\n\n\n.grand .parent > .grand .parent {\n  color: red;\n}\n.grand .parent .grand .parent {\n  color: green;\n}\n.grand .parent.grand .parent {\n  color: blue;\n}\n.grand .parent,\n.grand .parentish {\n  color: cyan;\n}\n\n\n.header {\n  .menu {\n    border-radius: 5px;\n    .no-borderradius & {\n      background-image: url(\'images/button-background.png\');\n    }\n  }\n}\n\n\n.header .menu {\n  border-radius: 5px;\n}\n.no-borderradius .header .menu {\n  background-image: url(\'images/button-background.png\');\n}\n\n\np, a, ul, li {\n  border-top: 2px dotted #366;\n  & + & {\n    border-top: 0;\n  }\n}\n\n\np,\na,\nul,\nli {\n  border-top: 2px dotted #366;\n}\np + p,\np + a,\np + ul,\np + li,\na + p,\na + a,\na + ul,\na + li,\nul + p,\nul + a,\nul + ul,\nul + li,\nli + p,\nli + a,\nli + ul,\nli + li {\n  border-top: 0;\n}\n\n.foobar {\n  &:extend(.foo);\n}\n\n.thing {\n  &:hover {\n    background-color: blue;\n    .thing-child {}\n  }\n}\n\n.foo,\n  // Comment\n.bar {\n  // Comment\n  color: red; // Comment\n}\n\n// Variables\n@link-color: #428bca; // Comment\n\n[href]:hover &, // Comment\'\n[href]:focus &, // Comment"\n[href]:active & {\n  .tooltip {\n    opacity: 1;\n  }\n}\n\n// Usage\n@import // Comment\n  "@{themes}/tidal-wave.less";\n\n// Mixin with escaped /\n.margin-bottom-1\\/3() {\n  margin-bottom: 0.8rem;\n}\n\nlabel {\n  .margin-bottom-1\\/3;\n}\n\n// whitespace between variable and colon, #2925 #4090\n@FoO : bar;\n\n// should not parse as custom-selector\n@custom-selector     :--icon #id;\n\n// extend #7977\n.class {\n  &:extend(.some-class .some-other-class .some-very-loooooooooooooong-class all);\n}\n.class {\n  &:extend(\n    .some-class .some-other-class .some-very-loooooooooooooong-class all\n  );\n}\n.class {\n  &:extend(.some-class .some-other-class .some-very-loooooooooooooong-class .some-very-loooooooooooooong-class all);\n}\n\n// #8177\n.hello {\n  &:extend(.input:disabled)}\n\n// #6082\nmargin: 0 @spacing-medium 0 -(@spacing-xxlarge + @spacing-medium);\n'
        expected = '@nice-blue: #5b83ad;\n@light-blue: @nice-blue + #111;\n\n#header {\n  color: @light-blue;\n}\n\n#header {\n  color: #6c94be;\n}\n\n.bordered {\n  border-top: dotted 1px black;\n  border-bottom: solid 2px black;\n}\n\n#menu a {\n  color: #111;\n  .bordered;\n}\n\n.post a {\n  color: red;\n  .bordered;\n}\n\n#header {\n  color: black;\n}\n#header .navigation {\n  font-size: 12px;\n}\n#header .logo {\n  width: 300px;\n}\n\n#header {\n  color: black;\n  .navigation {\n    font-size: 12px;\n  }\n  .logo {\n    width: 300px;\n  }\n}\n\n.clearfix {\n  display: block;\n  zoom: 1;\n\n  &:after {\n    content: " ";\n    display: block;\n    font-size: 0;\n    height: 0;\n    clear: both;\n    visibility: hidden;\n  }\n}\n\n.screen-color {\n  @media screen {\n    color: green;\n    @media (min-width: 768px) {\n      color: red;\n    }\n  }\n  @media tv {\n    color: black;\n  }\n}\n\n@media screen {\n  .screen-color {\n    color: green;\n  }\n}\n@media screen and (min-width: 768px) {\n  .screen-color {\n    color: red;\n  }\n}\n@media tv {\n  .screen-color {\n    color: black;\n  }\n}\n\n#a {\n  color: blue;\n  @font-face {\n    src: made-up-url;\n  }\n  padding: 2 2 2 2;\n}\n\n#a {\n  color: blue;\n}\n@font-face {\n  src: made-up-url;\n}\n#a {\n  padding: 2 2 2 2;\n}\n\n// numbers are converted into the same units\n@conversion-1: 5cm + 10mm; // result is 6cm\n@conversion-2: 2 - 3cm - 5mm; // result is -1.5cm\n\n// conversion is impossible\n@incompatible-units: 2 + 5px - 3cm; // result is 4px\n\n// example with variables\n@base: 5%;\n@filler: @base * 2; // result is 10%\n@other: @base + @filler; // result is 15%\n\n@base: 2cm * 3mm; // result is 6cm\n\n@color: #224488 / 2; //results in #112244\nbackground-color: #112244 + #111; // result is #223355\n\n.weird-element {\n  content: ~"^//* some horrible but needed css hack";\n}\n\n@base: #f04615;\n@width: 0.5;\n\n.class {\n  width: percentage(@width); // returns `50%`\n  color: saturate(@base, 5%);\n  background-color: spin(lighten(@base, 25%), 8);\n}\n\n#bundle {\n  .button {\n    display: block;\n    border: 1px solid black;\n    background-color: grey;\n    &:hover {\n      background-color: white;\n    }\n  }\n  .tab {\n    /* ... */\n  }\n  .citation {\n    /* ... */\n  }\n}\n\n#header a {\n  color: orange;\n  #bundle > .button;\n}\n\n@var: red;\n\n#page {\n  @var: white;\n  #header {\n    color: @var; // white\n  }\n}\n\n@var: red;\n\n#page {\n  #header {\n    color: @var; // white\n  }\n  @var: white;\n}\n\n/* One hell of a block\nstyle comment! */\n@var: red;\n\n// Get in line!\n@var: white;\n\n@import "library"; // library.less\n@import "typo.css";\n\na,\n.link {\n  color: #428bca;\n}\n.widget {\n  color: #fff;\n  background: #428bca;\n}\n\n// Variables\n@link-color: #428bca; // sea blue\n@link-color-hover: darken(@link-color, 10%);\n\n// Usage\na,\n.link {\n  color: @link-color;\n}\na:hover {\n  color: @link-color-hover;\n}\n.widget {\n  color: #fff;\n  background: @link-color;\n}\n\n// Variables\n@my-selector: banner;\n\n// Usage\n.@{my-selector} {\n  font-weight: bold;\n  line-height: 40px;\n  margin: 0 auto;\n}\n\n.banner {\n  font-weight: bold;\n  line-height: 40px;\n  margin: 0 auto;\n}\n\n// Variables\n@images: "../img";\n\n// Usage\nbody {\n  color: #444;\n  width: 100px;\n  background: url("/foo/@{images}/bar");\n  background: url("@{images}/white-sand.${width}.png");\n  background: url(@images);\n}\n\n// Variables\n@themes: "../../src/themes";\n\n// Usage\n@import "@{themes}/tidal-wave.less";\n\n@property: color;\n\n.widget {\n  @{property}: #0ee;\n  background-@{property}: #999;\n}\n\n.widget {\n  color: #0ee;\n  background-color: #999;\n}\n\n@fnord: "I am fnord.";\n@var: "fnord";\ncontent: @@var;\n\ncontent: "I am fnord.";\n\n.lazy-eval {\n  width: @var;\n}\n\n@var: @a;\n@a: 9%;\n\n.lazy-eval-scope {\n  width: @var;\n  @a: 9%;\n}\n\n@var: @a;\n@a: 100%;\n\n.lazy-eval-scope {\n  width: 9%;\n}\n\n@var: 0;\n.class {\n  @var: 1;\n  .brass {\n    @var: 2;\n    three: @var;\n    @var: 3;\n  }\n  one: @var;\n}\n\n.class {\n  one: 1;\n}\n.class .brass {\n  three: 3;\n}\n\n// library\n@base-color: green;\n@dark-color: darken(@base-color, 10%);\n\n// use of library\n@import "library.less";\n@base-color: red;\n\nnav ul {\n  &:extend(.inline);\n  background: blue;\n}\n\nnav ul {\n  &:extend(.inline);\n  background: blue;\n}\n.inline {\n  color: red;\n}\n\nnav ul {\n  background: blue;\n}\n.inline,\nnav ul {\n  color: red;\n}\n\n.a:extend(.b) {\n}\n\n// the above block does the same thing as the below block\n.a {\n  &:extend(.b);\n}\n\n.c:extend(.d all) {\n  // extends all instances of ".d" e.g. ".x.d" or ".d.x"\n}\n.c:extend(.d) {\n  // extends only instances where the selector will be output as just ".d"\n}\n\n.e:extend(.f) {\n}\n.e:extend(.g) {\n}\n\n// the above an the below do the same thing\n.e:extend(.f, .g) {\n}\n\n.big-division,\n.big-bag:extend(.bag),\n.big-bucket:extend(.bucket) {\n  // body\n}\n\npre:hover,\n.some-class {\n  &:extend(div pre);\n}\n\npre:hover:extend(div pre),\n.some-class:extend(div pre) {\n}\n\n.bucket {\n  tr {\n    // nested ruleset with target selector\n    color: blue;\n  }\n}\n.some-class:extend(.bucket tr) {\n} // nested ruleset is recognized\n\n.bucket tr,\n.some-class {\n  color: blue;\n}\n\n.bucket {\n  tr & {\n    // nested ruleset with target selector\n    color: blue;\n  }\n}\n.some-class:extend(tr .bucket) {\n} // nested ruleset is recognized\n\ntr .bucket,\n.some-class {\n  color: blue;\n}\n\n.a.class,\n.class.a,\n.class > .a {\n  color: blue;\n}\n.test:extend(.class) {\n} // this will NOT match the any selectors above\n\n*.class {\n  color: blue;\n}\n.noStar:extend(.class) {\n} // this will NOT match the *.class selector\n\n*.class {\n  color: blue;\n}\n\nlink:hover:visited {\n  color: blue;\n}\n.selector:extend(link:visited:hover) {\n}\n\nlink:hover:visited {\n  color: blue;\n}\n\n:nth-child(1n + 3) {\n  color: blue;\n}\n.child:extend(:nth-child(n + 3)) {\n}\n\n:nth-child(1n + 3) {\n  color: blue;\n}\n\n[title="identifier"] {\n  color: blue;\n}\n[title="identifier"] {\n  color: blue;\n}\n[title="identifier"] {\n  color: blue;\n}\n\n.noQuote:extend([title="identifier"]) {\n}\n.singleQuote:extend([title="identifier"]) {\n}\n.doubleQuote:extend([title="identifier"]) {\n}\n\n[title="identifier"],\n.noQuote,\n.singleQuote,\n.doubleQuote {\n  color: blue;\n}\n\n[title="identifier"],\n.noQuote,\n.singleQuote,\n.doubleQuote {\n  color: blue;\n}\n\n[title="identifier"],\n.noQuote,\n.singleQuote,\n.doubleQuote {\n  color: blue;\n}\n\n.a.b.test,\n.test.c {\n  color: orange;\n}\n.test {\n  &:hover {\n    color: green;\n  }\n}\n\n.replacement:extend(.test all) {\n}\n\n.a.b.test,\n.test.c,\n.a.b.replacement,\n.replacement.c {\n  color: orange;\n}\n.test:hover,\n.replacement:hover {\n  color: green;\n}\n\n@variable: .bucket;\n@{variable} {\n  // interpolated selector\n  color: blue;\n}\n.some-class:extend(.bucket) {\n} // does nothing, no match is found\n\n.bucket {\n  color: blue;\n}\n.some-class:extend(@{variable}) {\n} // interpolated selector matches nothing\n@variable: .bucket;\n\n.bucket {\n  color: blue;\n}\n\n.bucket {\n  color: blue;\n}\n@{variable}:extend(.bucket) {\n}\n@variable: .selector;\n\n.bucket,\n.selector {\n  color: blue;\n}\n\n@media print {\n  .screenClass:extend(.selector) {\n  } // extend inside media\n  .selector {\n    // this will be matched - it is in the same media\n    color: black;\n  }\n}\n.selector {\n  // ruleset on top of style sheet - extend ignores it\n  color: red;\n}\n@media screen {\n  .selector {\n    // ruleset inside another media - extend ignores it\n    color: blue;\n  }\n}\n\n@media print {\n  .selector,\n  .screenClass {\n    /*  ruleset inside the same media was extended */\n    color: black;\n  }\n}\n.selector {\n  /* ruleset on top of style sheet was ignored */\n  color: red;\n}\n@media screen {\n  .selector {\n    /* ruleset inside another media was ignored */\n    color: blue;\n  }\n}\n\n@media screen {\n  .screenClass:extend(.selector) {\n  } // extend inside media\n  @media (min-width: 1023px) {\n    .selector {\n      // ruleset inside nested media - extend ignores it\n      color: blue;\n    }\n  }\n}\n\n@media screen and (min-width: 1023px) {\n  .selector {\n    /* ruleset inside another nested media was ignored */\n    color: blue;\n  }\n}\n\n@media screen {\n  .selector {\n    /* ruleset inside nested media - top level extend works */\n    color: blue;\n  }\n  @media (min-width: 1023px) {\n    .selector {\n      /* ruleset inside nested media - top level extend works */\n      color: blue;\n    }\n  }\n}\n\n.topLevel:extend(.selector) {\n} /* top level extend matches everything */\n\n@media screen {\n  .selector,\n  .topLevel {\n    /* ruleset inside media was extended */\n    color: blue;\n  }\n}\n@media screen and (min-width: 1023px) {\n  .selector,\n  .topLevel {\n    /* ruleset inside nested media was extended */\n    color: blue;\n  }\n}\n\n.alert-info,\n.widget {\n  /* declarations */\n}\n\n.alert:extend(.alert-info, .widget) {\n}\n\n.alert-info,\n.widget,\n.alert,\n.alert {\n  /* declarations */\n}\n\n.animal {\n  background-color: black;\n  color: white;\n}\n\n.animal {\n  background-color: black;\n  color: white;\n}\n.bear {\n  background-color: brown;\n}\n\n.animal {\n  background-color: black;\n  color: white;\n}\n.bear {\n  &:extend(.animal);\n  background-color: brown;\n}\n\n.my-inline-block() {\n  display: inline-block;\n  font-size: 0;\n}\n.thing1 {\n  .my-inline-block;\n}\n.thing2 {\n  .my-inline-block;\n}\n\n.thing1 {\n  display: inline-block;\n  font-size: 0;\n}\n.thing2 {\n  display: inline-block;\n  font-size: 0;\n}\n\n.my-inline-block {\n  display: inline-block;\n  font-size: 0;\n}\n.thing1 {\n  &:extend(.my-inline-block);\n}\n.thing2 {\n  &:extend(.my-inline-block);\n}\n\n.my-inline-block,\n.thing1,\n.thing2 {\n  display: inline-block;\n  font-size: 0;\n}\n\nli.list > a {\n  // list styles\n}\nbutton.list-style {\n  &:extend(li.list > a); // use the same list styles\n}\n\n.a,\n#b {\n  color: red;\n}\n.mixin-class {\n  .a();\n}\n.mixin-id {\n  #b();\n}\n\n.a,\n#b {\n  color: red;\n}\n.mixin-class {\n  color: red;\n}\n.mixin-id {\n  color: red;\n}\n\n// these two statements do the same thing:\n.a();\n.a;\n\n.my-mixin {\n  color: black;\n}\n.my-other-mixin() {\n  background: white;\n}\n.class {\n  .my-mixin;\n  .my-other-mixin;\n}\n\n.my-mixin {\n  color: black;\n}\n.class {\n  color: black;\n  background: white;\n}\n\n.my-hover-mixin() {\n  &:hover {\n    border: 1px solid red;\n  }\n}\nbutton {\n  .my-hover-mixin();\n}\n\nbutton:hover {\n  border: 1px solid red;\n}\n\n#outer {\n  .inner {\n    color: red;\n  }\n}\n\n.c {\n  #outer > .inner;\n}\n\n// all do the same thing\n#outer > .inner;\n#outer > .inner();\n#outer .inner;\n#outer .inner();\n#outer.inner;\n#outer.inner();\n\n#my-library {\n  .my-mixin() {\n    color: black;\n  }\n}\n// which can be used like this\n.class {\n  #my-library > .my-mixin();\n}\n\n#namespace when (@mode=huge) {\n  .mixin() {\n    /* */\n  }\n}\n\n#namespace {\n  .mixin() when (@mode=huge) {\n    /* */\n  }\n}\n\n#sp_1 when (default()) {\n  #sp_2 when (default()) {\n    .mixin() when not(default()) {\n      /* */\n    }\n  }\n}\n\n.foo (@bg: #f5f5f5, @color: #900) {\n  background: @bg;\n  color: @color;\n}\n.unimportant {\n  .foo();\n}\n.important {\n  .foo() !important;\n}\n\n.unimportant {\n  background: #f5f5f5;\n  color: #900;\n}\n.important {\n  background: #f5f5f5 !important;\n  color: #900 !important;\n}\n\n.border-radius(@radius) {\n  -webkit-border-radius: @radius;\n  -moz-border-radius: @radius;\n  border-radius: @radius;\n}\n\n#header {\n  .border-radius(4px);\n}\n.button {\n  .border-radius(6px);\n}\n\n.border-radius(@radius: 5px) {\n  -webkit-border-radius: @radius;\n  -moz-border-radius: @radius;\n  border-radius: @radius;\n}\n\n#header {\n  .border-radius;\n}\n\n.wrap() {\n  text-wrap: wrap;\n  white-space: -moz-pre-wrap;\n  white-space: pre-wrap;\n  word-wrap: break-word;\n}\n\npre {\n  .wrap;\n}\n\npre {\n  text-wrap: wrap;\n  white-space: -moz-pre-wrap;\n  white-space: pre-wrap;\n  word-wrap: break-word;\n}\n\n.mixin(@color) {\n  color-1: @color;\n}\n.mixin(@color; @padding: 2) {\n  color-2: @color;\n  padding-2: @padding;\n}\n.mixin(@color; @padding; @margin: 2) {\n  color-3: @color;\n  padding-3: @padding;\n  margin: @margin @margin @margin @margin;\n}\n.some .selector div {\n  .mixin(#008000);\n}\n\n.some .selector div {\n  color-1: #008000;\n  color-2: #008000;\n  padding-2: 2;\n}\n\n.mixin(@color: black; @margin: 10px; @padding: 20px) {\n  color: @color;\n  margin: @margin;\n  padding: @padding;\n}\n.class1 {\n  .mixin(@margin: 20px; @color: #33acfe);\n}\n.class2 {\n  .mixin(#efca44; @padding: 40px);\n}\n\n.class1 {\n  color: #33acfe;\n  margin: 20px;\n  padding: 20px;\n}\n.class2 {\n  color: #efca44;\n  margin: 10px;\n  padding: 40px;\n}\n\n.box-shadow(@x: 0; @y: 0; @blur: 1px; @color: #000) {\n  -webkit-box-shadow: @arguments;\n  -moz-box-shadow: @arguments;\n  box-shadow: @arguments;\n}\n.big-block {\n  .box-shadow(2px; 5px);\n}\n\n.big-block {\n  -webkit-box-shadow: 2px 5px 1px #000;\n  -moz-box-shadow: 2px 5px 1px #000;\n  box-shadow: 2px 5px 1px #000;\n}\n\n.mixin(/* ... */) {\n} // matches 0-N arguments\n.mixin() {\n} // matches exactly 0 arguments\n.mixin(@a: 1) {\n} // matches 0-1 arguments\n.mixin(@a: 1; /* ... */) {\n} // matches 0-N arguments\n.mixin(@a; /* ... */) {\n} // matches 1-N arguments\n\n.mixin(@a; @rest...) {\n  // @rest is bound to arguments after @a\n  // @arguments is bound to all arguments\n}\n\n.mixin(@s; @color) {\n  /* ... */\n}\n\n.class {\n  .mixin(@switch; #888);\n}\n\n.mixin(dark; @color) {\n  color: darken(@color, 10%);\n}\n.mixin(light; @color) {\n  color: lighten(@color, 10%);\n}\n.mixin(@_; @color) {\n  display: block;\n}\n\n@switch: light;\n\n.class {\n  .mixin(@switch; #888);\n}\n\n.class {\n  color: #a2a2a2;\n  display: block;\n}\n\n.mixin(@a) {\n  color: @a;\n}\n.mixin(@a; @b) {\n  color: fade(@a; @b);\n}\n\n.mixin() {\n  @width: 100%;\n  @height: 200px;\n}\n\n.caller {\n  .mixin();\n  width: @width;\n  height: @height;\n}\n\n.caller {\n  width: 100%;\n  height: 200px;\n}\n\n.average(@x, @y) {\n  @average: ((@x + @y) / 2);\n}\n\ndiv {\n  .average(16px, 50px); // "call" the mixin\n  padding: @average; // use its "return" value\n}\n\ndiv {\n  padding: 33px;\n}\n\n.mixin() {\n  @size: in-mixin;\n  @definedOnlyInMixin: in-mixin;\n}\n\n.class {\n  margin: @size @definedOnlyInMixin;\n  .mixin();\n}\n\n@size: globally-defined-value; // callers parent scope - no protection\n\n.class {\n  margin: in-mixin in-mixin;\n}\n\n.unlock(@value) {\n  // outer mixin\n  .doSomething() {\n    // nested mixin\n    declaration: @value;\n  }\n}\n\n#namespace {\n  .unlock(5); // unlock doSomething mixin\n  .doSomething(); //nested mixin was copied here and is usable\n}\n\n#namespace {\n  declaration: 5;\n}\n\n// declare detached ruleset\n@detached-ruleset: {\n  background: red;\n};\n\n// use detached ruleset\n.top {\n  @detached-ruleset();\n}\n\n.top {\n  background: red;\n}\n\n.desktop-and-old-ie(@rules) {\n  @media screen and (min-width: 1200px) {\n    @rules();\n  }\n  html.lt-ie9 & {\n    @rules();\n  }\n}\n\nheader {\n  background-color: blue;\n\n  .desktop-and-old-ie({\n    background-color: red;\n  });\n}\n\nheader {\n  background-color: blue;\n}\n@media screen and (min-width: 1200px) {\n  header {\n    background-color: red;\n  }\n}\nhtml.lt-ie9 header {\n  background-color: red;\n}\n\n@my-ruleset: {\n  .my-selector {\n    background-color: black;\n  }\n};\n\n@my-ruleset: {\n  .my-selector {\n    @media tv {\n      background-color: black;\n    }\n  }\n};\n@media (orientation: portrait) {\n  @my-ruleset();\n}\n\n@media (orientation: portrait) and tv {\n  .my-selector {\n    background-color: black;\n  }\n}\n\n// detached ruleset with a mixin\n@detached-ruleset: {\n  .mixin() {\n    color: blue;\n  }\n};\n// call detached ruleset\n.caller {\n  @detached-ruleset();\n  .mixin();\n}\n\n.caller {\n  color: blue;\n}\n\n@detached-ruleset: {\n  @color: blue; // this variable is private\n};\n.caller {\n  color: @color; // syntax error\n}\n\n@detached-ruleset: {\n  caller-variable: @caller-variable; // variable is undefined here\n  .caller-mixin(); // mixin is undefined here\n};\n\nselector {\n  // use detached ruleset\n  @detached-ruleset();\n\n  // define variable and mixin needed inside the detached ruleset\n  @caller-variable: value;\n  .caller-mixin() {\n    variable: declaration;\n  }\n}\n\nselector {\n  caller-variable: value;\n  variable: declaration;\n}\n\n@variable: global;\n@detached-ruleset: {\n  // will use global variable, because it is accessible\n  // from detached-ruleset definition\n  variable: @variable;\n};\n\nselector {\n  @detached-ruleset();\n  @variable: value; // variable defined in caller - will be ignored\n}\n\nselector {\n  variable: global;\n}\n\n@detached-1: {\n  scope-detached: @one @two;\n};\n.one {\n  @one: visible;\n  .two {\n    @detached-2: @detached-1; // copying/renaming ruleset\n    @two: visible; // ruleset can not see this variable\n  }\n}\n\n.use-place {\n  .one > .two();\n  @detached-2();\n}\n\n#space {\n  .importer-1() {\n    @detached: {\n      scope-detached: @variable;\n    }; // define detached ruleset\n  }\n}\n\n.importer-2() {\n  @variable: value; // unlocked detached ruleset CAN see this variable\n  #space > .importer-1(); // unlock/import detached ruleset\n}\n\n.use-place {\n  .importer-2(); // unlock/import detached ruleset second time\n  @detached();\n}\n\n.use-place {\n  scope-detached: value;\n}\n\n@my-ruleset: {\n  .my-selector {\n    @media tv {\n      background-color: black;\n    }\n  }\n};\n\n.foo {\n  background: #900;\n}\n@import "this-is-valid.less";\n\n@import "foo"; // foo.less is imported\n@import "foo.less"; // foo.less is imported\n@import "foo.php"; // foo.php imported as a less file\n@import "foo.css"; // statement left in place, as-is\n\n.navbar:extend(.navbar all) {\n}\n\n@import (less) "foo.css";\n\n@import (css) "foo.less";\n\n@import "foo.less";\n\n@import (once) "foo.less";\n@import (once) "foo.less"; // this statement will be ignored\n\n// file: foo.less\n.a {\n  color: green;\n}\n// file: main.less\n@import (multiple) "foo.less";\n@import (multiple) "foo.less";\n\n.a {\n  color: green;\n}\n.a {\n  color: green;\n}\n\n.mixin (@a) when (lightness(@a) >= 50%) {\n  background-color: black;\n}\n.mixin (@a) when (lightness(@a) < 50%) {\n  background-color: white;\n}\n.mixin (@a) {\n  color: @a;\n}\n\n.class1 {\n  .mixin(#ddd);\n}\n.class2 {\n  .mixin(#555);\n}\n\n.class1 {\n  background-color: black;\n  color: #ddd;\n}\n.class2 {\n  background-color: white;\n  color: #555;\n}\n\n.truth (@a) when (@a) {\n  /* ... */\n}\n.truth (@a) when (@a = true) {\n  /* ... */\n}\n\n.class {\n  .truth(40); // Will not match any of the above definitions.\n}\n\n@media: mobile;\n\n.mixin (@a) when (@media = mobile) {\n  /* ... */\n}\n.mixin (@a) when (@media = desktop) {\n  /* ... */\n}\n\n.max (@a; @b) when (@a > @b) {\n  width: @a;\n}\n.max (@a; @b) when (@a < @b) {\n  width: @b;\n}\n\n.mixin (@a) when (isnumber(@a)) and (@a > 0) {\n  /* ... */\n}\n\n.mixin (@a) when (@a > 10), (@a < -10) {\n  /* ... */\n}\n\n.mixin (@b) when not (@b > 0) {\n  /* ... */\n}\n\n.mixin (@a; @b: 0) when (isnumber(@b)) {\n  /* ... */\n}\n.mixin (@a; @b: black) when (iscolor(@b)) {\n  /* ... */\n}\n\n.mixin (@a) when (@a > 0) {\n  /* ... */\n}\n.mixin (@a) when (default()) {\n  /* ... */\n} // matches only if first mixin does not, i.e. when @a <= 0\n\n.my-optional-style() when (@my-option = true) {\n  button {\n    color: white;\n  }\n}\n.my-optional-style();\n\nbutton when (@my-option = true) {\n  color: white;\n}\n\n& when (@my-option = true) {\n  button {\n    color: white;\n  }\n  a {\n    color: blue;\n  }\n}\n\n.loop(@counter) when (@counter > 0) {\n  .loop((@counter - 1)); // next iteration\n  width: (10px * @counter); // code for each iteration\n}\n\ndiv {\n  .loop(5); // launch the loop\n}\n\ndiv {\n  width: 10px;\n  width: 20px;\n  width: 30px;\n  width: 40px;\n  width: 50px;\n}\n\n.generate-columns(4);\n\n.generate-columns(@n, @i: 1) when (@i =< @n) {\n  .column-@{i} {\n    width: (@i * 100% / @n);\n  }\n  .generate-columns(@n, (@i + 1));\n}\n\n.column-1 {\n  width: 25%;\n}\n.column-2 {\n  width: 50%;\n}\n.column-3 {\n  width: 75%;\n}\n.column-4 {\n  width: 100%;\n}\n\n.mixin() {\n  box-shadow+: inset 0 0 10px #555;\n}\n.myclass {\n  .mixin();\n  box-shadow+: 0 0 20px black;\n}\n\n.myclass {\n  box-shadow:\n    inset 0 0 10px #555,\n    0 0 20px black;\n}\n\n.mixin() {\n  transform+_: scale(2);\n}\n.myclass {\n  .mixin();\n  transform+_: rotate(15deg);\n}\n\n.myclass {\n  transform: scale(2) rotate(15deg);\n}\n\na {\n  color: blue;\n  &:hover {\n    color: green;\n  }\n}\n\na {\n  color: blue;\n}\n\na:hover {\n  color: green;\n}\n\n.button {\n  &-ok {\n    background-image: url("ok.png");\n  }\n  &-cancel {\n    background-image: url("cancel.png");\n  }\n\n  &-custom {\n    background-image: url("custom.png");\n  }\n}\n\n.button-ok {\n  background-image: url("ok.png");\n}\n.button-cancel {\n  background-image: url("cancel.png");\n}\n.button-custom {\n  background-image: url("custom.png");\n}\n\n.link {\n  & + & {\n    color: red;\n  }\n\n  & & {\n    color: green;\n  }\n\n  && {\n    color: blue;\n  }\n\n  &,\n  &ish {\n    color: cyan;\n  }\n}\n\n.link + .link {\n  color: red;\n}\n.link .link {\n  color: green;\n}\n.link.link {\n  color: blue;\n}\n.link,\n.linkish {\n  color: cyan;\n}\n\n.grand {\n  .parent {\n    & > & {\n      color: red;\n    }\n\n    & & {\n      color: green;\n    }\n\n    && {\n      color: blue;\n    }\n\n    &,\n    &ish {\n      color: cyan;\n    }\n  }\n}\n\n.grand .parent > .grand .parent {\n  color: red;\n}\n.grand .parent .grand .parent {\n  color: green;\n}\n.grand .parent.grand .parent {\n  color: blue;\n}\n.grand .parent,\n.grand .parentish {\n  color: cyan;\n}\n\n.header {\n  .menu {\n    border-radius: 5px;\n    .no-borderradius & {\n      background-image: url("images/button-background.png");\n    }\n  }\n}\n\n.header .menu {\n  border-radius: 5px;\n}\n.no-borderradius .header .menu {\n  background-image: url("images/button-background.png");\n}\n\np,\na,\nul,\nli {\n  border-top: 2px dotted #366;\n  & + & {\n    border-top: 0;\n  }\n}\n\np,\na,\nul,\nli {\n  border-top: 2px dotted #366;\n}\np + p,\np + a,\np + ul,\np + li,\na + p,\na + a,\na + ul,\na + li,\nul + p,\nul + a,\nul + ul,\nul + li,\nli + p,\nli + a,\nli + ul,\nli + li {\n  border-top: 0;\n}\n\n.foobar {\n  &:extend(.foo);\n}\n\n.thing {\n  &:hover {\n    background-color: blue;\n    .thing-child {\n    }\n  }\n}\n\n.foo,\n  // Comment\n.bar {\n  // Comment\n  color: red; // Comment\n}\n\n// Variables\n@link-color: #428bca; // Comment\n\n[href]:hover &, // Comment\'\n[href]:focus &, // Comment"\n[href]:active & {\n  .tooltip {\n    opacity: 1;\n  }\n}\n\n// Usage\n@import // Comment\n  "@{themes}/tidal-wave.less";\n\n// Mixin with escaped /\n.margin-bottom-1\\/3() {\n  margin-bottom: 0.8rem;\n}\n\nlabel {\n  .margin-bottom-1\\/3;\n}\n\n// whitespace between variable and colon, #2925 #4090\n@FoO: bar;\n\n// should not parse as custom-selector\n@custom-selector: --icon #id;\n\n// extend #7977\n.class {\n  &:extend(.some-class\n    .some-other-class\n    .some-very-loooooooooooooong-class\n    all);\n}\n.class {\n  &:extend(.some-class\n    .some-other-class\n    .some-very-loooooooooooooong-class\n    all);\n}\n.class {\n  &:extend(.some-class\n    .some-other-class\n    .some-very-loooooooooooooong-class\n    .some-very-loooooooooooooong-class\n    all);\n}\n\n// #8177\n.hello {\n  &:extend(.input:disabled);\n}\n\n// #6082\nmargin: 0 @spacing-medium 0 -(@spacing-xxlarge + @spacing-medium);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="less.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_quotes_in_comments_less(self, prettier_binary):
        """Test: quotes-in-comments.less"""
        input_code = '// Animation   \n// \'\n.a { color: red }\n\n.aa:hover::after { content: "\\""; } // "\n    \n    \n.b { background:url(http://example.com); }   .b::after { content: "a"; }\n\n.bb { background:url(\'http://example.com/(foo)bar\'); }   .bb::after { content: "\'a"; } // """\n\n// Animation   !\n.c { color:red    }\n\n.d { color: red /* // */ }  .d::after { content: "\'"; }\n\n/*        fff\n   //   */     .d:hover::after {\n     // qw\'erty \n    content: "\'\'\'"; }\n   \n[href]:active  {\n  opacity:   // \'!\' "?"\n    1;\n}'
        expected = '// Animation\n// \'\n.a {\n  color: red;\n}\n\n.aa:hover::after {\n  content: \'"\';\n} // "\n\n.b {\n  background: url(http://example.com);\n}\n.b::after {\n  content: "a";\n}\n\n.bb {\n  background: url("http://example.com/(foo)bar");\n}\n.bb::after {\n  content: "\'a";\n} // """\n\n// Animation   !\n.c {\n  color: red;\n}\n\n.d {\n  color: red; /* // */\n}\n.d::after {\n  content: "\'";\n}\n\n/*        fff\n   //   */\n.d:hover::after {\n  // qw\'erty\n  content: "\'\'\'";\n}\n\n[href]:active {\n  opacity: // \'!\' "?"\n    1;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="quotes-in-comments.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestLookup:
    """Tests for lookup formatting."""

    def test_0000_lookup_less(self, prettier_binary):
        """Test: lookup.less"""
        input_code = '.average(@x, @y) {\n  @result: ((@x + @y) / 2);\n}\n\ndiv {\n  padding: .average(16px, 50px)   [   @result   ];\n}\n\ndiv {\n  padding: @foo   [   @bar   ];\n}\n'
        expected = '.average(@x, @y) {\n  @result: ((@x + @y) / 2);\n}\n\ndiv {\n  padding: .average(16px, 50px)[@result];\n}\n\ndiv {\n  padding: @foo[@bar];\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="lookup.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_lookup_1_less(self, prettier_binary):
        """Test: lookup-1.less"""
        input_code = '/* https://lesscss.org/features/#detached-rulesets-feature-property-variable-accessors */\n\n@config: {\n  option1: true;\n  option2: false;\n}\n\n/*\nTODO[prettier]:\nThe `@config   [   option1]` part should format as `@config[option1]`\n**/\n.mixin() when (@config   [   option1] = true) {\n  selected: value;\n}\n\n.box {\n  .mixin();\n}\n'
        expected = '/* https://lesscss.org/features/#detached-rulesets-feature-property-variable-accessors */\n\n@config: {\n  option1: true;\n  option2: false;\n};\n\n/*\nTODO[prettier]:\nThe `@config   [   option1]` part should format as `@config[option1]`\n**/\n.mixin() when (@config   [   option1] = true) {\n  selected: value;\n}\n\n.box {\n  .mixin();\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="lookup-1.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_lookup_2_less(self, prettier_binary):
        """Test: lookup-2.less"""
        input_code = '/* https://lesscss.org/features/#detached-rulesets-feature-property-variable-accessors */\n\n@config: {\n  @dark: {\n    primary: darkblue;\n  }\n  @light: {\n    primary: lightblue;\n  }\n}\n\n.box {\n  @lookup: dark;\n  color: @config[@@lookup][primary];\n  color: @config   [   @@lookup   ][   primary   ];\n  color: @config   [   @@lookup   ]   [   primary   ];\n}\n'
        expected = '/* https://lesscss.org/features/#detached-rulesets-feature-property-variable-accessors */\n\n@config: {\n  @dark: {\n    primary: darkblue;\n  };\n  @light: {\n    primary: lightblue;\n  };\n};\n\n.box {\n  @lookup: dark;\n  color: @config[@@lookup][primary];\n  color: @config[@@lookup][primary];\n  color: @config[@@lookup][primary];\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="lookup-2.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestNo_Semicolon:
    """Tests for no-semicolon formatting."""

    def test_0000_url_less(self, prettier_binary):
        """Test: url.less"""
        input_code = '@import ur\n  l(//fonts.googleapis.com/css?family=Open+Sans:400,400italic);\n'
        expected = '@import ur\n  l(//fonts.googleapis.com/css?family=Open+Sans:400,400italic);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="url.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestParens:
    """Tests for parens formatting."""

    def test_0000_test_2_less(self, prettier_binary):
        """Test: 2.less"""
        input_code = '.background-gradient(@cut) {\n    background: linear-gradient(\n        to right,\n\n\n        /* Should preserve empty lines */\n        @white 0%,\n        @white (@cut - 0.01%),\n        @portal-background @cut,\n        @portal-background 100%\n    );\n}\n'
        expected = '.background-gradient(@cut) {\n  background: linear-gradient(\n    to right,\n\n    /* Should preserve empty lines */ @white 0%,\n    @white (@cut - 0.01%),\n    @portal-background @cut,\n    @portal-background 100%\n  );\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="2.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_parens_less(self, prettier_binary):
        """Test: parens.less"""
        input_code = 'a {\n    prop1: func(1px,1px,1px,func(1px,1px,1px,func(1px,1px,1px)));\n    prop2: func( 1px ,1px ,1px ,func( 1px ,1px ,1px ,func( 1px ,1px ,1px ) ) );\n    prop3: func(1px, 1px, 1px, func(1px, 1px, 1px, func(1px, 1px, 1px)));\n    prop4: func( 1px , 1px , 1px , func( 1px , 1px , 1px , func( 1px , 1px , 1px ) ) );\n    prop5: func(  1px  ,  1px  ,  1px  ,  func(  1px  ,  1px  ,  1px  ,  func(  1px  ,  1px  ,  1px  )  )  );\n    prop6: func(\n        1px\n        ,\n        1px\n        ,\n        1px\n        ,\n        func(\n            1px\n            ,\n            1px\n            ,\n            1px\n            ,\n            func(\n                1px\n                ,\n                1px\n                ,\n                1px\n            )\n        )\n    );\n    prop7:\n        func(\n            1px\n            ,\n            1px\n            ,\n            1px\n            ,\n            func(\n                1px\n                ,\n                1px\n                ,\n                1px\n                ,\n                func(\n                    1px\n                    ,\n                    1px\n                    ,\n                    1px\n                )\n            )\n        );\n    prop8: very-very-very-very-very-very-vey-very-very-long-func(1px,1px,1px,very-very-very-very-very-very-vey-very-very-long-func(1px,1px,1px,very-very-very-very-very-very-vey-very-very-long-func(1px,1px,1px)));\n    prop9: very-very-very-very-very-very-vey-very-very-long-func(  1px  ,  1px  ,  1px  ,  very-very-very-very-very-very-vey-very-very-long-func(  1px  ,  1px  ,  1px  ,  very-very-very-very-very-very-vey-very-very-long-func(  1px  ,  1px  ,  1px  )  )  );\n    prop10:\n        very-very-very-very-very-very-vey-very-very-long-func(\n            1px\n            ,\n            1px\n            ,\n            1px\n            ,\n            very-very-very-very-very-very-vey-very-very-long-func(\n                1px\n                ,\n                1px\n                ,\n                1px,\n                very-very-very-very-very-very-vey-very-very-long-func(\n                    1px\n                    ,\n                    1px\n                    ,\n                    1px\n                )\n            )\n        );\n    prop11: very-very-very-very-very-very-vey-very-very-long-func(\n        1px\n        ,\n        1px\n        ,\n        1px\n        ,\n        very-very-very-very-very-very-vey-very-very-long-func(\n            1px\n            ,\n            1px\n            ,\n            1px,\n            very-very-very-very-very-very-vey-very-very-long-func(\n                1px\n                ,\n                1px\n                ,\n                1px\n            )\n        )\n    );\n}\n\n.foo {\n  --paddingC: calc(  var(  --widthB  )  /  2  );\n  content: attr(  data-title  );\n  color: var(  --main-bg-color  );\n  background-color: rgb(  255,  0,  0  );\n  background: element(  #css-source  );\n  padding-top: var(  --paddingC  );\n  margin: 1*1 (1)*1 1*(1) (1)*(1);\n  prop: -1*-1 -(-1)*-1 -1*-(-1) -(-1)*-(-1);\n  prop4: +1;\n  prop5: -1;\n  prop6: word + 1; /* word1 */\n  prop7: word - 1; /* word-1 */\n  prop8: +1 +1 +1 +1; /* +1 +1 +1 +1 */\n  prop9: -1 -1 -1 -1; /* -1 -1 -1 -1 */\n  prop10: (-1);\n  prop11: (+1);\n  prop12: 10px/8px;\n  prop13: round(1.5)/2 round(1.5) /2 round(1.5)/ 2 round(1.5) / 2;\n  prop14: 2/round(1.5) 2 /round(1.5) 2/ round(1.5) 2 / round(1.5);\n  prop15: (round(1.5)/2) (round(1.5) /2) (round(1.5)/ 2) (round(1.5) / 2);\n  prop16: (2/round(1.5)) (2 /round(1.5)) (2/ round(1.5)) (2 / round(1.5));\n  prop26: 8px/2px 8px /1 1/ 2px 1 / 2;\n  prop27: 8px/2px 8px/1 1/2px 1/2;\n  prop28: 8px / 2px 8px / 1 1 / 2px 1 / 2;\n  prop29: (8px/2px) (8px/1) (1/2px) (1/2);\n  prop30: (8px / 2px) (8px / 1) (1 / 2px) (1 / 2);\n  prop32: func(8px/2);\n  prop33: 5px + 8px/2px;\n  prop34: func(+20px, + 20px);\n  prop35: 1+1+1+1;\n  prop36: 1 + 1 + 1 + 1;\n  prop37: 1 +1 1 +1;\n  prop38: ++1;\n  prop39: ++(1);\n  prop40: --1;\n  prop41: --(1);\n  prop42: 1px+1px+1px+1px;\n  prop43: 1px + 1px + 1px + 1px;\n  prop44: -1+-1 -(-1)+-1 -1+-(-1) -(-1)+-(-1);\n  prop45: round(1.5)*2 round(1.5) *2 round(1.5)* 2 round(1.5) * 2;\n  prop46: 2*round(1.5) 2 *round(1.5) 2* round(1.5) 2 * round(1.5);\n  prop47: (round(1.5)*2) (round(1.5) *2) (round(1.5)* 2) (round(1.5) * 2);\n  prop48: (2*round(1.5)) (2 *round(1.5)) (2* round(1.5)) (2 * round(1.5));\n  prop53: @width*2 @width *2 @width* 2 @width * 2;\n  prop54: 2*@width 2 *@width 2* @width 2 * @width;\n  prop55: (@width*2) (@width *2) (@width* 2) (@width * 2);\n  prop56: (2*@width) (2 *@width) (2* @width) (2 * @width);\n  prop57: round(1.5)+2 round(1.5) +2 round(1.5)+ 2 round(1.5) + 2;\n  prop58: 2+round(1.5) 2 +round(1.5) 2+ round(1.5) 2 + round(1.5);\n  prop59: (round(1.5)+2) (round(1.5) +2) (round(1.5)+ 2) (round(1.5) + 2);\n  prop60: (2+round(1.5)) (2 +round(1.5)) (2+ round(1.5)) (2 + round(1.5));\n  prop65: @width+2 @width +2 @width+ 2 @width + 2;\n  prop66: 2+@width 2 +@width 2+ @width 2 + @width;\n  prop67: (@width+2) (@width +2) (@width+ 2) (@width + 2);\n  prop68: (2+@width) (2 +@width) (2+ @width) (2 + @width);\n  prop69: "test"+1 "test" +1 "test"+ 1 "test" + 1;\n  prop70: 1+"test" 1 +"test" 1+ "test" 1 + "test";\n  prop71: "test"-1 "test" -1 "test"- 1 "test" - 1;\n  prop72: 1-"test" 1 -"test" 1- "test" 1 - "test";\n  prop73: calc(100%*2px) calc(100% *2px) calc(100%* 2px) calc(100% * 2px);\n  prop74: calc(100%/2px) calc(100% /2px) calc(100%/ 2px) calc(100% / 2px);\n  prop75: calc(100%+2px) calc(100% +2px) calc(100%+ 2px) calc(100% + 2px);\n  prop76: calc(100%-2px) calc(100% -2px) calc(100%- 2px) calc(100% - 2px);\n  prop77: calc(-5px);\n  prop78: calc(+5px);\n  prop79: calc(-100px + 100px);\n  prop80: calc(+100px + 100px);\n  prop81: calc(100px  -  100px);\n  prop82: calc(100px  +  100px);\n}\n\n.bar {\n    prop1: attr(data-foo);\n    prop2: attr( data-foo );\n    prop3: attr(  data-foo  );\n    prop4: attr(\n        data-foo\n    );\n    prop5: attr(\n        data-foo\n    );\n    prop6:\n        attr(data-foo);\n    prop7:\n        attr(\n            data-foo\n        );\n    prop8:\n    attr(\n    data-foo\n    )\n    ;\n    prop9:"("attr(title)")";\n    prop10: "(" attr( title ) ")";\n    prop11:  "("  attr(  title  )  ")";\n    prop12: "("\n        attr(title)\n    ")";\n    prop13:\n        "("\n        attr(title)\n        ")";\n    prop14:\n        "("\n        attr(\n            title\n        )\n        ")";\n    prop15:\n    "("\n    attr(\n    title\n    )\n    ")"\n    ;\n    prop16: attr(length em);\n    prop17: attr(length  em);\n    prop18: attr(length   em);\n    prop19: attr(\n        length\n        em\n    );\n    prop20:attr(data-size em,20);\n    prop21: attr( data-size em , 20 );\n    prop22:  attr(  data-size  em  ,  20  );\n    prop23: attr(\n        data-size em,\n        20\n    );\n    prop24:\n        attr(\n            data-size em,\n            20\n        );\n    prop25:\n    attr(\n    data-size\n    em,\n    20\n    )\n    ;\n}\n\n.bar {\n    filter: progid:DXImageTransform.Microsoft.gradient(enabled=\'false\',startColorstr=\'#fff\',endColorstr=\'#000\');\n    filter: progid:DXImageTransform.Microsoft.Shadow(color=\'#042b47\', Direction=45, Strength=6) progid:DXImageTransform.Microsoft.Shadow(color=\'#042b47\', Direction=135, Strength=6);\n    -ms-filter: "progid:DXImageTransform.Microsoft.gradient(startColorstr=#fad59f, endColorstr=#fa9907)";\n}\n\n.unicode-ranges\n{\n    /* <unicode-range> values */\n    unicode-range: U+26;               /* single codepoint */\n    unicode-range: U+0-7F;\n    unicode-range: U+0025-00FF;        /* codepoint range */\n    unicode-range: U+4??;              /* wildcard range */\n    unicode-range: U+0025-00FF, U+4??; /* multiple values */\n}\n\n// no space after unary minus when followed by opening parenthesis, #13998\n.unary_minus_single {\n  margin: -(@a);\n}\n\n.unary_minus_multi_1 {\n  margin: 0 -(@a);\n}\n\n.unary_minus_multi_2 {\n  margin: 0  -( @a + @b );\n}\n\n.binary_minus {\n  margin: 0 - (@a);\n}\n'
        expected = 'a {\n  prop1: func(1px, 1px, 1px, func(1px, 1px, 1px, func(1px, 1px, 1px)));\n  prop2: func(1px, 1px, 1px, func(1px, 1px, 1px, func(1px, 1px, 1px)));\n  prop3: func(1px, 1px, 1px, func(1px, 1px, 1px, func(1px, 1px, 1px)));\n  prop4: func(1px, 1px, 1px, func(1px, 1px, 1px, func(1px, 1px, 1px)));\n  prop5: func(1px, 1px, 1px, func(1px, 1px, 1px, func(1px, 1px, 1px)));\n  prop6: func(1px, 1px, 1px, func(1px, 1px, 1px, func(1px, 1px, 1px)));\n  prop7: func(1px, 1px, 1px, func(1px, 1px, 1px, func(1px, 1px, 1px)));\n  prop8: very-very-very-very-very-very-vey-very-very-long-func(\n    1px,\n    1px,\n    1px,\n    very-very-very-very-very-very-vey-very-very-long-func(\n      1px,\n      1px,\n      1px,\n      very-very-very-very-very-very-vey-very-very-long-func(1px, 1px, 1px)\n    )\n  );\n  prop9: very-very-very-very-very-very-vey-very-very-long-func(\n    1px,\n    1px,\n    1px,\n    very-very-very-very-very-very-vey-very-very-long-func(\n      1px,\n      1px,\n      1px,\n      very-very-very-very-very-very-vey-very-very-long-func(1px, 1px, 1px)\n    )\n  );\n  prop10: very-very-very-very-very-very-vey-very-very-long-func(\n    1px,\n    1px,\n    1px,\n    very-very-very-very-very-very-vey-very-very-long-func(\n      1px,\n      1px,\n      1px,\n      very-very-very-very-very-very-vey-very-very-long-func(1px, 1px, 1px)\n    )\n  );\n  prop11: very-very-very-very-very-very-vey-very-very-long-func(\n    1px,\n    1px,\n    1px,\n    very-very-very-very-very-very-vey-very-very-long-func(\n      1px,\n      1px,\n      1px,\n      very-very-very-very-very-very-vey-very-very-long-func(1px, 1px, 1px)\n    )\n  );\n}\n\n.foo {\n  --paddingC: calc(var(--widthB) / 2);\n  content: attr(data-title);\n  color: var(--main-bg-color);\n  background-color: rgb(255, 0, 0);\n  background: element(#css-source);\n  padding-top: var(--paddingC);\n  margin: 1 * 1 (1) * 1 1 * (1) (1) * (1);\n  prop: -1 * -1 -(-1) * -1 -1 * -(-1) -(-1) * -(-1);\n  prop4: +1;\n  prop5: -1;\n  prop6: word + 1; /* word1 */\n  prop7: word - 1; /* word-1 */\n  prop8: +1 +1 +1 +1; /* +1 +1 +1 +1 */\n  prop9: -1 -1 -1 -1; /* -1 -1 -1 -1 */\n  prop10: (-1);\n  prop11: (+1);\n  prop12: 10px/8px;\n  prop13: round(1.5) / 2 round(1.5) / 2 round(1.5) / 2 round(1.5) / 2;\n  prop14: 2 / round(1.5) 2 / round(1.5) 2 / round(1.5) 2 / round(1.5);\n  prop15: (round(1.5) / 2) (round(1.5) / 2) (round(1.5) / 2) (round(1.5) / 2);\n  prop16: (2 / round(1.5)) (2 / round(1.5)) (2 / round(1.5)) (2 / round(1.5));\n  prop26: 8px/2px 8px /1 1/ 2px 1 / 2;\n  prop27: 8px/2px 8px/1 1/2px 1/2;\n  prop28: 8px / 2px 8px / 1 1 / 2px 1 / 2;\n  prop29: (8px/2px) (8px/1) (1/2px) (1/2);\n  prop30: (8px / 2px) (8px / 1) (1 / 2px) (1 / 2);\n  prop32: func(8px/2);\n  prop33: 5px + 8px/2px;\n  prop34: func(+20px, +20px);\n  prop35: 1+1+1+1;\n  prop36: 1 + 1 + 1 + 1;\n  prop37: 1 +1 1 +1;\n  prop38: ++1;\n  prop39: ++(1);\n  prop40: --1;\n  prop41: --(1);\n  prop42: 1px+1px+1px+1px;\n  prop43: 1px + 1px + 1px + 1px;\n  prop44: -1+-1 -(-1)+-1 -1+-(-1) -(-1)+-(-1);\n  prop45: round(1.5) * 2 round(1.5) * 2 round(1.5) * 2 round(1.5) * 2;\n  prop46: 2 * round(1.5) 2 * round(1.5) 2 * round(1.5) 2 * round(1.5);\n  prop47: (round(1.5) * 2) (round(1.5) * 2) (round(1.5) * 2) (round(1.5) * 2);\n  prop48: (2 * round(1.5)) (2 * round(1.5)) (2 * round(1.5)) (2 * round(1.5));\n  prop53: @width*2 @width * 2 @width* 2 @width * 2;\n  prop54: 2 * @width 2 * @width 2 * @width 2 * @width;\n  prop55: (@width*2) (@width * 2) (@width* 2) (@width * 2);\n  prop56: (2 * @width) (2 * @width) (2 * @width) (2 * @width);\n  prop57: round(1.5) + 2 round(1.5) + 2 round(1.5) + 2 round(1.5) + 2;\n  prop58: 2 + round(1.5) 2 + round(1.5) 2 + round(1.5) 2 + round(1.5);\n  prop59: (round(1.5) + 2) (round(1.5) + 2) (round(1.5) + 2) (round(1.5) + 2);\n  prop60: (2 + round(1.5)) (2 + round(1.5)) (2 + round(1.5)) (2 + round(1.5));\n  prop65: @width+2 @width + 2 @width+ 2 @width + 2;\n  prop66: 2 + @width 2 + @width 2 + @width 2 + @width;\n  prop67: (@width+2) (@width + 2) (@width+ 2) (@width + 2);\n  prop68: (2 + @width) (2 + @width) (2 + @width) (2 + @width);\n  prop69: "test"+1 "test" +1 "test"+ 1 "test" + 1;\n  prop70: 1+"test" 1 +"test" 1+ "test" 1 + "test";\n  prop71: "test"-1 "test" -1 "test"- 1 "test" - 1;\n  prop72: 1-"test" 1 -"test" 1- "test" 1 - "test";\n  prop73: calc(100% * 2px) calc(100% * 2px) calc(100% * 2px) calc(100% * 2px);\n  prop74: calc(100% / 2px) calc(100% / 2px) calc(100% / 2px) calc(100% / 2px);\n  prop75: calc(100%+2px) calc(100% +2px) calc(100%+ 2px) calc(100% + 2px);\n  prop76: calc(100%-2px) calc(100% -2px) calc(100%- 2px) calc(100% - 2px);\n  prop77: calc(-5px);\n  prop78: calc(+5px);\n  prop79: calc(-100px + 100px);\n  prop80: calc(+100px + 100px);\n  prop81: calc(100px - 100px);\n  prop82: calc(100px + 100px);\n}\n\n.bar {\n  prop1: attr(data-foo);\n  prop2: attr(data-foo);\n  prop3: attr(data-foo);\n  prop4: attr(data-foo);\n  prop5: attr(data-foo);\n  prop6: attr(data-foo);\n  prop7: attr(data-foo);\n  prop8: attr(data-foo);\n  prop9: "(" attr(title) ")";\n  prop10: "(" attr(title) ")";\n  prop11: "(" attr(title) ")";\n  prop12: "(" attr(title) ")";\n  prop13: "(" attr(title) ")";\n  prop14: "(" attr(title) ")";\n  prop15: "(" attr(title) ")";\n  prop16: attr(length em);\n  prop17: attr(length em);\n  prop18: attr(length em);\n  prop19: attr(length em);\n  prop20: attr(data-size em, 20);\n  prop21: attr(data-size em, 20);\n  prop22: attr(data-size em, 20);\n  prop23: attr(data-size em, 20);\n  prop24: attr(data-size em, 20);\n  prop25: attr(data-size em, 20);\n}\n\n.bar {\n  filter: progid:DXImageTransform.Microsoft.gradient(enabled=\'false\',startColorstr=\'#fff\',endColorstr=\'#000\');\n  filter: progid:DXImageTransform.Microsoft.Shadow(color=\'#042b47\', Direction=45, Strength=6) progid:DXImageTransform.Microsoft.Shadow(color=\'#042b47\', Direction=135, Strength=6);\n  -ms-filter: "progid:DXImageTransform.Microsoft.gradient(startColorstr=#fad59f, endColorstr=#fa9907)";\n}\n\n.unicode-ranges {\n  /* <unicode-range> values */\n  unicode-range: U+26; /* single codepoint */\n  unicode-range: U+0-7F;\n  unicode-range: U+0025-00FF; /* codepoint range */\n  unicode-range: U+4??; /* wildcard range */\n  unicode-range: U+0025-00FF, U+4??; /* multiple values */\n}\n\n// no space after unary minus when followed by opening parenthesis, #13998\n.unary_minus_single {\n  margin: -(@a);\n}\n\n.unary_minus_multi_1 {\n  margin: 0 -(@a);\n}\n\n.unary_minus_multi_2 {\n  margin: 0 -(@a + @b);\n}\n\n.binary_minus {\n  margin: 0 - (@a);\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="parens.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestPostcss_8_Improment:
    """Tests for postcss-8-improment formatting."""

    def test_0000_empty_props_less(self, prettier_binary):
        """Test: empty-props.less"""
        input_code = ':root {\n  --empty:;\n     --one-space: ;\n  --two-space:  ;\n--many-space:       ;\n}\n'
        expected = ':root {\n  --empty:;\n  --one-space: ;\n  --two-space:  ;\n  --many-space:       ;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="empty-props.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_test_less(self, prettier_binary):
        """Test: test.less"""
        input_code = '/*\nThis test is copied from `postcss@8` release note\n\nhttps://github.com/postcss/postcss/releases/tag/8.0.0\n*/\n\n:root {\n  --empty: ;\n  --JSON: [1, "2", {"three": {"a":1}}, [4]];\n  --javascript: function(rule) { console.log(rule) };\n}\n\n@supports (--element(".minwidth", { "minWidth": 300 })) {\n  [--self] {\n    background: greenyellow;\n  }\n}\n'
        expected = '/*\nThis test is copied from `postcss@8` release note\n\nhttps://github.com/postcss/postcss/releases/tag/8.0.0\n*/\n\n:root {\n  --empty: ;\n  --JSON: [1, "2", {"three": {"a":1}}, [4]];\n  --javascript: function(rule) { console.log(rule) };\n}\n\n@supports (--element(".minwidth", { "minWidth": 300 })) {\n  [--self] {\n    background: greenyellow;\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="test.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestVariables:
    """Tests for variables formatting."""

    def test_0000_variables_less(self, prettier_binary):
        """Test: variables.less"""
        input_code = '@fooBackground:rgba(255, 255, 255, 1);\n\n@{selector}{}\n'
        expected = '@fooBackground: rgba(255, 255, 255, 1);\n\n@{selector} {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="variables.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestYaml:
    """Tests for yaml formatting."""

    def test_0000_yaml_less(self, prettier_binary):
        """Test: yaml.less"""
        input_code = '---\ntitle: Title\ndescription: Description\n---\n\na {\n  color: red;\n}\n'
        expected = '---\ntitle: Title\ndescription: Description\n---\n\na {\n  color: red;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="less",
            print_width=80, stdin_file_path="yaml.less"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


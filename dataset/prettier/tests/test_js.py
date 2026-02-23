"""
Integration tests for Prettier js formatting.

Auto-generated from Prettier snapshot tests.
Total: 50 tests
"""

import subprocess
import pytest


class TestArrows:
    """Tests for arrows formatting."""

    def test_0000_arrow_function_expression_js(self, prettier_binary):
        """Test: arrow_function_expression.js"""
        input_code = '(a => {}).length\ntypeof (() => {});\nexport default (() => {})();\n(() => {})()``;\n(() => {})``;\nnew (() => {});\nif ((() => {}) ? 1 : 0) {}\nlet f = () => ({}())\nlet a = () => ({} instanceof a);\na = () => ({} && a);\na = () => ({}() && a);\na = () => ({} && a && b);\na = () => ({} + a);\na = () => ({}()() && a);\na = () => ({}.b && a);\na = () => ({}[b] && a);\na = () => ({}`` && a);\na = () => ({} = 0);\na = () => ({}, a);\na => a instanceof {};\na => ({}().b && 0)\na => ({}().c = 0)\nx => ({}()())\nx => ({}()``)\nx => ({}().b);\na = b => c;\nx => (y = z);\nx => (y += z);\nf(a => ({})) + 1;\n(a => ({})) || 0;\na = b => c;\na = b => {\n  return c\n};\n'
        expected = '(a => {}).length;\ntypeof (() => {});\nexport default (() => {})();\n(() => {})()``;\n(() => {})``;\nnew (() => {})();\nif ((() => {}) ? 1 : 0) {\n}\nlet f = () => ({})();\nlet a = () => ({}) instanceof a;\na = () => ({}) && a;\na = () => ({})() && a;\na = () => ({}) && a && b;\na = () => ({}) + a;\na = () => ({})()() && a;\na = () => ({}).b && a;\na = () => ({})[b] && a;\na = () => ({})`` && a;\na = () => ({} = 0);\na = () => ({}, a);\na => a instanceof {};\na => ({})().b && 0;\na => ({}().c = 0);\nx => ({})()();\nx => ({})()``;\nx => ({})().b;\na = b => c;\nx => (y = z);\nx => (y += z);\nf(a => ({})) + 1;\n(a => ({})) || 0;\na = b => c;\na = b => {\n  return c;\n};\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="arrow_function_expression.js", arrowParens="avoid"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_issue_1389_curry_js(self, prettier_binary):
        """Test: issue-1389-curry.js"""
        input_code = 'const foobar = (argumentOne, argumentTwo, argumentThree) =>\n  (...restOfTheArguments) => {\n    return "baz";\n  };\n\nconst foobaz = (argumentOne, argumentTwo, argumentThree) =>\n  (restOfTheArguments123, j) => {\n    return "baz";\n  };\n\n\nconst makeSomeFunction =\n  (services = {logger:null}) =>\n    (a, b, c) =>\n      services.logger(a,b,c)\n\nconst makeSomeFunction2 =\n  (services = {\n    logger: null\n  }) =>\n    (a, b, c) =>\n      services.logger(a, b, c)\n'
        expected = 'const foobar =\n  (argumentOne, argumentTwo, argumentThree) =>\n  (...restOfTheArguments) => {\n    return "baz";\n  };\n\nconst foobaz =\n  (argumentOne, argumentTwo, argumentThree) => (restOfTheArguments123, j) => {\n    return "baz";\n  };\n\nconst makeSomeFunction =\n  (services = { logger: null }) =>\n  (a, b, c) =>\n    services.logger(a, b, c);\n\nconst makeSomeFunction2 =\n  (\n    services = {\n      logger: null,\n    },\n  ) =>\n  (a, b, c) =>\n    services.logger(a, b, c);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="issue-1389-curry.js", arrowParens="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestAssignment:
    """Tests for assignment formatting."""

    def test_0000_issue_3819_js(self, prettier_binary):
        """Test: issue-3819.js"""
        input_code = "this.dummy.type1.dummyPropertyFunction\n      = this.dummy.type2.dummyPropertyFunction\n      = this.dummy.type3.dummyPropertyFunction\n      = this.dummy.type4.dummyPropertyFunction\n      = this.dummy.type5.dummyPropertyFunction\n      = this.dummy.type6.dummyPropertyFunction\n      = this.dummy.type7.dummyPropertyFunction\n      = this.dummy.type8.dummyPropertyFunction\n      = () => {\n        return 'dummy';\n      };\n"
        expected = 'this.dummy.type1.dummyPropertyFunction =\n  this.dummy.type2.dummyPropertyFunction =\n  this.dummy.type3.dummyPropertyFunction =\n  this.dummy.type4.dummyPropertyFunction =\n  this.dummy.type5.dummyPropertyFunction =\n  this.dummy.type6.dummyPropertyFunction =\n  this.dummy.type7.dummyPropertyFunction =\n  this.dummy.type8.dummyPropertyFunction =\n    () => {\n      return "dummy";\n    };\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="issue-3819.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestAsync:
    """Tests for async formatting."""

    def test_0000_async_shorthand_method_js(self, prettier_binary):
        """Test: async-shorthand-method.js"""
        input_code = '({\n  async get() {},\n  async set() {}\n});\n'
        expected = '({\n  async get() {},\n  async set() {},\n});\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="async-shorthand-method.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestBabel_Plugins:
    """Tests for babel-plugins formatting."""

    def test_0000_flow_js(self, prettier_binary):
        """Test: flow.js"""
        input_code = '// https://babeljs.io/docs/babel-preset-flow\n\nfunction foo(one: any, two: number, three?): string {}\n'
        expected = '// https://babeljs.io/docs/babel-preset-flow\n\nfunction foo(one: any, two: number, three?): string {}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel-ts",
            print_width=80, stdin_file_path="flow.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_regexp_modifiers_js(self, prettier_binary):
        """Test: regexp-modifiers.js"""
        input_code = 'const re = /^(?i:[a-z])[a-z]$/;\n'
        expected = 'const re = /^(?i:[a-z])[a-z]$/;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="regexp-modifiers.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestBig_Int:
    """Tests for big-int formatting."""

    def test_0000_literal_js(self, prettier_binary):
        """Test: literal.js"""
        input_code = '100n\n9223372036854775807n\n0o16432n\n0O16432n\n0xFFF123n\n0XFFF123n\n0b101011101n\n0B101011101n\n200_000n\n0x0000_000An\n0b0111_1111n\n'
        expected = '100n;\n9223372036854775807n;\n0o16432n;\n0o16432n;\n0xfff123n;\n0xfff123n;\n0b101011101n;\n0b101011101n;\n200_000n;\n0x0000_000an;\n0b0111_1111n;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="literal.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestBinary_Expressions:
    """Tests for binary-expressions formatting."""

    def test_0000_equality_js(self, prettier_binary):
        """Test: equality.js"""
        input_code = 'x == y == z;\nx != y == z;\nx == y != z;\nx != y != z;\n\nx === y === z;\nx !== y === z;\nx === y !== z;\nx !== y !== z;\n'
        expected = '(x == y) == z;\n(x != y) == z;\n(x == y) != z;\n(x != y) != z;\n\n(x === y) === z;\n(x !== y) === z;\n(x === y) !== z;\n(x !== y) !== z;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="equality.js", experimentalOperatorPosition="start"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_unary_js(self, prettier_binary):
        """Test: unary.js"""
        input_code = 'const anyTestFailures = !(\n  aggregatedResults.numFailedTests === 0 &&\n  aggregatedResults.numRuntimeErrorTestSuites === 0\n);\n'
        expected = 'const anyTestFailures = !(\n  aggregatedResults.numFailedTests === 0 &&\n  aggregatedResults.numRuntimeErrorTestSuites === 0\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="unary.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestBreak_Calls:
    """Tests for break-calls formatting."""

    def test_0000_reduce_js(self, prettier_binary):
        """Test: reduce.js"""
        input_code = 'const [ first1 ] = array.reduce(\n  () => [accumulator, element, accumulator, element],\n  [fullName]\n);\n\nconst [ first2 ] = array.reduce(\n  (accumulator, element, ) => [accumulator, element],\n  [fullName]\n);\n'
        expected = 'const [first1] = array.reduce(\n  () => [accumulator, element, accumulator, element],\n  [fullName],\n);\n\nconst [first2] = array.reduce(\n  (accumulator, element) => [accumulator, element],\n  [fullName],\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="reduce.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestClasses:
    """Tests for classes formatting."""

    def test_0000_ternary_js(self, prettier_binary):
        """Test: ternary.js"""
        input_code = 'if (1) (class {}) ? 1 : 2;\n'
        expected = 'if (1) (class {}) ? 1 : 2;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="ternary.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestClasses_Private_Fields:
    """Tests for classes-private-fields formatting."""

    def test_0000_private_fields_js(self, prettier_binary):
        """Test: private_fields.js"""
        input_code = 'class A { #x; #y; }\nclass B { #x = 0; #y = 1; }\n\nclass C {\n  static #x;\n  static #y = 1;\n}\n\nclass D {\n  #x\n  #y\n}\n\nclass Point {\n  #x = 1;\n  #y = 2;\n\n  constructor(x = 0, y = 0) {\n    this.#x = +x;\n    this.#y = +y;\n  }\n\n  get x() { return this.#x }\n  set x(value) { this.#x = +value }\n\n  get y() { return this.#y }\n  set y(value) { this.#y = +value }\n\n  equals(p) { return this.#x === p.#x && this.#y === p.#y }\n\n  toString() { return `Point<${ this.#x },${ this.#y }>` }\n}\n\nclass E {\n  async #a() {}\n  #b() {}\n  get #c() {}\n  set #c(bar) {}\n  *#d() {}\n  async *#e() {}\n  get #f() {}\n  set #f(taz) {}\n}\n\nclass F {\n  #func(id, { blog: { title } }) {\n    return id + title;\n  }\n}\n'
        expected = 'class A {\n  #x\n  #y\n}\nclass B {\n  #x = 0\n  #y = 1\n}\n\nclass C {\n  static #x\n  static #y = 1\n}\n\nclass D {\n  #x\n  #y\n}\n\nclass Point {\n  #x = 1\n  #y = 2\n\n  constructor(x = 0, y = 0) {\n    this.#x = +x\n    this.#y = +y\n  }\n\n  get x() {\n    return this.#x\n  }\n  set x(value) {\n    this.#x = +value\n  }\n\n  get y() {\n    return this.#y\n  }\n  set y(value) {\n    this.#y = +value\n  }\n\n  equals(p) {\n    return this.#x === p.#x && this.#y === p.#y\n  }\n\n  toString() {\n    return `Point<${this.#x},${this.#y}>`\n  }\n}\n\nclass E {\n  async #a() {}\n  #b() {}\n  get #c() {}\n  set #c(bar) {}\n  *#d() {}\n  async *#e() {}\n  get #f() {}\n  set #f(taz) {}\n}\n\nclass F {\n  #func(id, { blog: { title } }) {\n    return id + title\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="private_fields.js", semi=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestClasses_Keyword_Property:
    """Tests for classes_keyword-property formatting."""

    def test_0000_static_js(self, prettier_binary):
        """Test: static.js"""
        input_code = 'class A {\n  static;\n  foo() {};\n}\n\nclass B {\n  static = 1;\n  foo() {};\n}\n'
        expected = 'class A {\n  static;\n  foo() {}\n}\n\nclass B {\n  static = 1\n  foo() {}\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="static.js", semi=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestComments:
    """Tests for comments formatting."""

    def test_0000_test_15661_js(self, prettier_binary):
        """Test: 15661.js"""
        input_code = '!(\n    x || // foo\n    y || // bar\n    z /*\n    * comment\n    */\n)\n\n!(\n    cond1 || // foo\n    cond2 || // bar\n    cond3 // baz\n);\n\n!(\n    a && // alpha\n    b || // bravo\n    c // charlie\n);\n\n!(\n    x || // foo\n    (y && z) // bar\n);\n\n!(\n    a || // first condition\n    (b || c) // second condition\n    || d // third condition\n);\n\nvoid(\n    p && // first\n    q || // second\n    r && // third\n    s // fourth\n);\n\nvoid(\n    cond1 || // foo\n    cond2 && // bar\n    cond3 || // baz\n    cond4 // qux\n);\n\n!(\n    (cond1 && cond2) || // multi-cond1\n    (cond3 || cond4) // multi-cond2\n);\n\n!(\n    (cond1 || cond2) && // complex-cond1\n    (cond3 || cond4) || // complex-cond2\n    cond5 // complex-cond3\n);\n\nvoid(\n    (condA || condB) && // test A\n    (condC || condD) || // test B\n    condE // test C\n);\n\nvoid(\n    (x || y) && ( // nested\n    z || w) // comment for w\n);\n\n!(\n    a && ( // begin nested\n    b || c) // end nested\n);\n'
        expected = '!(\n  (\n    x || // foo\n    y || // bar\n    z\n  ) /*\n   * comment\n   */\n)\n\n!(\n  cond1 || // foo\n  cond2 || // bar\n  cond3 // baz\n)\n\n!(\n  (a && // alpha\n    b) || // bravo\n  c // charlie\n)\n\n!(\n  x || // foo\n  (y && z) // bar\n)\n\n!(\n  a || // first condition\n  b ||\n  c || // second condition\n  d // third condition\n)\n\nvoid (\n  (\n    (p && // first\n      q) || // second\n    (r && // third\n      s)\n  ) // fourth\n)\n\nvoid (\n  cond1 || // foo\n  (cond2 && // bar\n    cond3) || // baz\n  cond4 // qux\n)\n\n!(\n  (cond1 && cond2) || // multi-cond1\n  cond3 ||\n  cond4 // multi-cond2\n)\n\n!(\n  ((cond1 || cond2) && // complex-cond1\n    (cond3 || cond4)) || // complex-cond2\n  cond5 // complex-cond3\n)\n\nvoid (\n  ((condA || condB) && // test A\n    (condC || condD)) || // test B\n  condE // test C\n)\n\nvoid (\n  (x || y) && // nested\n  (z || w) // comment for w\n)\n\n!(\n  a && // begin nested\n  (b || c) // end nested\n)\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="15661.js", semi=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_call_comment_js(self, prettier_binary):
        """Test: call_comment.js"""
        input_code = 'render( // Warm any cache\n  <ChildUpdates renderAnchor={true} anchorClassOn={true} />,\n  container\n);\n\nReact.render( // Warm any cache\n  <ChildUpdates renderAnchor={true} anchorClassOn={true} />,\n  container\n);\n\nrender?.( // Warm any cache\n  <ChildUpdates renderAnchor={true} anchorClassOn={true} />,\n  container\n);\n'
        expected = 'render(\n  // Warm any cache\n  <ChildUpdates renderAnchor={true} anchorClassOn={true} />,\n  container,\n);\n\nReact.render(\n  // Warm any cache\n  <ChildUpdates renderAnchor={true} anchorClassOn={true} />,\n  container,\n);\n\nrender?.(\n  // Warm any cache\n  <ChildUpdates renderAnchor={true} anchorClassOn={true} />,\n  container,\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="call_comment.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_issue_3532_js(self, prettier_binary):
        """Test: issue-3532.js"""
        input_code = "import React from 'react';\n\n/*\nimport styled from 'react-emotion';\n\nconst AspectRatioBox = styled.div`\n  &::before {\n    content: '';\n    width: 1px;\n    margin-left: -1px;\n    float: left;\n    height: 0;\n    padding-top: ${props => 100 / props.aspectRatio}%;\n  }\n\n  &::after {\n    /* To clear float *//*\n    content: '';\n    display: table;\n    clear: both;\n  }\n`;\n*/\n\nconst AspectRatioBox = ({\n  aspectRatio,\n  children,\n  ...props\n}) => (\n  <div\n    className={`height: 0;\n  overflow: hidden;\n  padding-top: ${props => 100 / props.aspectRatio}%;\n  background: white;\n  position: relative;`}\n  >\n    <div>{children}</div>\n  </div>\n);\n\nexport default AspectRatioBox;\n"
        expected = 'import React from "react"\n\n/*\nimport styled from \'react-emotion\';\n\nconst AspectRatioBox = styled.div`\n  &::before {\n    content: \'\';\n    width: 1px;\n    margin-left: -1px;\n    float: left;\n    height: 0;\n    padding-top: ${props => 100 / props.aspectRatio}%;\n  }\n\n  &::after {\n    /* To clear float */ /*\n    content: \'\';\n    display: table;\n    clear: both;\n  }\n`;\n*/\n\nconst AspectRatioBox = ({ aspectRatio, children, ...props }) => (\n  <div\n    className={`height: 0;\n  overflow: hidden;\n  padding-top: ${(props) => 100 / props.aspectRatio}%;\n  background: white;\n  position: relative;`}\n  >\n    <div>{children}</div>\n  </div>\n)\n\nexport default AspectRatioBox\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="issue-3532.js", semi=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_return_statement_js(self, prettier_binary):
        """Test: return-statement.js"""
        input_code = "function jsx() {\n  return (\n    // Comment\n    <div />\n  );\n}\n\nfunction unary() {\n  return (\n    // Comment\n    !!x\n  );\n}\n\nfunction numericLiteralNoParen() {\n  return 1337; // Comment\n}\n\nfunction logical() {\n  return (\n    // Reason for 42\n    42\n  ) && 84\n}\n\nfunction binary() {\n  return (\n    // Reason for 42\n    42\n  ) * 84\n}\n\nfunction binaryInBinaryLeft() {\n  return (\n    // Reason for 42\n    42\n  ) * 84 + 2\n}\n\nfunction binaryInBinaryRight() {\n  return (\n    // Reason for 42\n    42\n  ) + 84 * 2\n}\n\nfunction conditional() {\n  return (\n    // Reason for 42\n    42\n  ) ? 1 : 2\n}\n\nfunction binaryInConditional() {\n  return (\n    // Reason for 42\n    42\n  ) * 3 ? 1 : 2\n}\n\nfunction call() {\n  return (\n    // Reason for a\n    a\n  )()\n}\n\nfunction memberInside() {\n  return (\n    // Reason for a.b\n    a.b\n  ).c\n}\n\nfunction memberOutside() {\n  return (\n    // Reason for a\n    a\n  ).b.c\n}\n\nfunction memberInAndOutWithCalls() {\n  return (\n    // Reason for a\n    aFunction.b()\n  ).c.d()\n}\n\nfunction excessiveEverything() {\n  return (\n    // Reason for stuff\n    a.b() * 3 + 4 ? (a`hi`, 1) ? 1 : 1 : 1\n  )\n}\n\n// See https://github.com/prettier/prettier/issues/2392\n// function sequenceExpression() {\n//   return (\n//     // Reason for a\n//     a\n//   ), b\n// }\n\nfunction sequenceExpressionInside() {\n  return ( // Reason for a\n    a, b\n  );\n}\n\nfunction taggedTemplate() {\n  return (\n    // Reason for a\n    a\n  )`b`\n}\n\nfunction inlineComment() {\n  return (\n    /* hi */ 42\n  ) || 42\n}\n\nfunction multilineBlockSameLine() {\n  return (\n    /**\n    * @type {string}\n    */ 'result'\n  )\n}\n\nfunction multilineBlockNextLine() {\n  return (\n    /**\n    * @type {string}\n    */ \n    'result'\n  )\n}\n\nfunction multilineBlockSameLineJsx() {\n  return (\n    /**\n    * JSX Same line\n    */ <div></div>\n  )\n}\n\nfunction multilineBlockNextLineJsx() {\n  return (\n    /**\n    * JSX Next line\n    */\n    <div></div>\n  )\n}\n\nfunction singleLineBlockSameLine() {\n  return (\n    /** Result -> */ 'result'\n  )\n}\n\nfunction singleLineBlockNextLine() {\n  return (\n    /** Result below */ \n    'result'\n  )\n}\n"
        expected = 'function jsx() {\n  return (\n    // Comment\n    <div />\n  );\n}\n\nfunction unary() {\n  return (\n    // Comment\n    !!x\n  );\n}\n\nfunction numericLiteralNoParen() {\n  return 1337; // Comment\n}\n\nfunction logical() {\n  return (\n    // Reason for 42\n    42 && 84\n  );\n}\n\nfunction binary() {\n  return (\n    // Reason for 42\n    42 * 84\n  );\n}\n\nfunction binaryInBinaryLeft() {\n  return (\n    // Reason for 42\n    42 *\n      84 +\n    2\n  );\n}\n\nfunction binaryInBinaryRight() {\n  return (\n    // Reason for 42\n    42 +\n    84 * 2\n  );\n}\n\nfunction conditional() {\n  return (\n    // Reason for 42\n    42\n      ? 1\n      : 2\n  );\n}\n\nfunction binaryInConditional() {\n  return (\n    // Reason for 42\n    42 * 3\n      ? 1\n      : 2\n  );\n}\n\nfunction call() {\n  return (\n    // Reason for a\n    a()\n  );\n}\n\nfunction memberInside() {\n  return (\n    // Reason for a.b\n    a.b.c\n  );\n}\n\nfunction memberOutside() {\n  return (\n    // Reason for a\n    a.b.c\n  );\n}\n\nfunction memberInAndOutWithCalls() {\n  return (\n    aFunction\n      .b// Reason for a\n      ()\n      .c.d()\n  );\n}\n\nfunction excessiveEverything() {\n  return (\n    // Reason for stuff\n    a.b() * 3 + 4 ? ((a`hi`, 1) ? 1 : 1) : 1\n  );\n}\n\n// See https://github.com/prettier/prettier/issues/2392\n// function sequenceExpression() {\n//   return (\n//     // Reason for a\n//     a\n//   ), b\n// }\n\nfunction sequenceExpressionInside() {\n  return (\n    // Reason for a\n    (a, b)\n  );\n}\n\nfunction taggedTemplate() {\n  return (\n    // Reason for a\n    a`b`\n  );\n}\n\nfunction inlineComment() {\n  return /* hi */ 42 || 42;\n}\n\nfunction multilineBlockSameLine() {\n  return (\n    /**\n     * @type {string}\n     */ "result"\n  );\n}\n\nfunction multilineBlockNextLine() {\n  return (\n    /**\n     * @type {string}\n     */\n    "result"\n  );\n}\n\nfunction multilineBlockSameLineJsx() {\n  return (\n    /**\n     * JSX Same line\n     */ <div></div>\n  );\n}\n\nfunction multilineBlockNextLineJsx() {\n  return (\n    /**\n     * JSX Next line\n     */\n    <div></div>\n  );\n}\n\nfunction singleLineBlockSameLine() {\n  return /** Result -> */ "result";\n}\n\nfunction singleLineBlockNextLine() {\n  return (\n    /** Result below */\n    "result"\n  );\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="return-statement.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestCursor:
    """Tests for cursor formatting."""

    def test_0000_cursor_13_js(self, prettier_binary):
        """Test: cursor-13.js"""
        input_code = "      import lib from './lib.js';\n  \n        function myFunction() { return 'foo'; }\n"
        expected = 'import lib from "./lib.js";\n\nfunction myFunction() {\n  return "foo";\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="cursor-13.js", cursorOffset=84
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestDecorators_Class_Expression:
    """Tests for decorators_class-expression formatting."""

    def test_0000_member_expression_js(self, prettier_binary):
        """Test: member-expression.js"""
        input_code = '(@deco class Foo {}).name;\n(@deco class {}).name;\n'
        expected = '(\n  @deco\n  class Foo {}\n).name;\n(\n  @deco\n  class {}\n).name;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="member-expression.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestDirectives_Comments:
    """Tests for directives_comments formatting."""

    def test_0000_snippet_0(self, prettier_binary):
        """Test: snippet: #0"""
        input_code = "/* comment */ 'use strict';"
        expected = '/* comment */ "use strict"\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="snippet: #0", semi=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_snippet_12(self, prettier_binary):
        """Test: snippet: #12"""
        input_code = "'use strict';\n// comment\n(function () {})();"
        expected = '"use strict";\n// comment\n(function () {})();\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="snippet: #12"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestDiscard_Binding:
    """Tests for discard-binding formatting."""

    def test_0000_using_js(self, prettier_binary):
        """Test: using.js"""
        input_code = '{\n  using void = f();\n}\nasync (void) => {\n  await using void = f();\n}\n'
        expected = '{\n  using void = f();\n}\nasync (void) => {\n  await using void = f();\n};\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="using.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestEmpty:
    """Tests for empty formatting."""

    def test_0000_snippet_7(self, prettier_binary):
        """Test: snippet: #7"""
        input_code = '// comment'
        expected = '// comment\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="snippet: #7"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestEol:
    """Tests for eol formatting."""

    def test_0000_cursor_and_range_js(self, prettier_binary):
        """Test: cursor-and-range.js"""
        input_code = '\n\nclass    a {\n  b(   ) {}\n}\n\nlet    x'
        expected = '\n\nclass a {\n  b() {}\n}\n\nlet    x'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="cursor-and-range.js", cursorOffset=21, endOfLine="cr", rangeEnd=26, rangeStart=10
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestExplicit_Resource_Management:
    """Tests for explicit-resource-management formatting."""

    def test_0000_valid_module_block_top_level_using_binding_js(self, prettier_binary):
        """Test: valid-module-block-top-level-using-binding.js"""
        input_code = 'module {\n  using foo = bar();\n}\n'
        expected = 'module {\n  using foo = bar();\n};\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="valid-module-block-top-level-using-binding.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestExpression_Statement:
    """Tests for expression_statement formatting."""

    def test_0000_use_strict_js(self, prettier_binary):
        """Test: use_strict.js"""
        input_code = '// Parentheses around expression statement should be preserved in this case.\n("use strict");\n'
        expected = '// Parentheses around expression statement should be preserved in this case.\n("use strict");\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="use_strict.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestFor:
    """Tests for for formatting."""

    def test_0000_continue_and_break_comment_2_js(self, prettier_binary):
        """Test: continue-and-break-comment-2.js"""
        input_code = 'for(;;) {\n    continue\n    // comment\n    ;\n}\n\nfor (;;) {\n    break\n    // comment\n    ;\n}\n\nfor (const f of []) {\n    continue\n    // comment\n    ;\n}\n\nfor (const f of []) {\n    break\n    // comment\n    ;\n}\n\nfor (const f in {}) {\n    continue\n    // comment\n    ;\n}\n\nfor (const f in {}) {\n    break\n    // comment\n    ;\n}\n\nwhile(true) {\n    continue\n    // comment\n    ;\n}\n\nwhile (true) {\n    break\n    // comment\n    ;\n}\n\ndo {\n    continue\n    // comment\n    ;\n} while(true);\n\n\ndo {\n    break\n    // comment\n    ;\n} while(true);\n\nlabel1: for (;;) {\n    continue label1\n    // comment\n    ;\n}\n\nlabel2: {\n    break label2\n    // comment\n    ;\n};\n\nfor(;;) {\n    continue\n    /* comment */\n    ;\n}\n\nfor (;;) {\n    break\n    /* comment */\n    ;\n}\n\nfor (const f of []) {\n    continue\n    /* comment */\n    ;\n}\n\nfor (const f of []) {\n    break\n    /* comment */\n    ;\n}\n\nfor (const f in {}) {\n    continue\n    /* comment */\n    ;\n}\n\nfor (const f in {}) {\n    break\n    /* comment */\n    ;\n}\n\nwhile(true) {\n    continue\n    /* comment */\n    ;\n}\n\nwhile (true) {\n    break\n    /* comment */\n    ;\n}\n\ndo {\n    continue\n    /* comment */\n    ;\n} while(true);\n\n\ndo {\n    break\n    /* comment */\n    ;\n} while(true);\n\nlabel1: for (;;) {\n    continue label1\n    /* comment */\n    ;\n}\n\nlabel2: {\n    break label2\n    /* comment */\n    ;\n};\n'
        expected = 'for (;;) {\n  continue;\n  // comment\n}\n\nfor (;;) {\n  break;\n  // comment\n}\n\nfor (const f of []) {\n  continue;\n  // comment\n}\n\nfor (const f of []) {\n  break;\n  // comment\n}\n\nfor (const f in {}) {\n  continue;\n  // comment\n}\n\nfor (const f in {}) {\n  break;\n  // comment\n}\n\nwhile (true) {\n  continue;\n  // comment\n}\n\nwhile (true) {\n  break;\n  // comment\n}\n\ndo {\n  continue;\n  // comment\n} while (true);\n\ndo {\n  break;\n  // comment\n} while (true);\n\nlabel1: for (;;) {\n  continue label1;\n  // comment\n}\n\nlabel2: {\n  break label2;\n  // comment\n}\n\nfor (;;) {\n  continue;\n  /* comment */\n}\n\nfor (;;) {\n  break;\n  /* comment */\n}\n\nfor (const f of []) {\n  continue;\n  /* comment */\n}\n\nfor (const f of []) {\n  break;\n  /* comment */\n}\n\nfor (const f in {}) {\n  continue;\n  /* comment */\n}\n\nfor (const f in {}) {\n  break;\n  /* comment */\n}\n\nwhile (true) {\n  continue;\n  /* comment */\n}\n\nwhile (true) {\n  break;\n  /* comment */\n}\n\ndo {\n  continue;\n  /* comment */\n} while (true);\n\ndo {\n  break;\n  /* comment */\n} while (true);\n\nlabel1: for (;;) {\n  continue label1;\n  /* comment */\n}\n\nlabel2: {\n  break label2;\n  /* comment */\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="continue-and-break-comment-2.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestFunctional_Composition:
    """Tests for functional-composition formatting."""

    def test_0000_redux_connect_js(self, prettier_binary):
        """Test: redux_connect.js"""
        input_code = 'const ArtistInput = connect(mapStateToProps, mapDispatchToProps, mergeProps)(Component);\n'
        expected = 'const ArtistInput = connect(\n  mapStateToProps,\n  mapDispatchToProps,\n  mergeProps,\n)(Component);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="redux_connect.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestImport:
    """Tests for import formatting."""

    def test_0000_brackets_js(self, prettier_binary):
        """Test: brackets.js"""
        input_code = "import {\n  runTaskForChanged,\n  description,\n  someOtherLabel,\n  thatMakes,\n  itGo,\n  multiLine,\n  andMore,\n  soWeCanGetItTo80Columns\n} from '.';\nimport {fitsIn, oneLine} from '.';\n"
        expected = 'import {\n  runTaskForChanged,\n  description,\n  someOtherLabel,\n  thatMakes,\n  itGo,\n  multiLine,\n  andMore,\n  soWeCanGetItTo80Columns,\n} from ".";\nimport {fitsIn, oneLine} from ".";\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="brackets.js", bracketSpacing=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestImport_Assertions_Bracket_Spacing:
    """Tests for import-assertions_bracket-spacing formatting."""

    def test_0000_dynamic_import_js(self, prettier_binary):
        """Test: dynamic-import.js"""
        input_code = 'import("./foo.json", { assert: { type: "json" } });\n'
        expected = 'import("./foo.json", {assert: {type: "json"}});\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="dynamic-import.js", bracketSpacing=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestImport_Attributes:
    """Tests for import-attributes formatting."""

    def test_0000_long_sources_js(self, prettier_binary):
        """Test: long-sources.js"""
        input_code = 'import a11 from "./aaaaaaaaaa.json" with {\ntype: "json" };\nimport a12 from "./aaaaaaaaaaaaaaaaaaaa.json" with { type: "json" };\nimport a13 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with { type: "json" };\nimport a14 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with { type: "json" };\nimport a15 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with { type: "json" };\nimport a16 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with { type: "json" };\nimport a17 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with {\ntype: "json" };\nimport a18\nfrom "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with { type: "json" };\n\nimport a21 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with{\n// comment\ntype: "json"\n};\nimport a22 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with{\ntype:\n// comment\n"json"\n};\nimport a23 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with{\ntype:"json" // comment\n};\n\n\nimport a31 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with{\n/* comment */\ntype: "json"\n};\nimport a32 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with{\ntype:\n/* comment */\n"json"\n};\nimport a33 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with{\ntype:"json" /* comment */\n};\n\nimport("./aaaaaaaaaa.json", {with: { type: "json" }})\nimport("./aaaaaaaaaaaaaaaaaaaa.json", {with: { type: "json" }})\nimport("./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json", {with: { type: "json" }})\nimport("./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json", {with: { type: "json" }})\nimport("./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json", {with: { type: "json" }})\nimport("./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json", {with: { type: "json" }})\nimport("./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json", {with: { type: "json" }})\nimport("./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json", {with: { type: "json" }})\n'
        expected = 'import a11 from "./aaaaaaaaaa.json" with { type: "json" };\nimport a12 from "./aaaaaaaaaaaaaaaaaaaa.json" with { type: "json" };\nimport a13 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with { type: "json" };\nimport a14 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with { type: "json" };\nimport a15 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with { type: "json" };\nimport a16 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with { type: "json" };\nimport a17 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with { type: "json" };\nimport a18 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with { type: "json" };\n\nimport a21 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with {\n  // comment\n  type: "json",\n};\nimport a22 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with {\n  type:\n    // comment\n    "json",\n};\nimport a23 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with {\n  type: "json", // comment\n};\n\nimport a31 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with {\n  /* comment */\n  type: "json",\n};\nimport a32 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with {\n  type:\n    /* comment */\n    "json",\n};\nimport a33 from "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json" with {\n  type: "json" /* comment */,\n};\n\nimport("./aaaaaaaaaa.json", { with: { type: "json" } });\nimport("./aaaaaaaaaaaaaaaaaaaa.json", { with: { type: "json" } });\nimport("./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json", { with: { type: "json" } });\nimport("./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json", {\n  with: { type: "json" },\n});\nimport("./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json", {\n  with: { type: "json" },\n});\nimport("./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json", {\n  with: { type: "json" },\n});\nimport(\n  "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json",\n  { with: { type: "json" } }\n);\nimport(\n  "./aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.json",\n  { with: { type: "json" } }\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="long-sources.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestLast_Argument_Expansion:
    """Tests for last-argument-expansion formatting."""

    def test_0000_issue_7518_js(self, prettier_binary):
        """Test: issue-7518.js"""
        input_code = 'const Broken = React.forwardRef(({\n\tchildren,\n\t// 1\n\t// 2\n\ttitle,\n\thidden,\n\t// 3\n}, ref) => (\n\t<div ref={ref}>\n\t\t{children}\n\t</div>\n))\n'
        expected = 'const Broken = React.forwardRef(\n  (\n    {\n      children,\n      // 1\n      // 2\n      title,\n      hidden,\n      // 3\n    },\n    ref,\n  ) => <div ref={ref}>{children}</div>,\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="issue-7518.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestMethod_Chain:
    """Tests for method-chain formatting."""

    def test_0000_array_and_object_js(self, prettier_binary):
        """Test: array-and-object.js"""
        input_code = 'foo.a().b().c([n, o])\n\nfoo.a().b().c({n, o})\n'
        expected = 'foo.a().b().c([n, o]);\n\nfoo.a().b().c({ n, o });\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="array-and-object.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_pr_7889_js(self, prettier_binary):
        """Test: pr-7889.js"""
        input_code = 'const Profile = view.with({ name: (state) => state.name }).as((props) => (\n  <div>\n    <h1>Hello, {props.name}</h1>\n  </div>\n))\n\nconst Profile2 = view.with({ name }).as((props) => (\n  <div>\n    <h1>Hello, {props.name}</h1>\n  </div>\n))\n'
        expected = 'const Profile = view.with({ name: (state) => state.name }).as((props) => (\n  <div>\n    <h1>Hello, {props.name}</h1>\n  </div>\n));\n\nconst Profile2 = view.with({ name }).as((props) => (\n  <div>\n    <h1>Hello, {props.name}</h1>\n  </div>\n));\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="pr-7889.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestMultiparser_Css:
    """Tests for multiparser-css formatting."""

    def test_0000_issue_6259_js(self, prettier_binary):
        """Test: issue-6259.js"""
        input_code = 'export const Group = styled.div`\n  margin: 0;\n\n  .input {\n    margin: 0;\n  }\n\n  ${StyledInput}:not(:first-child) {\n    margin: 0;\n  }\n\n  & > :not(.${inputWrap}):not(${Button}) {\n    display: flex;\n  }\n`\n'
        expected = 'export const Group = styled.div`\n  margin: 0;\n\n  .input {\n    margin: 0;\n  }\n\n  ${StyledInput}:not(:first-child) {\n    margin: 0;\n  }\n\n  & > :not(.${inputWrap}):not(${Button}) {\n    display: flex;\n  }\n`;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="issue-6259.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestMultiparser_Markdown:
    """Tests for multiparser-markdown formatting."""

    def test_0000_test_0_indent_js(self, prettier_binary):
        """Test: 0-indent.js"""
        input_code = "md`\nThis line shouldn't be indented at all in the resulting output.\n`\n\nif (true) {\n  md`\ntext1\n- 123\n  - 456\n\ntext2\n- 123\n  - 456\n\ntext3\n- 123\n  - 456\n`;\n}\n"
        expected = "md`\nThis line shouldn't be indented at all in the resulting output.\n`;\n\nif (true) {\n  md`\ntext1\n\n- 123\n  - 456\n\ntext2\n\n- 123\n  - 456\n\ntext3\n\n- 123\n  - 456\n  `;\n}\n"

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="0-indent.js", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestNo_Semi:
    """Tests for no-semi formatting."""

    def test_0000_no_semi_js(self, prettier_binary):
        """Test: no-semi.js"""
        input_code = "\n// with preexisting semi\n\nx; [1, 2, 3].forEach(fn)\nx; [a, b, ...c] = [1, 2]\nx; /r/i.test('r')\nx; +1\nx; - 1\nx; ('h' + 'i').repeat(10)\nx; (1, 2)\nx; (() => {})()\nx; ({ a: 1 }).entries()\nx; ({ a: 1 }).entries()\nx; <Hello />\nx; `string`\nx; (x, y) => x\n\n// doesn't have to be preceded by a semicolon\n\nclass X {} [1, 2, 3].forEach(fn)\n\n\n// don't semicolon if it doesn't start statement\n\nif (true) (() => {})()\n\n\n// check indentation\n\nif (true) {\n  x; (() => {})()\n}\n\n// check statement clauses\n\ndo break; while (false)\nif (true) do break; while (false)\n\nif (true) 1; else 2\nfor (;;) ;\nfor (x of y) ;\n\ndebugger\n\n// check that it doesn't break non-ASI\n\n1\n- 1\n\n1\n+ 1\n\n1\n/ 1\n\narr\n[0]\n\nfn\n(x)\n\n!1\n\n1\n< 1\n\ntag\n`string`\n\nx; x => x\n\nx; (a || b).c++\n\nx; ++(a || b).c\n\nwhile (false)\n  (function(){}())\n\naReallyLongLine012345678901234567890123456789012345678901234567890123456789 *\n  (b + c)\n"
        expected = '// with preexisting semi\n\nx\n;[1, 2, 3].forEach(fn)\nx\n;[a, b, ...c] = [1, 2]\nx\n;/r/i.test("r")\nx\n;+1\nx\n;-1\nx\n;("h" + "i").repeat(10)\nx\n;(1, 2)\nx\n;(() => {})()\nx\n;({ a: 1 }).entries()\nx\n;({ a: 1 }).entries()\nx\n;<Hello />\nx\n;`string`\nx\n;(x, y) => x\n\n// doesn\'t have to be preceded by a semicolon\n\nclass X {}\n;[1, 2, 3].forEach(fn)\n\n// don\'t semicolon if it doesn\'t start statement\n\nif (true) (() => {})()\n\n// check indentation\n\nif (true) {\n  x\n  ;(() => {})()\n}\n\n// check statement clauses\n\ndo break\nwhile (false)\nif (true)\n  do break\n  while (false)\n\nif (true) 1\nelse 2\nfor (;;);\nfor (x of y);\n\ndebugger\n\n// check that it doesn\'t break non-ASI\n\n1 - 1\n\n1 + 1\n\n1 / 1\n\narr[0]\n\nfn(x)\n\n!1\n\n1 < 1\n\ntag`string`\n\nx\n;(x) => x\n\nx\n;(a || b).c++\n\nx\n++(a || b).c\n\nwhile (false) (function () {})()\n\naReallyLongLine012345678901234567890123456789012345678901234567890123456789 *\n  (b + c)\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="no-semi.js", semi=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestQuotes:
    """Tests for quotes formatting."""

    def test_0000_objects_js(self, prettier_binary):
        """Test: objects.js"""
        input_code = 'const obj = {\n \'a\': true,\n b: true,\n "𐊧": true,\n}\n'
        expected = "const obj = {\n  a: true,\n  b: true,\n  '𐊧': true,\n};\n"

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="objects.js", singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestRange:
    """Tests for range formatting."""

    def test_0000_ignore_indentation_js(self, prettier_binary):
        """Test: ignore-indentation.js"""
        input_code = 'function ugly ( {a=1,     b     =   2     }      ) {\n  function ugly ( {a=1,     b     =   2     }      ) {\n    function ugly ( {a=1,     b     =   2     }      ) {\n  \t  \t     `multiline template string\n              with too much indentation`\n    }\n  }\n}\n'
        expected = 'function ugly ( {a=1,     b     =   2     }      ) {\n  function ugly ( {a=1,     b     =   2     }      ) {\n    function ugly ( {a=1,     b     =   2     }      ) {\n  \t  \t     `multiline template string\n              with too much indentation`;\n    }\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="ignore-indentation.js", rangeEnd=225, rangeStart=222
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_start_equals_end_js(self, prettier_binary):
        """Test: start-equals-end.js"""
        input_code = 'foo = 1.0000;bar = 1.0000;baz=1.0000;\n// The range will be 13~13, should not format anything\n'
        expected = 'foo = 1.0000;bar = 1.0000;baz=1.0000;\n// The range will be 13~13, should not format anything\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="start-equals-end.js", rangeEnd=13, rangeStart=13
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestRegex:
    """Tests for regex formatting."""

    def test_0000_d_flag_js(self, prettier_binary):
        """Test: d-flag.js"""
        input_code = '/./d;\n'
        expected = '/./d;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="d-flag.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestStrings:
    """Tests for strings formatting."""

    def test_0000_escaped_js(self, prettier_binary):
        """Test: escaped.js"""
        input_code = 'export const MSG_GENERIC_OPERATION_FAILURE_BODY_1 =\n  goog.getMsg("That\'s all we know");\n\nexport const MSG_GENERIC_OPERATION_FAILURE_BODY_2 =\n  goog.getMsg(\'That\\\'s all we know\');\n\nexport const MSG_GENERIC_OPERATION_FAILURE_BODY_3 =\n  goog.getMsg("That\\\'s all we know");\n'
        expected = 'export const MSG_GENERIC_OPERATION_FAILURE_BODY_1 =\n  goog.getMsg("That\'s all we know");\n\nexport const MSG_GENERIC_OPERATION_FAILURE_BODY_2 =\n  goog.getMsg("That\'s all we know");\n\nexport const MSG_GENERIC_OPERATION_FAILURE_BODY_3 = goog.getMsg(\n  "That\\\'s all we know"\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="escaped.js", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTemplate:
    """Tests for template formatting."""

    def test_0000_parenthesis_js(self, prettier_binary):
        """Test: parenthesis.js"""
        input_code = '// "ArrowFunctionExpression"\n(() => {})``;\n\n// "AssignmentExpression"\n(b = c)``;\n\n// "AwaitExpression"\nasync function f() {\n  (await b)``;\n}\n\n// "BinaryExpression"\n(b + c)``;\n\n// "CallExpression"\nb()``;\n\n// "ClassExpression"\n(class {})``;\n\n// "ConditionalExpression"\n(b ? c : d)``;\n\n// "FunctionExpression"\n(function() {})``;\n\n// "LogicalExpression"\n(b || c)``;\n\n// "MemberExpression"\nb.c``;\n\n// "NewExpression"\n(new B())``;\n\n// "ObjectExpression"\n({})``;\n\n// "SequenceExpression"\n(b, c)``;\n\n// "TaggedTemplateExpression"\n(``)``;\n\n// "UnaryExpression"\n(void b)``;\n\n// "UpdateExpression"\n(++b)``;\n\n// "YieldExpression"\nfunction* d() {\n  (yield 1)``;\n}\n'
        expected = '// "ArrowFunctionExpression"\n(() => {})``;\n\n// "AssignmentExpression"\n(b = c)``;\n\n// "AwaitExpression"\nasync function f() {\n  (await b)``;\n}\n\n// "BinaryExpression"\n(b + c)``;\n\n// "CallExpression"\nb()``;\n\n// "ClassExpression"\n(class {})``;\n\n// "ConditionalExpression"\n(b ? c : d)``;\n\n// "FunctionExpression"\n(function () {})``;\n\n// "LogicalExpression"\n(b || c)``;\n\n// "MemberExpression"\nb.c``;\n\n// "NewExpression"\nnew B()``;\n\n// "ObjectExpression"\n({})``;\n\n// "SequenceExpression"\n(b, c)``;\n\n// "TaggedTemplateExpression"\n````;\n\n// "UnaryExpression"\n(void b)``;\n\n// "UpdateExpression"\n(++b)``;\n\n// "YieldExpression"\nfunction* d() {\n  (yield 1)``;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="parenthesis.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTemplate_Align:
    """Tests for template-align formatting."""

    def test_0000_indent_js(self, prettier_binary):
        """Test: indent.js"""
        input_code = '`\nMixed tabs and spaces:\n${() => {a}}\n \t${() => {a}}\n  \t${() => {a}}\n   \t${() => {a}}\n    \t${() => {a}}\n     \t${() => {a}}\n      \t${() => {a}}\n       \t${() => {a}}\n        \t${() => {a}}\n\nTabs:\n\t${() => {a}}\n\t\t${() => {a}}\n`\n'
        expected = '`\nMixed tabs and spaces:\n${() => {\n  a;\n}}\n \t${() => {\n    a;\n  }}\n  \t${() => {\n      a;\n    }}\n   \t${() => {\n      a;\n    }}\n    \t${() => {\n        a;\n      }}\n     \t${() => {\n        a;\n      }}\n      \t${() => {\n          a;\n        }}\n       \t${() => {\n          a;\n        }}\n        \t${() => {\n            a;\n          }}\n\nTabs:\n\t${() => {\n    a;\n  }}\n\t\t${() => {\n      a;\n    }}\n`;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="indent.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTernaries:
    """Tests for ternaries formatting."""

    def test_0000_func_call_js(self, prettier_binary):
        """Test: func-call.js"""
        input_code = 'fn(\n  bifornCringerMoshedPerplexSawder,\n  askTrovenaBeenaDependsRowans,\n  glimseGlyphsHazardNoopsTieTie === averredBathersBoxroomBuggyNurl &&\n    anodyneCondosMalateOverateRetinol\n      ? annularCooeedSplicesWalksWayWay\n      : kochabCooieGameOnOboleUnweave\n);\n// TODO(rattrayalex): try to indent consequent/alternate here.\n'
        expected = 'fn(\n    bifornCringerMoshedPerplexSawder,\n    askTrovenaBeenaDependsRowans,\n    (\n        glimseGlyphsHazardNoopsTieTie === averredBathersBoxroomBuggyNurl &&\n            anodyneCondosMalateOverateRetinol\n    ) ?\n        annularCooeedSplicesWalksWayWay\n    :   kochabCooieGameOnOboleUnweave,\n);\n// TODO(rattrayalex): try to indent consequent/alternate here.\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="func-call.js", experimentalTernaries=True, tabWidth=4
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_nested_js(self, prettier_binary):
        """Test: nested.js"""
        input_code = 'let icecream = what == "cone"\n  ? p => !!p ? `here\'s your ${p} cone` : `just the empty cone for you`\n  : p => `here\'s your ${p} ${what}`;\n\nconst value = condition1\n? value1\n: condition2\n    ? value2\n    : condition3\n        ? value3\n        : value4;\n\n\nconst StorybookLoader = ({ match }) => (\n  match.params.storyId === "button"\n    ? <ButtonStorybook />\n    : match.params.storyId === "color"\n    ? <ColorBook />\n    : match.params.storyId === "typography"\n    ? <TypographyBook />\n    : match.params.storyId === "loading"\n    ? <LoaderStorybook />\n    : match.params.storyId === "deal-list"\n    ? <DealListStory />\n    : (\n      <Message>\n        <Title>{\'Missing story book\'}</Title>\n        <Content>\n          <BackButton/>\n        </Content>\n      </Message>\n    )\n)\n\nconst message =\n    i % 3 === 0 && i % 5 === 0 ?\n        \'fizzbuzz\'\n    : i % 3 === 0 ?\n        \'fizz\'\n    : i % 5 === 0 ?\n        \'buzz\'\n    :\n        String(i)\n\nconst paymentMessage = state == \'success\'\n  ? \'Payment completed successfully\'\n\n: state == \'processing\'\n  ? \'Payment processing\'\n\n: state == \'invalid_cvc\'\n  ? \'There was an issue with your CVC number\'\n\n: state == \'invalid_expiry\'\n  ? \'Expiry must be sometime in the past.\'\n\n  : \'There was an issue with the payment.  Please contact support.\'\n\nconst paymentMessage2 = state == \'success\'\n  ? 1 //\'Payment completed successfully\'\n\n: state == \'processing\'\n  ? 2 //\'Payment processing\'\n\n: state == \'invalid_cvc\'\n  ? 3 //\'There was an issue with your CVC number\'\n\n: true //state == \'invalid_expiry\'\n  ? 4 //\'Expiry must be sometime in the past.\'\n\n  : 5 // \'There was an issue with the payment.  Please contact support.\'\n\nconst foo = <div className={\'match-achievement-medal-type type\' + (medals[0].record ? \'-record\' : (medals[0].unique ? \'-unique\' : medals[0].type))}>\n\t{medals[0].record ? (\n\t\ti18n(\'Record\')\n\t) : medals[0].unique ? (\n\t\ti18n(\'Unique\')\n\t) : medals[0].type === 0 ? (\n\t\ti18n(\'Silver\')\n\t) : medals[0].type === 1 ? (\n\t\ti18n(\'Gold\')\n\t) : medals[0].type === 2 ? (\n\t\ti18n(\'Platinum\')\n\t) : (\n\t\ti18n(\'Theme\')\n\t)}\n</div>\n\na\n    ? literalline\n    : {\n      123: 12\n    }\n    ? line\n    : softline\n\nconst config = {\n    onFailure: onFailure !== undefined ? onFailure :   (\n      error => {\n          notify(\n              typeof error === \'string\' ?\n                  error\n              : error.message || \'ra.notification.http_error\',\n              \'warning\',\n              {\n                  _:\n                      typeof error === \'string\' ? error\n                      : error && error.message ? error.message\n                      : undefined,\n              }\n          );\n          refresh();\n      }\n    )\n}\n\nshowNotification(\n    typeof error === \'string\' ? error :   error.message || body,\n    level || \'warning\',\n    {\n        messageArgs,\n        undoable: false,\n    }\n)\n\nconst result = children && !isEmptyChildren(children)\n  ? children\n  : props.match\n    ? component\n      ? React.createElement(component, props)\n      : render\n        ? render(props)\n        : null\n    : null;\n'
        expected = 'let icecream =\n\twhat == "cone" ?\n\t\t(p) => (!!p ? `here\'s your ${p} cone` : `just the empty cone for you`)\n\t:\t(p) => `here\'s your ${p} ${what}`;\n\nconst value =\n\tcondition1 ? value1\n\t: condition2 ? value2\n\t: condition3 ? value3\n\t: value4;\n\nconst StorybookLoader = ({ match }) =>\n\tmatch.params.storyId === "button" ? <ButtonStorybook />\n\t: match.params.storyId === "color" ? <ColorBook />\n\t: match.params.storyId === "typography" ? <TypographyBook />\n\t: match.params.storyId === "loading" ? <LoaderStorybook />\n\t: match.params.storyId === "deal-list" ? <DealListStory />\n\t: <Message>\n\t\t\t<Title>{"Missing story book"}</Title>\n\t\t\t<Content>\n\t\t\t\t<BackButton />\n\t\t\t</Content>\n\t\t</Message>;\n\nconst message =\n\ti % 3 === 0 && i % 5 === 0 ? "fizzbuzz"\n\t: i % 3 === 0 ? "fizz"\n\t: i % 5 === 0 ? "buzz"\n\t: String(i);\n\nconst paymentMessage =\n\tstate == "success" ? "Payment completed successfully"\n\t: state == "processing" ? "Payment processing"\n\t: state == "invalid_cvc" ? "There was an issue with your CVC number"\n\t: state == "invalid_expiry" ? "Expiry must be sometime in the past."\n\t: "There was an issue with the payment.  Please contact support.";\n\nconst paymentMessage2 =\n\tstate == "success" ?\n\t\t1 //\'Payment completed successfully\'\n\t: state == "processing" ?\n\t\t2 //\'Payment processing\'\n\t: state == "invalid_cvc" ?\n\t\t3 //\'There was an issue with your CVC number\'\n\t: (\n\t\ttrue //state == \'invalid_expiry\'\n\t) ?\n\t\t4 //\'Expiry must be sometime in the past.\'\n\t:\t5; // \'There was an issue with the payment.  Please contact support.\'\n\nconst foo = (\n\t<div\n\t\tclassName={\n\t\t\t"match-achievement-medal-type type" +\n\t\t\t(medals[0].record ? "-record"\n\t\t\t: medals[0].unique ? "-unique"\n\t\t\t: medals[0].type)\n\t\t}\n\t>\n\t\t{medals[0].record ?\n\t\t\ti18n("Record")\n\t\t: medals[0].unique ?\n\t\t\ti18n("Unique")\n\t\t: medals[0].type === 0 ?\n\t\t\ti18n("Silver")\n\t\t: medals[0].type === 1 ?\n\t\t\ti18n("Gold")\n\t\t: medals[0].type === 2 ?\n\t\t\ti18n("Platinum")\n\t\t:\ti18n("Theme")}\n\t</div>\n);\n\na ? literalline\n: (\n\t{\n\t\t123: 12,\n\t}\n) ?\n\tline\n:\tsoftline;\n\nconst config = {\n\tonFailure:\n\t\tonFailure !== undefined ? onFailure : (\n\t\t\t(error) => {\n\t\t\t\tnotify(\n\t\t\t\t\ttypeof error === "string" ? error : (\n\t\t\t\t\t\terror.message || "ra.notification.http_error"\n\t\t\t\t\t),\n\t\t\t\t\t"warning",\n\t\t\t\t\t{\n\t\t\t\t\t\t_:\n\t\t\t\t\t\t\ttypeof error === "string" ? error\n\t\t\t\t\t\t\t: error && error.message ? error.message\n\t\t\t\t\t\t\t: undefined,\n\t\t\t\t\t},\n\t\t\t\t);\n\t\t\t\trefresh();\n\t\t\t}\n\t\t),\n};\n\nshowNotification(\n\ttypeof error === "string" ? error : error.message || body,\n\tlevel || "warning",\n\t{\n\t\tmessageArgs,\n\t\tundoable: false,\n\t},\n);\n\nconst result =\n\tchildren && !isEmptyChildren(children) ? children\n\t: props.match ?\n\t\tcomponent ? React.createElement(component, props)\n\t\t: render ? render(props)\n\t\t: null\n\t:\tnull;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="nested.js", experimentalTernaries=True, tabWidth=4, useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_test_js(self, prettier_binary):
        """Test: test.js"""
        input_code = "const obj0 = conditionIsTruthy ? shortThing : otherShortThing\n\nconst obj1 = conditionIsTruthy ? { some: 'long', object: 'with', lots: 'of', stuff } : shortThing\n\nconst obj2 = conditionIsTruthy ? shortThing : { some: 'long', object: 'with', lots: 'of', stuff }\n\nconst obj3 = conditionIsTruthy ? { some: 'eeeeeeeeeeeeven looooooooooooooooooooooooooooooonger', object: 'with', lots: 'of', stuff } : shortThing\n\nconst obj4 = conditionIsTruthy ? shortThing : { some: 'eeeeeeeeeeeeven looooooooooooooooooooooooooooooonger', object: 'with', lots: 'of', stuff }\n\nconst obj5 = conditionIsTruthy ? { some: 'long', object: 'with', lots: 'of', stuff } : { some: 'eeeeeeeeeeeeven looooooooooooooooooooooooooooooonger', object: 'with', lots: 'of', stuff }\n"
        expected = "const obj0 = conditionIsTruthy ? shortThing : otherShortThing\n\nconst obj1 = conditionIsTruthy ? { some: 'long', object: 'with', lots: 'of', stuff } : shortThing\n\nconst obj2 = conditionIsTruthy ? shortThing : { some: 'long', object: 'with', lots: 'of', stuff }\n\nconst obj3 = conditionIsTruthy ? { some: 'eeeeeeeeeeeeven looooooooooooooooooooooooooooooonger', object: 'with', lots: 'of', stuff } : shortThing\n\nconst obj4 = conditionIsTruthy ? shortThing : { some: 'eeeeeeeeeeeeven looooooooooooooooooooooooooooooonger', object: 'with', lots: 'of', stuff }\n\nconst obj5 = conditionIsTruthy ? { some: 'long', object: 'with', lots: 'of', stuff } : { some: 'eeeeeeeeeeeeven looooooooooooooooooooooooooooooonger', object: 'with', lots: 'of', stuff }\n"

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="test.js", experimentalTernaries=True, useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTest_Declarations:
    """Tests for test-declarations formatting."""

    def test_0000_jest_each_template_string_js(self, prettier_binary):
        """Test: jest-each-template-string.js"""
        input_code = 'test.each`\na | b         | c\n${1}      | ${[{ start: 5, end: 15 }]} | ${[1,2,3,4,5,6,7,8]}\n${1}| ${[{ start: 5, end: 15 }]} | ${["test", "string", "for", "prettier"]}\n${3}      | ${[{ start: 5, end: 15 }]} | ${[]}\n${4} | ${[{ start: 1, end: 3 },{ start: 15, end: 20 },]} | ${[]}\n`("example test", ({a, b, c}) => {})\n\n\ntest.each`\na | \n${[{ a: 1, b: 3 },{ c: 15, d: 20 }]}| \n${[{ start: 1, end: 3 },{ start: 15, end: 20 }, { start: 15, end: 20 },]}| \n`("example test", ({a, b, c}) => {})\n'
        expected = 'test.each`\n  a    | b                                                 | c\n  ${1} | ${[{ start: 5, end: 15 }]}                        | ${[1, 2, 3, 4, 5, 6, 7, 8]}\n  ${1} | ${[{ start: 5, end: 15 }]}                        | ${["test", "string", "for", "prettier"]}\n  ${3} | ${[{ start: 5, end: 15 }]}                        | ${[]}\n  ${4} | ${[{ start: 1, end: 3 }, { start: 15, end: 20 }]} | ${[]}\n`("example test", ({ a, b, c }) => {});\n\ntest.each`\n  a                                                                         |\n  ${[{ a: 1, b: 3 }, { c: 15, d: 20 }]}\n  ${[{ start: 1, end: 3 }, { start: 15, end: 20 }, { start: 15, end: 20 }]}\n`("example test", ({ a, b, c }) => {});\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="jest-each-template-string.js", arrowParens="avoid"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestThrow_Expressions:
    """Tests for throw_expressions formatting."""

    def test_0000_throw_expression_js(self, prettier_binary):
        """Test: throw_expression.js"""
        input_code = 'function save(filename = throw new TypeError("Argument required")) {}\n\nlint(ast, {\n  with: () => throw new Error("avoid using \'with\' statements.")\n});\n\nfunction getEncoder(encoding) {\n  const encoder = encoding === "utf8" ? new UTF8Encoder()\n                : encoding === "utf16le" ? new UTF16Encoder(false)\n                : encoding === "utf16be" ? new UTF16Encoder(true)\n                : throw new Error("Unsupported encoding");\n}\n\nclass Product {\n  get id() { return this._id; }\n  set id(value) { this._id = value || throw new Error("Invalid value"); }\n}\n'
        expected = 'function save(filename = throw new TypeError("Argument required")) {}\n\nlint(ast, {\n  with: () => throw new Error("avoid using \'with\' statements."),\n});\n\nfunction getEncoder(encoding) {\n  const encoder =\n    encoding === "utf8"\n      ? new UTF8Encoder()\n      : encoding === "utf16le"\n        ? new UTF16Encoder(false)\n        : encoding === "utf16be"\n          ? new UTF16Encoder(true)\n          : throw new Error("Unsupported encoding");\n}\n\nclass Product {\n  get id() {\n    return this._id;\n  }\n  set id(value) {\n    this._id = value || throw new Error("Invalid value");\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="throw_expression.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTrailing_Comma:
    """Tests for trailing-comma formatting."""

    def test_0000_dynamic_import_js(self, prettier_binary):
        """Test: dynamic-import.js"""
        input_code = "import(\n  'myreallylongdynamicallyloadedmodulenamemyreallylongdynamicallyloadedmodulename'\n);\n"
        expected = 'import("myreallylongdynamicallyloadedmodulenamemyreallylongdynamicallyloadedmodulename");\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="dynamic-import.js", trailingComma="none"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


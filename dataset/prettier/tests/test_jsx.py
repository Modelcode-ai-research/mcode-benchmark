"""
Integration tests for Prettier jsx formatting.

Auto-generated from Prettier snapshot tests.
Total: 50 tests
"""

import subprocess
import pytest


class TestAttr_Element:
    """Tests for attr-element formatting."""

    def test_0000_attr_element_js(self, prettier_binary):
        """Test: attr-element.js"""
        input_code = '<Foo prop=<Bar><Baz /></Bar> />;\n<Foo prop=<><Bar><Baz /></Bar></> />;\n'
        expected = '<Foo\n  prop=<Bar>\n    <Baz />\n  </Bar>\n/>;\n<Foo\n  prop=<>\n    <Bar>\n      <Baz />\n    </Bar>\n  </>\n/>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="attr-element.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestBinary_Expressions:
    """Tests for binary-expressions formatting."""

    def test_0000_relational_operators_js(self, prettier_binary):
        """Test: relational-operators.js"""
        input_code = '(<div />) < 5;\n<div /> > 5;\n(<div></div>) < 5;\n<div></div> > 5;\n\n<div /> <= 5;\n<div /> >= 5;\n<div></div> <= 5;\n<div></div> >= 5;\n\n(<div />) < <div />;\n<div /> > <div />;\n(<div></div>) < <div></div>;\n<div></div> > <div></div>;\n\n<div /> <= <div />;\n<div /> >= <div />;\n<div></div> <= <div></div>;\n<div></div> >= <div></div>;\n'
        expected = '(<div />) < 5;\n<div /> > 5;\n(<div></div>) < 5;\n<div></div> > 5;\n\n<div /> <= 5;\n<div /> >= 5;\n<div></div> <= 5;\n<div></div> >= 5;\n\n(<div />) < <div />;\n<div /> > <div />;\n(<div></div>) < <div></div>;\n<div></div> > <div></div>;\n\n<div /> <= <div />;\n<div /> >= <div />;\n<div></div> <= <div></div>;\n<div></div> >= <div></div>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="relational-operators.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestComments:
    """Tests for comments formatting."""

    def test_0000_eslint_disable_js(self, prettier_binary):
        """Test: eslint-disable.js"""
        input_code = 'const render = items => (\n  <div>{ /* eslint-disable */\n    \t items.map(item => null)\n      /* eslint-enable */    }</div>\n)\n'
        expected = 'const render = (items) => (\n  <div>\n    {\n      /* eslint-disable */\n      items.map((item) => null)\n      /* eslint-enable */\n    }\n  </div>\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="eslint-disable.js", bracketSameLine=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_in_end_tag_js(self, prettier_binary):
        """Test: in-end-tag.js"""
        input_code = '/* =========== before slash =========== */\n<a><// line\n/a>;\n<a></* block */\n/a>;\n\n<><// line\n/>;\n<></* block */\n/>;\n\n/* =========== after slash =========== */\n<a></ // line\na>;\n<a></ /* block */\na>;\n\n<></ // line\n>;\n<></ /* block */\n>;\n\n/* =========== after name =========== */\n<a></a // line\n>;\n<a></a /* block */\n>;\n\n\n/* =========== block =========== */\n<a></a /* block */>;\n<></ /* block */>;\n\n/* =========== multiple ===========  */\n<a><// line 1\n// line 2\n/a>;\n<a></* block1 */ /* block2 */\n/a>;\n<a></* block */ // line\n/a>;\n\n<><// line 1\n// line 2\n/>;\n<></* block1 */ /* block2 */\n/>;\n<></* block */ // line\n/>;'
        expected = '/* =========== before slash =========== */\n<a></\n  // line\n  a\n>;\n<a></ /* block */\na>;\n\n<></\n  // line\n>;\n<></ /* block */>;\n\n/* =========== after slash =========== */\n<a></\n  // line\n  a\n>;\n<a></ /* block */\na>;\n\n<></\n  // line\n>;\n<></ /* block */>;\n\n/* =========== after name =========== */\n<a></a>; // line\n<a></a /* block */>;\n\n/* =========== block =========== */\n<a></a /* block */>;\n<></ /* block */>;\n\n/* =========== multiple ===========  */\n<a></\n  // line 1\n  // line 2\n  a\n>;\n<a></ /* block1 */ /* block2 */\na>;\n<a></\n  /* block */ // line\n  a\n>;\n\n<></\n  // line 1\n  // line 2\n>;\n<></ /* block1 */\n  /* block2 */>;\n<></\n  /* block */\n  // line\n>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="in-end-tag.js", bracketSameLine=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_jsx_tag_comment_after_prop_js(self, prettier_binary):
        """Test: jsx-tag-comment-after-prop.js"""
        input_code = '// https://github.com/typescript-eslint/typescript-eslint/pull/703\n\nconst pure = () => {\n  return (\n      <Foo\n        // one\n        foo={123}\n        // two\n        bar="woof"\n      />\n  );\n}'
        expected = '// https://github.com/typescript-eslint/typescript-eslint/pull/703\n\nconst pure = () => {\n  return (\n    <Foo\n      // one\n      foo={123}\n      // two\n      bar="woof"\n    />\n  );\n};\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="jsx-tag-comment-after-prop.js", bracketSameLine=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestCursor:
    """Tests for cursor formatting."""

    def test_0000_after_tag_js(self, prettier_binary):
        """Test: after-tag.js"""
        input_code = '<>a\n  <div>\n    hi\n  </div>\n</>\n'
        expected = '<>\n  a<div>hi</div>\n</>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="after-tag.js", cursorOffset=11
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_before_tag_js(self, prettier_binary):
        """Test: before-tag.js"""
        input_code = '// The cursor position we end up with in this test case is perverse. I think\n// the cause is the one described in https://github.com/prettier/prettier/issues/15793.\n// Remove this comment once the behavior is fixed.\n<>a\n  <div>\n    hi\n  </div>\n</>\n'
        expected = '// The cursor position we end up with in this test case is perverse. I think\n// the cause is the one described in https://github.com/prettier/prettier/issues/15793.\n// Remove this comment once the behavior is fixed.\n<>\n  a<div>hi</div>\n</>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="before-tag.js", cursorOffset=222
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_in_tag_js(self, prettier_binary):
        """Test: in-tag.js"""
        input_code = '<>a\n  <div>\n    hi\n  </div>\n</>\n'
        expected = '<>\n  a<div>hi</div>\n</>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="in-tag.js", cursorOffset=9
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestDeprecated_Jsx_Bracket_Same_Line_Option:
    """Tests for deprecated-jsx-bracket-same-line-option formatting."""

    def test_0000_jsx_js(self, prettier_binary):
        """Test: jsx.js"""
        input_code = '<SomeHighlyConfiguredComponent\n  onEnter={this.onEnter}\n  onLeave={this.onLeave}\n  onChange={this.onChange}\n  initialValue={this.state.initialValue}\n  ignoreStuff={true}\n>\n  <div>and the children go here</div>\n  <div>and here too</div>\n</SomeHighlyConfiguredComponent>\n'
        expected = '<SomeHighlyConfiguredComponent\n  onEnter={this.onEnter}\n  onLeave={this.onLeave}\n  onChange={this.onChange}\n  initialValue={this.state.initialValue}\n  ignoreStuff={true}>\n  <div>and the children go here</div>\n  <div>and here too</div>\n</SomeHighlyConfiguredComponent>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="jsx.js", bracketSameLine=True, jsxBracketSameLine=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_jsx_js(self, prettier_binary):
        """Test: jsx.js"""
        input_code = '<SomeHighlyConfiguredComponent\n  onEnter={this.onEnter}\n  onLeave={this.onLeave}\n  onChange={this.onChange}\n  initialValue={this.state.initialValue}\n  ignoreStuff={true}\n>\n  <div>and the children go here</div>\n  <div>and here too</div>\n</SomeHighlyConfiguredComponent>\n'
        expected = '<SomeHighlyConfiguredComponent\n  onEnter={this.onEnter}\n  onLeave={this.onLeave}\n  onChange={this.onChange}\n  initialValue={this.state.initialValue}\n  ignoreStuff={true}>\n  <div>and the children go here</div>\n  <div>and here too</div>\n</SomeHighlyConfiguredComponent>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="jsx.js", bracketSameLine=True, jsxBracketSameLine=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestDo:
    """Tests for do formatting."""

    def test_0000_do_js(self, prettier_binary):
        """Test: do.js"""
        input_code = '<div>\n  {do {\n\t  1\n  }}\n</div>\n'
        expected = '<div>\n  {do {\n    1;\n  }}\n</div>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="do.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestEscape:
    """Tests for escape formatting."""

    def test_0000_escape_js(self, prettier_binary):
        """Test: escape.js"""
        input_code = '<div>&lt;</div>\n'
        expected = '<div>&lt;</div>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="escape.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestExpression_With_Types:
    """Tests for expression-with-types formatting."""

    def test_0000_expression_js(self, prettier_binary):
        """Test: expression.js"""
        input_code = '<Component\n  onChange={(\n    key: "possible_key_1" | "possible_key_2" | "possible_key_3",\n    value: string | Immutable.List<string>,\n  ) => {\n    this.setState({\n      updatedTask: this.state.updatedTask.set(key, value)\n    });\n  }}\n/>;\n\n<Component>\n  {(\n    key: "possible_key_1" | "possible_key_2" | "possible_key_3",\n    value: string | Immutable.List<string>,\n  ) => {\n    this.setState({\n      updatedTask: this.state.updatedTask.set(key, value)\n    });\n  }}\n</Component>;\n'
        expected = '<Component\n  onChange={(\n    key: "possible_key_1" | "possible_key_2" | "possible_key_3",\n    value: string | Immutable.List<string>,\n  ) => {\n    this.setState({\n      updatedTask: this.state.updatedTask.set(key, value),\n    });\n  }}\n/>;\n\n<Component>\n  {(\n    key: "possible_key_1" | "possible_key_2" | "possible_key_3",\n    value: string | Immutable.List<string>,\n  ) => {\n    this.setState({\n      updatedTask: this.state.updatedTask.set(key, value),\n    });\n  }}\n</Component>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="flow",
            print_width=80, stdin_file_path="expression.js", jsxSingleQuote=False, singleQuote=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_expression_js(self, prettier_binary):
        """Test: expression.js"""
        input_code = '<Component\n  onChange={(\n    key: "possible_key_1" | "possible_key_2" | "possible_key_3",\n    value: string | Immutable.List<string>,\n  ) => {\n    this.setState({\n      updatedTask: this.state.updatedTask.set(key, value)\n    });\n  }}\n/>;\n\n<Component>\n  {(\n    key: "possible_key_1" | "possible_key_2" | "possible_key_3",\n    value: string | Immutable.List<string>,\n  ) => {\n    this.setState({\n      updatedTask: this.state.updatedTask.set(key, value)\n    });\n  }}\n</Component>;\n'
        expected = "<Component\n  onChange={(\n    key: 'possible_key_1' | 'possible_key_2' | 'possible_key_3',\n    value: string | Immutable.List<string>,\n  ) => {\n    this.setState({\n      updatedTask: this.state.updatedTask.set(key, value),\n    });\n  }}\n/>;\n\n<Component>\n  {(\n    key: 'possible_key_1' | 'possible_key_2' | 'possible_key_3',\n    value: string | Immutable.List<string>,\n  ) => {\n    this.setState({\n      updatedTask: this.state.updatedTask.set(key, value),\n    });\n  }}\n</Component>;\n"

        result = prettier_binary.format_code(
            input_code,
            parser="flow",
            print_width=80, stdin_file_path="expression.js", jsxSingleQuote=False, singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestFragment:
    """Tests for fragment formatting."""

    def test_0000_fragment_js(self, prettier_binary):
        """Test: fragment.js"""
        input_code = '<></>;\n\n<>\n   text\n</>;\n\n<>\n  <Component />\n  <Component />\n</>;\n\n<>\n  text\n  <h2>heading</h2>\n  text\n  <h2>heading</h2>\n  text\n</>;\n\n<div>\n  <>\n    <>\n      <span>Hello</span>\n      <span>world</span>\n    </>\n    <>\n      <span>Goodbye</span>\n      <span>world</span>\n    </>\n  </>\n</div>;\n\nfoo = (\n  // comment\n  <></>\n);\n\n</* open fragment */>\n  <Component />\n  <Component />\n</ /* close fragment */>;\n\n< // open fragment\n>\n  <Component />\n  <Component />\n</ // close fragment\n>;\n\n[<></>, <></>];\nconst fun1 = () => <></>;\nx = <></>\nfunction fun2(param = <></>) {}\n1 + <></>;\n1 || <></>;\nfun2(<></>);\ntest ? <></> : x;\n<></>;\n<a>\n  <></>\n</a>;\nconst obj = {\n  foo: <></>\n};\nconst fragmentVar = <></>;\nfunction fun3() {\n  return <></>;\n}\n(<></>).toString();\n(<></>).props;\n(<></>)["computed"];\n(<></>)["computed"]();\n'
        expected = '<></>;\n\n<>text</>;\n\n<>\n  <Component />\n  <Component />\n</>;\n\n<>\n  text\n  <h2>heading</h2>\n  text\n  <h2>heading</h2>\n  text\n</>;\n\n<div>\n  <>\n    <>\n      <span>Hello</span>\n      <span>world</span>\n    </>\n    <>\n      <span>Goodbye</span>\n      <span>world</span>\n    </>\n  </>\n</div>;\n\nfoo = (\n  // comment\n  <></>\n);\n\n</* open fragment */>\n  <Component />\n  <Component />\n</ /* close fragment */>;\n\n<\n  // open fragment\n>\n  <Component />\n  <Component />\n</\n  // close fragment\n>;\n\n[<></>, <></>];\nconst fun1 = () => <></>;\nx = <></>;\nfunction fun2(param = <></>) {}\n1 + <></>;\n1 || <></>;\nfun2(<></>);\ntest ? <></> : x;\n<></>;\n<a>\n  <></>\n</a>;\nconst obj = {\n  foo: <></>,\n};\nconst fragmentVar = <></>;\nfunction fun3() {\n  return <></>;\n}\n(<></>).toString();\n(<></>).props;\n(<></>)["computed"];\n(<></>)["computed"]();\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="fragment.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestIgnore:
    """Tests for ignore formatting."""

    def test_0000_spread_js(self, prettier_binary):
        """Test: spread.js"""
        input_code = '// #8736\n\nfunction HelloWorld() {\n  return (\n    <div\n      {...{} /*\n      // @ts-ignore */ /* prettier-ignore */}\n      invalidProp="HelloWorld"\n    >\n      test\n    </div>\n  );\n}\n\na = <div {.../* prettier-ignore */b}/>\na = <div {...b/* prettier-ignore */}/>\na = <div {.../* prettier-ignore */{}}/>\na = <div {...{/* prettier-ignore */}}/>\na = <div {...{}/* prettier-ignore */}/>\n'
        expected = '// #8736\n\nfunction HelloWorld() {\n  return (\n    <div\n      {\n        ...{} /*\n      // @ts-ignore */ /* prettier-ignore */\n      }\n      invalidProp="HelloWorld"\n    >\n      test\n    </div>\n  );\n}\n\na = <div {/* prettier-ignore */ ...b} />;\na = <div {...b /* prettier-ignore */} />;\na = <div {/* prettier-ignore */ ...{}} />;\na = <div {...{/* prettier-ignore */}} />;\na = <div {...{} /* prettier-ignore */} />;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="spread.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestJsx:
    """Tests for jsx formatting."""

    def test_0000_array_iter_js(self, prettier_binary):
        """Test: array-iter.js"""
        input_code = 'const UsersList = ({ users }) => (\n  <section>\n    <h2>Users list</h2>\n    <ul>\n      {users.map(user => (\n        <li key={user.id}>{user.name}</li>\n      ))}\n    </ul>\n  </section>\n)\n\nconst TodoList = ({ todos }) => (\n  <div className="TodoList">\n    <ul>{_.map(todos, (todo, i) => <TodoItem key={i} {...todo} />)}</ul>\n  </div>\n);\n\n<div className="search-filter-chips">\n    {scopes\n        .filter(scope => scope.value !== \'\')\n        .map((scope, i) => (\n            <FilterChip\n                query={this.props.query}\n                onFilterChosen={this.onSearchScopeClicked}\n                key={i}\n                value={scope.value}\n                name={scope.name}\n            />\n        ))}\n</div>\n'
        expected = 'const UsersList = ({ users }) => (\n  <section>\n    <h2>Users list</h2>\n    <ul>\n      {users.map((user) => (\n        <li key={user.id}>{user.name}</li>\n      ))}\n    </ul>\n  </section>\n);\n\nconst TodoList = ({ todos }) => (\n  <div className="TodoList">\n    <ul>\n      {_.map(todos, (todo, i) => (\n        <TodoItem key={i} {...todo} />\n      ))}\n    </ul>\n  </div>\n);\n\n<div className="search-filter-chips">\n  {scopes\n    .filter((scope) => scope.value !== "")\n    .map((scope, i) => (\n      <FilterChip\n        query={this.props.query}\n        onFilterChosen={this.onSearchScopeClicked}\n        key={i}\n        value={scope.value}\n        name={scope.name}\n      />\n    ))}\n</div>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="array-iter.js", jsxSingleQuote=False, singleQuote=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_array_iter_js(self, prettier_binary):
        """Test: array-iter.js"""
        input_code = 'const UsersList = ({ users }) => (\n  <section>\n    <h2>Users list</h2>\n    <ul>\n      {users.map(user => (\n        <li key={user.id}>{user.name}</li>\n      ))}\n    </ul>\n  </section>\n)\n\nconst TodoList = ({ todos }) => (\n  <div className="TodoList">\n    <ul>{_.map(todos, (todo, i) => <TodoItem key={i} {...todo} />)}</ul>\n  </div>\n);\n\n<div className="search-filter-chips">\n    {scopes\n        .filter(scope => scope.value !== \'\')\n        .map((scope, i) => (\n            <FilterChip\n                query={this.props.query}\n                onFilterChosen={this.onSearchScopeClicked}\n                key={i}\n                value={scope.value}\n                name={scope.name}\n            />\n        ))}\n</div>\n'
        expected = 'const UsersList = ({ users }) => (\n  <section>\n    <h2>Users list</h2>\n    <ul>\n      {users.map((user) => (\n        <li key={user.id}>{user.name}</li>\n      ))}\n    </ul>\n  </section>\n);\n\nconst TodoList = ({ todos }) => (\n  <div className="TodoList">\n    <ul>\n      {_.map(todos, (todo, i) => (\n        <TodoItem key={i} {...todo} />\n      ))}\n    </ul>\n  </div>\n);\n\n<div className="search-filter-chips">\n  {scopes\n    .filter((scope) => scope.value !== \'\')\n    .map((scope, i) => (\n      <FilterChip\n        query={this.props.query}\n        onFilterChosen={this.onSearchScopeClicked}\n        key={i}\n        value={scope.value}\n        name={scope.name}\n      />\n    ))}\n</div>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="array-iter.js", jsxSingleQuote=False, singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_arrow_js(self, prettier_binary):
        """Test: arrow.js"""
        input_code = "() => <Component><Children/></Component>;\n() => () => <Component><Children/></Component>;\n() => () => () => <Component><Children/></Component>;\n\n() => <div>Some text here</div>;\n() => () => <div>Some text here</div>;\n() => () => () => <div>Some text here</div>;\n\n() => <div>Long long long long long, very very long text. And more text. Another text.</div>;\n() => () => <div>Long long long long long, very very long text. And more text. Another text.</div>;\n() => () => () => <div>Long long long long long, very very long text. And more text. Another text.</div>;\n\n<Prettier>\n  {We => 'The purple monkey danced with a tambourine made of cheese.' + 'The robot chef cooked a cake that tasted like rainbows.' + 'The talking pineapple sang a lullaby to the sleepy giraffe.'}\n</Prettier>;\n<Prettier>\n  {We => love => 'The purple monkey danced with a tambourine made of cheese.' + 'The robot chef cooked a cake that tasted like rainbows.' + 'The talking pineapple sang a lullaby to the sleepy giraffe.'}\n</Prettier>;\n<Prettier>\n  {We => love => currying => 'The purple monkey danced with a tambourine made of cheese.' + 'The robot chef cooked a cake that tasted like rainbows.' + 'The talking pineapple sang a lullaby to the sleepy giraffe.'}\n</Prettier>;\n"
        expected = '() => (\n  <Component>\n    <Children />\n  </Component>\n);\n() => () => (\n  <Component>\n    <Children />\n  </Component>\n);\n() => () => () => (\n  <Component>\n    <Children />\n  </Component>\n);\n\n() => <div>Some text here</div>;\n() => () => <div>Some text here</div>;\n() => () => () => <div>Some text here</div>;\n\n() => (\n  <div>\n    Long long long long long, very very long text. And more text. Another text.\n  </div>\n);\n() => () => (\n  <div>\n    Long long long long long, very very long text. And more text. Another text.\n  </div>\n);\n() => () => () => (\n  <div>\n    Long long long long long, very very long text. And more text. Another text.\n  </div>\n);\n\n<Prettier>\n  {(We) =>\n    "The purple monkey danced with a tambourine made of cheese." +\n    "The robot chef cooked a cake that tasted like rainbows." +\n    "The talking pineapple sang a lullaby to the sleepy giraffe."\n  }\n</Prettier>;\n<Prettier>\n  {(We) => (love) =>\n    "The purple monkey danced with a tambourine made of cheese." +\n    "The robot chef cooked a cake that tasted like rainbows." +\n    "The talking pineapple sang a lullaby to the sleepy giraffe."\n  }\n</Prettier>;\n<Prettier>\n  {(We) => (love) => (currying) =>\n    "The purple monkey danced with a tambourine made of cheese." +\n    "The robot chef cooked a cake that tasted like rainbows." +\n    "The talking pineapple sang a lullaby to the sleepy giraffe."\n  }\n</Prettier>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="arrow.js", jsxSingleQuote=False, singleQuote=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_arrow_js(self, prettier_binary):
        """Test: arrow.js"""
        input_code = "() => <Component><Children/></Component>;\n() => () => <Component><Children/></Component>;\n() => () => () => <Component><Children/></Component>;\n\n() => <div>Some text here</div>;\n() => () => <div>Some text here</div>;\n() => () => () => <div>Some text here</div>;\n\n() => <div>Long long long long long, very very long text. And more text. Another text.</div>;\n() => () => <div>Long long long long long, very very long text. And more text. Another text.</div>;\n() => () => () => <div>Long long long long long, very very long text. And more text. Another text.</div>;\n\n<Prettier>\n  {We => 'The purple monkey danced with a tambourine made of cheese.' + 'The robot chef cooked a cake that tasted like rainbows.' + 'The talking pineapple sang a lullaby to the sleepy giraffe.'}\n</Prettier>;\n<Prettier>\n  {We => love => 'The purple monkey danced with a tambourine made of cheese.' + 'The robot chef cooked a cake that tasted like rainbows.' + 'The talking pineapple sang a lullaby to the sleepy giraffe.'}\n</Prettier>;\n<Prettier>\n  {We => love => currying => 'The purple monkey danced with a tambourine made of cheese.' + 'The robot chef cooked a cake that tasted like rainbows.' + 'The talking pineapple sang a lullaby to the sleepy giraffe.'}\n</Prettier>;\n"
        expected = "() => (\n  <Component>\n    <Children />\n  </Component>\n);\n() => () => (\n  <Component>\n    <Children />\n  </Component>\n);\n() => () => () => (\n  <Component>\n    <Children />\n  </Component>\n);\n\n() => <div>Some text here</div>;\n() => () => <div>Some text here</div>;\n() => () => () => <div>Some text here</div>;\n\n() => (\n  <div>\n    Long long long long long, very very long text. And more text. Another text.\n  </div>\n);\n() => () => (\n  <div>\n    Long long long long long, very very long text. And more text. Another text.\n  </div>\n);\n() => () => () => (\n  <div>\n    Long long long long long, very very long text. And more text. Another text.\n  </div>\n);\n\n<Prettier>\n  {(We) =>\n    'The purple monkey danced with a tambourine made of cheese.' +\n    'The robot chef cooked a cake that tasted like rainbows.' +\n    'The talking pineapple sang a lullaby to the sleepy giraffe.'\n  }\n</Prettier>;\n<Prettier>\n  {(We) => (love) =>\n    'The purple monkey danced with a tambourine made of cheese.' +\n    'The robot chef cooked a cake that tasted like rainbows.' +\n    'The talking pineapple sang a lullaby to the sleepy giraffe.'\n  }\n</Prettier>;\n<Prettier>\n  {(We) => (love) => (currying) =>\n    'The purple monkey danced with a tambourine made of cheese.' +\n    'The robot chef cooked a cake that tasted like rainbows.' +\n    'The talking pineapple sang a lullaby to the sleepy giraffe.'\n  }\n</Prettier>;\n"

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="arrow.js", jsxSingleQuote=False, singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_attr_comments_js(self, prettier_binary):
        """Test: attr-comments.js"""
        input_code = '<Component\n  propFn={\n    // comment\n    function(arg) {\n      fn(arg);\n    }\n  }\n  propArrowFn={\n    // comment\n    arg => fn(arg)\n  }\n  propArrowWithBreak={\n    // comment\n    arg =>\n      fn({\n        makeItBreak\n      })\n  }\n  propArray={\n    // comment\n    [el1, el2]\n  }\n  propObj={\n    // comment\n    { key: val }\n  }\n  propTemplate={\n    // comment\n    `text`\n  }\n/>;\n'
        expected = '<Component\n  propFn={\n    // comment\n    function (arg) {\n      fn(arg);\n    }\n  }\n  propArrowFn={\n    // comment\n    (arg) => fn(arg)\n  }\n  propArrowWithBreak={\n    // comment\n    (arg) =>\n      fn({\n        makeItBreak,\n      })\n  }\n  propArray={\n    // comment\n    [el1, el2]\n  }\n  propObj={\n    // comment\n    { key: val }\n  }\n  propTemplate={\n    // comment\n    `text`\n  }\n/>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="attr-comments.js", jsxSingleQuote=False, singleQuote=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0005_attr_comments_js(self, prettier_binary):
        """Test: attr-comments.js"""
        input_code = '<Component\n  propFn={\n    // comment\n    function(arg) {\n      fn(arg);\n    }\n  }\n  propArrowFn={\n    // comment\n    arg => fn(arg)\n  }\n  propArrowWithBreak={\n    // comment\n    arg =>\n      fn({\n        makeItBreak\n      })\n  }\n  propArray={\n    // comment\n    [el1, el2]\n  }\n  propObj={\n    // comment\n    { key: val }\n  }\n  propTemplate={\n    // comment\n    `text`\n  }\n/>;\n'
        expected = '<Component\n  propFn={\n    // comment\n    function (arg) {\n      fn(arg);\n    }\n  }\n  propArrowFn={\n    // comment\n    (arg) => fn(arg)\n  }\n  propArrowWithBreak={\n    // comment\n    (arg) =>\n      fn({\n        makeItBreak,\n      })\n  }\n  propArray={\n    // comment\n    [el1, el2]\n  }\n  propObj={\n    // comment\n    { key: val }\n  }\n  propTemplate={\n    // comment\n    `text`\n  }\n/>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="attr-comments.js", jsxSingleQuote=False, singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0006_await_js(self, prettier_binary):
        """Test: await.js"""
        input_code = 'async function testFunction() {\n  const short = <>\n    {await Promise.all(\n      hierarchyCriticism\n    )}\n    {await hierarchyCriticism.ic.me.oa.p}\n    {await hierarchyCriticism}\n\n    {Promise.all(\n      hierarchyCriticism\n    )}\n    {hierarchyCriticism.ic.me.oa.p}\n    {hierarchyCriticism}\n  </>\n\n  const long = <>\n    {await Promise.all(\n      hierarchyCriticismIncongruousCooperateMaterialEducationOriginalArticulateParameter\n    )}\n    {await hierarchyCriticism.IncongruousCooperate.MaterialEducation.OriginalArticulate.Parameter}\n    {await hierarchyCriticismIncongruousCooperateMaterialEducationOriginalArticulateParameter}\n\n    {Promise.all(\n      hierarchyCriticismIncongruousCooperateMaterialEducationOriginalArticulateParameter\n    )}\n    {hierarchyCriticism.IncongruousCooperate.MaterialEducation.OriginalArticulate.Parameter}\n    {hierarchyCriticismIncongruousCooperateMaterialEducationOriginalArticulateParameter}\n  </>\n\n  const jsx = <>\n    {await (<IncongruousCooperate>\n      material education original articulate parameter\n    </IncongruousCooperate>)}\n  </>\n}\n'
        expected = 'async function testFunction() {\n  const short = (\n    <>\n      {await Promise.all(hierarchyCriticism)}\n      {await hierarchyCriticism.ic.me.oa.p}\n      {await hierarchyCriticism}\n\n      {Promise.all(hierarchyCriticism)}\n      {hierarchyCriticism.ic.me.oa.p}\n      {hierarchyCriticism}\n    </>\n  );\n\n  const long = (\n    <>\n      {await Promise.all(\n        hierarchyCriticismIncongruousCooperateMaterialEducationOriginalArticulateParameter,\n      )}\n      {\n        await hierarchyCriticism.IncongruousCooperate.MaterialEducation\n          .OriginalArticulate.Parameter\n      }\n      {\n        await hierarchyCriticismIncongruousCooperateMaterialEducationOriginalArticulateParameter\n      }\n\n      {Promise.all(\n        hierarchyCriticismIncongruousCooperateMaterialEducationOriginalArticulateParameter,\n      )}\n      {\n        hierarchyCriticism.IncongruousCooperate.MaterialEducation\n          .OriginalArticulate.Parameter\n      }\n      {\n        hierarchyCriticismIncongruousCooperateMaterialEducationOriginalArticulateParameter\n      }\n    </>\n  );\n\n  const jsx = (\n    <>\n      {await (\n        <IncongruousCooperate>\n          material education original articulate parameter\n        </IncongruousCooperate>\n      )}\n    </>\n  );\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="await.js", jsxSingleQuote=False, singleQuote=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0007_await_js(self, prettier_binary):
        """Test: await.js"""
        input_code = 'async function testFunction() {\n  const short = <>\n    {await Promise.all(\n      hierarchyCriticism\n    )}\n    {await hierarchyCriticism.ic.me.oa.p}\n    {await hierarchyCriticism}\n\n    {Promise.all(\n      hierarchyCriticism\n    )}\n    {hierarchyCriticism.ic.me.oa.p}\n    {hierarchyCriticism}\n  </>\n\n  const long = <>\n    {await Promise.all(\n      hierarchyCriticismIncongruousCooperateMaterialEducationOriginalArticulateParameter\n    )}\n    {await hierarchyCriticism.IncongruousCooperate.MaterialEducation.OriginalArticulate.Parameter}\n    {await hierarchyCriticismIncongruousCooperateMaterialEducationOriginalArticulateParameter}\n\n    {Promise.all(\n      hierarchyCriticismIncongruousCooperateMaterialEducationOriginalArticulateParameter\n    )}\n    {hierarchyCriticism.IncongruousCooperate.MaterialEducation.OriginalArticulate.Parameter}\n    {hierarchyCriticismIncongruousCooperateMaterialEducationOriginalArticulateParameter}\n  </>\n\n  const jsx = <>\n    {await (<IncongruousCooperate>\n      material education original articulate parameter\n    </IncongruousCooperate>)}\n  </>\n}\n'
        expected = 'async function testFunction() {\n  const short = (\n    <>\n      {await Promise.all(hierarchyCriticism)}\n      {await hierarchyCriticism.ic.me.oa.p}\n      {await hierarchyCriticism}\n\n      {Promise.all(hierarchyCriticism)}\n      {hierarchyCriticism.ic.me.oa.p}\n      {hierarchyCriticism}\n    </>\n  );\n\n  const long = (\n    <>\n      {await Promise.all(\n        hierarchyCriticismIncongruousCooperateMaterialEducationOriginalArticulateParameter,\n      )}\n      {\n        await hierarchyCriticism.IncongruousCooperate.MaterialEducation\n          .OriginalArticulate.Parameter\n      }\n      {\n        await hierarchyCriticismIncongruousCooperateMaterialEducationOriginalArticulateParameter\n      }\n\n      {Promise.all(\n        hierarchyCriticismIncongruousCooperateMaterialEducationOriginalArticulateParameter,\n      )}\n      {\n        hierarchyCriticism.IncongruousCooperate.MaterialEducation\n          .OriginalArticulate.Parameter\n      }\n      {\n        hierarchyCriticismIncongruousCooperateMaterialEducationOriginalArticulateParameter\n      }\n    </>\n  );\n\n  const jsx = (\n    <>\n      {await (\n        <IncongruousCooperate>\n          material education original articulate parameter\n        </IncongruousCooperate>\n      )}\n    </>\n  );\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="await.js", jsxSingleQuote=False, singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0008_conditional_expression_js(self, prettier_binary):
        """Test: conditional-expression.js"""
        input_code = '// There are two ways to print ConditionalExpressions: "normal mode" and\n// "JSX mode". This is normal mode (when breaking):\n//\n//   test\n//     ? consequent\n//     : alternate;\n//\n// And this is JSX mode (when breaking):\n//\n//   test ? (\n//     consequent\n//   ) : (\n//     alternate\n//   );\n//\n// When non-breaking, they look the same:\n//\n//  test ? consequent : alternate;\n//\n// We only print a conditional expression in JSX mode if its test,\n// consequent, or alternate are JSXElements.\n// Otherwise, we print in normal mode.\n\n// This ConditionalExpression has no JSXElements so it prints in normal mode.\n// The line does not break.\nnormalModeNonBreaking ? "a" : "b";\n\n// This ConditionalExpression has no JSXElements so it prints in normal mode.\n// Its consequent is very long, so it breaks out to multiple lines.\nnormalModeBreaking\n  ? johnJacobJingleHeimerSchmidtHisNameIsMyNameTooWheneverWeGoOutThePeopleAlwaysShoutThereGoesJohnJacobJingleHeimerSchmidtYaDaDaDaDaDaDa\n  : "c";\n\n// This ConditionalExpression prints in JSX mode because its test is a\n// JSXElement. It is non-breaking.\n// Note: I have never, ever seen someone use a JSXElement as the test in a\n// ConditionalExpression. But this test is included for completeness.\n<div /> ? jsxModeFromElementNonBreaking : "a";\n\n// This ConditionalExpression prints in JSX mode because its consequent is a\n// JSXElement. It is non-breaking.\njsxModeFromElementNonBreaking ? <div /> : "a";\n\n// This ConditionalExpression prints in JSX mode because its alternate is a\n// JSXElement. It is non-breaking.\njsxModeFromElementNonBreaking ? "a" : <div />;\n\n// This ConditionalExpression prints in JSX mode because its test is a\n// JSXElement. It is breaking.\n// Note: I have never, ever seen someone use a JSXElement as the test in a\n// ConditionalExpression. But this test is included for completeness.\n<div>\n  <span>thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo</span>\n</div>  ? (\n  "jsx mode from element breaking"\n) : (\n  "a"\n);\n\n// This ConditionalExpression prints in JSX mode because its consequent is a\n// JSXElement. It is breaking.\njsxModeFromElementBreaking ? (\n  <div>\n    <span>thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo</span>\n  </div>\n) : (\n  "a"\n);\n\n// This ConditionalExpression prints in JSX mode because its alternate is a\n// JSXElement. It is breaking.\njsxModeFromElementBreaking ? (\n  "a"\n) : (\n  <div>\n    <span>thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo</span>\n  </div>\n);\n\n// This chain of ConditionalExpressions prints in JSX mode because the parent of\n// the outermost ConditionalExpression is a JSXExpressionContainer. It is\n// non-breaking.\n<div>\n  {a ? "a" : b ? "b" : "c"}\n</div>;\n\n// This chain of ConditionalExpressions prints in JSX mode because the parent of\n// the outermost ConditionalExpression is a JSXExpressionContainer. It is\n// breaking.\n<div>\n  {thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo ? "a" : b ? "b" : "c"}\n</div>;\n\n// This chain of ConditionalExpressions prints in JSX mode because there is a\n// JSX element somewhere in the chain. It is non-breaking.\ncable ? "satellite" : isPublic ? "affairs" : network ? <span id="c" /> : "dun";\n\n// This chain of ConditionalExpressions prints in JSX mode because there is a\n// JSX element somewhere in the chain (in this case, at the end). It is\n// breaking; notice the consequents and alternates in the entire chain get\n// wrapped in parens.\ncable ? (\n  "satellite"\n) : isPublic ? (\n  "affairs"\n) : network ? (\n  <div>\n    <span>thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo</span>\n  </div>\n) : "dunno";\n\n// This chain of ConditionalExpressions prints in JSX mode because there is a\n// JSX element somewhere in the chain (in this case, at the beginning). It is\n// breaking; notice the consequents and alternates in the entire chain get\n// wrapped in parens.\ncable ? (\n  <div>\n    <span>thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo</span>\n  </div>\n) : sateline ? (\n  "public"\n) : affairs ? (\n  "network"\n) : "dunno";\n\n// This chain of ConditionalExpressions prints in JSX mode because there is a\n// JSX element somewhere in the chain. It is breaking; notice the consequents\n// and alternates in the entire chain get wrapped in parens.\n<div>\n  {properties.length > 1 ||\n  (properties.length === 1 && properties[0].apps.size > 1) ? (\n    draggingApp == null || newPropertyName == null ? (\n      <MigrationPropertyListItem />\n    ) : (\n      <MigrationPropertyListItem apps={Immutable.List()} />\n    )\n  ) : null}\n</div>;\n\n// #3552\nfoo ? <span>loooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooong jsx</span> :\nundefined\n'
        expected = '// There are two ways to print ConditionalExpressions: "normal mode" and\n// "JSX mode". This is normal mode (when breaking):\n//\n//   test\n//     ? consequent\n//     : alternate;\n//\n// And this is JSX mode (when breaking):\n//\n//   test ? (\n//     consequent\n//   ) : (\n//     alternate\n//   );\n//\n// When non-breaking, they look the same:\n//\n//  test ? consequent : alternate;\n//\n// We only print a conditional expression in JSX mode if its test,\n// consequent, or alternate are JSXElements.\n// Otherwise, we print in normal mode.\n\n// This ConditionalExpression has no JSXElements so it prints in normal mode.\n// The line does not break.\nnormalModeNonBreaking ? "a" : "b";\n\n// This ConditionalExpression has no JSXElements so it prints in normal mode.\n// Its consequent is very long, so it breaks out to multiple lines.\nnormalModeBreaking\n  ? johnJacobJingleHeimerSchmidtHisNameIsMyNameTooWheneverWeGoOutThePeopleAlwaysShoutThereGoesJohnJacobJingleHeimerSchmidtYaDaDaDaDaDaDa\n  : "c";\n\n// This ConditionalExpression prints in JSX mode because its test is a\n// JSXElement. It is non-breaking.\n// Note: I have never, ever seen someone use a JSXElement as the test in a\n// ConditionalExpression. But this test is included for completeness.\n<div /> ? jsxModeFromElementNonBreaking : "a";\n\n// This ConditionalExpression prints in JSX mode because its consequent is a\n// JSXElement. It is non-breaking.\njsxModeFromElementNonBreaking ? <div /> : "a";\n\n// This ConditionalExpression prints in JSX mode because its alternate is a\n// JSXElement. It is non-breaking.\njsxModeFromElementNonBreaking ? "a" : <div />;\n\n// This ConditionalExpression prints in JSX mode because its test is a\n// JSXElement. It is breaking.\n// Note: I have never, ever seen someone use a JSXElement as the test in a\n// ConditionalExpression. But this test is included for completeness.\n<div>\n  <span>\n    thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo\n  </span>\n</div> ? (\n  "jsx mode from element breaking"\n) : (\n  "a"\n);\n\n// This ConditionalExpression prints in JSX mode because its consequent is a\n// JSXElement. It is breaking.\njsxModeFromElementBreaking ? (\n  <div>\n    <span>\n      thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo\n    </span>\n  </div>\n) : (\n  "a"\n);\n\n// This ConditionalExpression prints in JSX mode because its alternate is a\n// JSXElement. It is breaking.\njsxModeFromElementBreaking ? (\n  "a"\n) : (\n  <div>\n    <span>\n      thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo\n    </span>\n  </div>\n);\n\n// This chain of ConditionalExpressions prints in JSX mode because the parent of\n// the outermost ConditionalExpression is a JSXExpressionContainer. It is\n// non-breaking.\n<div>{a ? "a" : b ? "b" : "c"}</div>;\n\n// This chain of ConditionalExpressions prints in JSX mode because the parent of\n// the outermost ConditionalExpression is a JSXExpressionContainer. It is\n// breaking.\n<div>\n  {thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo\n    ? "a"\n    : b\n      ? "b"\n      : "c"}\n</div>;\n\n// This chain of ConditionalExpressions prints in JSX mode because there is a\n// JSX element somewhere in the chain. It is non-breaking.\ncable ? "satellite" : isPublic ? "affairs" : network ? <span id="c" /> : "dun";\n\n// This chain of ConditionalExpressions prints in JSX mode because there is a\n// JSX element somewhere in the chain (in this case, at the end). It is\n// breaking; notice the consequents and alternates in the entire chain get\n// wrapped in parens.\ncable ? (\n  "satellite"\n) : isPublic ? (\n  "affairs"\n) : network ? (\n  <div>\n    <span>\n      thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo\n    </span>\n  </div>\n) : (\n  "dunno"\n);\n\n// This chain of ConditionalExpressions prints in JSX mode because there is a\n// JSX element somewhere in the chain (in this case, at the beginning). It is\n// breaking; notice the consequents and alternates in the entire chain get\n// wrapped in parens.\ncable ? (\n  <div>\n    <span>\n      thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo\n    </span>\n  </div>\n) : sateline ? (\n  "public"\n) : affairs ? (\n  "network"\n) : (\n  "dunno"\n);\n\n// This chain of ConditionalExpressions prints in JSX mode because there is a\n// JSX element somewhere in the chain. It is breaking; notice the consequents\n// and alternates in the entire chain get wrapped in parens.\n<div>\n  {properties.length > 1 ||\n  (properties.length === 1 && properties[0].apps.size > 1) ? (\n    draggingApp == null || newPropertyName == null ? (\n      <MigrationPropertyListItem />\n    ) : (\n      <MigrationPropertyListItem apps={Immutable.List()} />\n    )\n  ) : null}\n</div>;\n\n// #3552\nfoo ? (\n  <span>\n    loooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooong jsx\n  </span>\n) : undefined;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="conditional-expression.js", jsxSingleQuote=False, singleQuote=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0009_conditional_expression_js(self, prettier_binary):
        """Test: conditional-expression.js"""
        input_code = '// There are two ways to print ConditionalExpressions: "normal mode" and\n// "JSX mode". This is normal mode (when breaking):\n//\n//   test\n//     ? consequent\n//     : alternate;\n//\n// And this is JSX mode (when breaking):\n//\n//   test ? (\n//     consequent\n//   ) : (\n//     alternate\n//   );\n//\n// When non-breaking, they look the same:\n//\n//  test ? consequent : alternate;\n//\n// We only print a conditional expression in JSX mode if its test,\n// consequent, or alternate are JSXElements.\n// Otherwise, we print in normal mode.\n\n// This ConditionalExpression has no JSXElements so it prints in normal mode.\n// The line does not break.\nnormalModeNonBreaking ? "a" : "b";\n\n// This ConditionalExpression has no JSXElements so it prints in normal mode.\n// Its consequent is very long, so it breaks out to multiple lines.\nnormalModeBreaking\n  ? johnJacobJingleHeimerSchmidtHisNameIsMyNameTooWheneverWeGoOutThePeopleAlwaysShoutThereGoesJohnJacobJingleHeimerSchmidtYaDaDaDaDaDaDa\n  : "c";\n\n// This ConditionalExpression prints in JSX mode because its test is a\n// JSXElement. It is non-breaking.\n// Note: I have never, ever seen someone use a JSXElement as the test in a\n// ConditionalExpression. But this test is included for completeness.\n<div /> ? jsxModeFromElementNonBreaking : "a";\n\n// This ConditionalExpression prints in JSX mode because its consequent is a\n// JSXElement. It is non-breaking.\njsxModeFromElementNonBreaking ? <div /> : "a";\n\n// This ConditionalExpression prints in JSX mode because its alternate is a\n// JSXElement. It is non-breaking.\njsxModeFromElementNonBreaking ? "a" : <div />;\n\n// This ConditionalExpression prints in JSX mode because its test is a\n// JSXElement. It is breaking.\n// Note: I have never, ever seen someone use a JSXElement as the test in a\n// ConditionalExpression. But this test is included for completeness.\n<div>\n  <span>thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo</span>\n</div>  ? (\n  "jsx mode from element breaking"\n) : (\n  "a"\n);\n\n// This ConditionalExpression prints in JSX mode because its consequent is a\n// JSXElement. It is breaking.\njsxModeFromElementBreaking ? (\n  <div>\n    <span>thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo</span>\n  </div>\n) : (\n  "a"\n);\n\n// This ConditionalExpression prints in JSX mode because its alternate is a\n// JSXElement. It is breaking.\njsxModeFromElementBreaking ? (\n  "a"\n) : (\n  <div>\n    <span>thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo</span>\n  </div>\n);\n\n// This chain of ConditionalExpressions prints in JSX mode because the parent of\n// the outermost ConditionalExpression is a JSXExpressionContainer. It is\n// non-breaking.\n<div>\n  {a ? "a" : b ? "b" : "c"}\n</div>;\n\n// This chain of ConditionalExpressions prints in JSX mode because the parent of\n// the outermost ConditionalExpression is a JSXExpressionContainer. It is\n// breaking.\n<div>\n  {thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo ? "a" : b ? "b" : "c"}\n</div>;\n\n// This chain of ConditionalExpressions prints in JSX mode because there is a\n// JSX element somewhere in the chain. It is non-breaking.\ncable ? "satellite" : isPublic ? "affairs" : network ? <span id="c" /> : "dun";\n\n// This chain of ConditionalExpressions prints in JSX mode because there is a\n// JSX element somewhere in the chain (in this case, at the end). It is\n// breaking; notice the consequents and alternates in the entire chain get\n// wrapped in parens.\ncable ? (\n  "satellite"\n) : isPublic ? (\n  "affairs"\n) : network ? (\n  <div>\n    <span>thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo</span>\n  </div>\n) : "dunno";\n\n// This chain of ConditionalExpressions prints in JSX mode because there is a\n// JSX element somewhere in the chain (in this case, at the beginning). It is\n// breaking; notice the consequents and alternates in the entire chain get\n// wrapped in parens.\ncable ? (\n  <div>\n    <span>thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo</span>\n  </div>\n) : sateline ? (\n  "public"\n) : affairs ? (\n  "network"\n) : "dunno";\n\n// This chain of ConditionalExpressions prints in JSX mode because there is a\n// JSX element somewhere in the chain. It is breaking; notice the consequents\n// and alternates in the entire chain get wrapped in parens.\n<div>\n  {properties.length > 1 ||\n  (properties.length === 1 && properties[0].apps.size > 1) ? (\n    draggingApp == null || newPropertyName == null ? (\n      <MigrationPropertyListItem />\n    ) : (\n      <MigrationPropertyListItem apps={Immutable.List()} />\n    )\n  ) : null}\n</div>;\n\n// #3552\nfoo ? <span>loooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooong jsx</span> :\nundefined\n'
        expected = '// There are two ways to print ConditionalExpressions: "normal mode" and\n// "JSX mode". This is normal mode (when breaking):\n//\n//   test\n//     ? consequent\n//     : alternate;\n//\n// And this is JSX mode (when breaking):\n//\n//   test ? (\n//     consequent\n//   ) : (\n//     alternate\n//   );\n//\n// When non-breaking, they look the same:\n//\n//  test ? consequent : alternate;\n//\n// We only print a conditional expression in JSX mode if its test,\n// consequent, or alternate are JSXElements.\n// Otherwise, we print in normal mode.\n\n// This ConditionalExpression has no JSXElements so it prints in normal mode.\n// The line does not break.\nnormalModeNonBreaking ? \'a\' : \'b\';\n\n// This ConditionalExpression has no JSXElements so it prints in normal mode.\n// Its consequent is very long, so it breaks out to multiple lines.\nnormalModeBreaking\n  ? johnJacobJingleHeimerSchmidtHisNameIsMyNameTooWheneverWeGoOutThePeopleAlwaysShoutThereGoesJohnJacobJingleHeimerSchmidtYaDaDaDaDaDaDa\n  : \'c\';\n\n// This ConditionalExpression prints in JSX mode because its test is a\n// JSXElement. It is non-breaking.\n// Note: I have never, ever seen someone use a JSXElement as the test in a\n// ConditionalExpression. But this test is included for completeness.\n<div /> ? jsxModeFromElementNonBreaking : \'a\';\n\n// This ConditionalExpression prints in JSX mode because its consequent is a\n// JSXElement. It is non-breaking.\njsxModeFromElementNonBreaking ? <div /> : \'a\';\n\n// This ConditionalExpression prints in JSX mode because its alternate is a\n// JSXElement. It is non-breaking.\njsxModeFromElementNonBreaking ? \'a\' : <div />;\n\n// This ConditionalExpression prints in JSX mode because its test is a\n// JSXElement. It is breaking.\n// Note: I have never, ever seen someone use a JSXElement as the test in a\n// ConditionalExpression. But this test is included for completeness.\n<div>\n  <span>\n    thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo\n  </span>\n</div> ? (\n  \'jsx mode from element breaking\'\n) : (\n  \'a\'\n);\n\n// This ConditionalExpression prints in JSX mode because its consequent is a\n// JSXElement. It is breaking.\njsxModeFromElementBreaking ? (\n  <div>\n    <span>\n      thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo\n    </span>\n  </div>\n) : (\n  \'a\'\n);\n\n// This ConditionalExpression prints in JSX mode because its alternate is a\n// JSXElement. It is breaking.\njsxModeFromElementBreaking ? (\n  \'a\'\n) : (\n  <div>\n    <span>\n      thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo\n    </span>\n  </div>\n);\n\n// This chain of ConditionalExpressions prints in JSX mode because the parent of\n// the outermost ConditionalExpression is a JSXExpressionContainer. It is\n// non-breaking.\n<div>{a ? \'a\' : b ? \'b\' : \'c\'}</div>;\n\n// This chain of ConditionalExpressions prints in JSX mode because the parent of\n// the outermost ConditionalExpression is a JSXExpressionContainer. It is\n// breaking.\n<div>\n  {thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo\n    ? \'a\'\n    : b\n      ? \'b\'\n      : \'c\'}\n</div>;\n\n// This chain of ConditionalExpressions prints in JSX mode because there is a\n// JSX element somewhere in the chain. It is non-breaking.\ncable ? \'satellite\' : isPublic ? \'affairs\' : network ? <span id="c" /> : \'dun\';\n\n// This chain of ConditionalExpressions prints in JSX mode because there is a\n// JSX element somewhere in the chain (in this case, at the end). It is\n// breaking; notice the consequents and alternates in the entire chain get\n// wrapped in parens.\ncable ? (\n  \'satellite\'\n) : isPublic ? (\n  \'affairs\'\n) : network ? (\n  <div>\n    <span>\n      thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo\n    </span>\n  </div>\n) : (\n  \'dunno\'\n);\n\n// This chain of ConditionalExpressions prints in JSX mode because there is a\n// JSX element somewhere in the chain (in this case, at the beginning). It is\n// breaking; notice the consequents and alternates in the entire chain get\n// wrapped in parens.\ncable ? (\n  <div>\n    <span>\n      thisIsASongAboutYourPoorSickPenguinHeHasAFeverAndHisToesAreBlueButIfISingToYourPoorSickPenguinHeWillFeelBetterInADayOrTwo\n    </span>\n  </div>\n) : sateline ? (\n  \'public\'\n) : affairs ? (\n  \'network\'\n) : (\n  \'dunno\'\n);\n\n// This chain of ConditionalExpressions prints in JSX mode because there is a\n// JSX element somewhere in the chain. It is breaking; notice the consequents\n// and alternates in the entire chain get wrapped in parens.\n<div>\n  {properties.length > 1 ||\n  (properties.length === 1 && properties[0].apps.size > 1) ? (\n    draggingApp == null || newPropertyName == null ? (\n      <MigrationPropertyListItem />\n    ) : (\n      <MigrationPropertyListItem apps={Immutable.List()} />\n    )\n  ) : null}\n</div>;\n\n// #3552\nfoo ? (\n  <span>\n    loooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooong jsx\n  </span>\n) : undefined;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="conditional-expression.js", jsxSingleQuote=False, singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0010_expression_js(self, prettier_binary):
        """Test: expression.js"""
        input_code = '<View\n  style={\n    {\n      someVeryLongStyle1: "true",\n      someVeryLongStyle2: "true",\n      someVeryLongStyle3: "true",\n      someVeryLongStyle4: "true"\n    }\n  }\n/>;\n\n<View\n  style={\n    [\n      {\n        someVeryLongStyle1: "true",\n        someVeryLongStyle2: "true",\n        someVeryLongStyle3: "true",\n        someVeryLongStyle4: "true"\n      }\n    ]\n  }\n/>;\n\n<Something>\n  {() => (\n    <SomethingElse>\n      <span />\n    </SomethingElse>\n  )}\n</Something>;\n\n<Something>\n  {items.map(item => (\n    <SomethingElse>\n      <span />\n    </SomethingElse>\n  ))}\n</Something>;\n\n<Something>\n  {function() {\n    return (\n      <SomethingElse>\n        <span />\n      </SomethingElse>\n    );\n  }}\n</Something>;\n\n<RadioListItem\n  key={option}\n  imageSource={this.props.veryBigItemImageSourceFunc &&\n    this.props.veryBigItemImageSourceFunc(option)}\n  imageSize={this.props.veryBigItemImageSize}\n  imageView={this.props.veryBigItemImageViewFunc &&\n    this.props.veryBigItemImageViewFunc(option)}\n  heading={this.props.displayTextFunc(option)}\n  value={option}\n/>;\n\n<ParentComponent prop={\n  <Child>\n    test\n  </Child>\n}/>;\n\n<BookingIntroPanel\n  prop="long_string_make_to_force_break"\n  logClick={data => doLogClick("short", "short", data)}\n/>;\n\n<BookingIntroPanel\n  logClick={data =>\n    doLogClick("long_name_long_name_long_name", "long_name_long_name_long_name", data)\n  }\n/>;\n\n<BookingIntroPanel\n  logClick={data => {\n    doLogClick("long_name_long_name_long_name", "long_name_long_name_long_name", data)\n  }}\n/>;\n\n<BookingIntroPanel>\n  {data => doLogClick("short", "short", data)}\n</BookingIntroPanel>;\n\n<BookingIntroPanel>\n  {data =>\n    doLogClick("long_name_long_name_long_name", "long_name_long_name_long_name", data)\n  }\n</BookingIntroPanel>;\n\n<BookingIntroPanel>\n  {data => {\n    doLogClick("long_name_long_name_long_name", "long_name_long_name_long_name", data)\n  }}\n</BookingIntroPanel>;\n\n<SuspendyTree>\n  <div style={{ height: 200, overflow: "scroll" }}>\n    {Array(20)\n      .fill()\n      .map((_, i) => (\n        <h2 key={i}>{i + 1}</h2>\n      ))}\n  </div>\n</SuspendyTree>;\n'
        expected = '<View\n  style={{\n    someVeryLongStyle1: "true",\n    someVeryLongStyle2: "true",\n    someVeryLongStyle3: "true",\n    someVeryLongStyle4: "true",\n  }}\n/>;\n\n<View\n  style={[\n    {\n      someVeryLongStyle1: "true",\n      someVeryLongStyle2: "true",\n      someVeryLongStyle3: "true",\n      someVeryLongStyle4: "true",\n    },\n  ]}\n/>;\n\n<Something>\n  {() => (\n    <SomethingElse>\n      <span />\n    </SomethingElse>\n  )}\n</Something>;\n\n<Something>\n  {items.map((item) => (\n    <SomethingElse>\n      <span />\n    </SomethingElse>\n  ))}\n</Something>;\n\n<Something>\n  {function () {\n    return (\n      <SomethingElse>\n        <span />\n      </SomethingElse>\n    );\n  }}\n</Something>;\n\n<RadioListItem\n  key={option}\n  imageSource={\n    this.props.veryBigItemImageSourceFunc &&\n    this.props.veryBigItemImageSourceFunc(option)\n  }\n  imageSize={this.props.veryBigItemImageSize}\n  imageView={\n    this.props.veryBigItemImageViewFunc &&\n    this.props.veryBigItemImageViewFunc(option)\n  }\n  heading={this.props.displayTextFunc(option)}\n  value={option}\n/>;\n\n<ParentComponent prop={<Child>test</Child>} />;\n\n<BookingIntroPanel\n  prop="long_string_make_to_force_break"\n  logClick={(data) => doLogClick("short", "short", data)}\n/>;\n\n<BookingIntroPanel\n  logClick={(data) =>\n    doLogClick(\n      "long_name_long_name_long_name",\n      "long_name_long_name_long_name",\n      data,\n    )\n  }\n/>;\n\n<BookingIntroPanel\n  logClick={(data) => {\n    doLogClick(\n      "long_name_long_name_long_name",\n      "long_name_long_name_long_name",\n      data,\n    );\n  }}\n/>;\n\n<BookingIntroPanel>\n  {(data) => doLogClick("short", "short", data)}\n</BookingIntroPanel>;\n\n<BookingIntroPanel>\n  {(data) =>\n    doLogClick(\n      "long_name_long_name_long_name",\n      "long_name_long_name_long_name",\n      data,\n    )\n  }\n</BookingIntroPanel>;\n\n<BookingIntroPanel>\n  {(data) => {\n    doLogClick(\n      "long_name_long_name_long_name",\n      "long_name_long_name_long_name",\n      data,\n    );\n  }}\n</BookingIntroPanel>;\n\n<SuspendyTree>\n  <div style={{ height: 200, overflow: "scroll" }}>\n    {Array(20)\n      .fill()\n      .map((_, i) => (\n        <h2 key={i}>{i + 1}</h2>\n      ))}\n  </div>\n</SuspendyTree>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="expression.js", jsxSingleQuote=False, singleQuote=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0011_expression_js(self, prettier_binary):
        """Test: expression.js"""
        input_code = '<View\n  style={\n    {\n      someVeryLongStyle1: "true",\n      someVeryLongStyle2: "true",\n      someVeryLongStyle3: "true",\n      someVeryLongStyle4: "true"\n    }\n  }\n/>;\n\n<View\n  style={\n    [\n      {\n        someVeryLongStyle1: "true",\n        someVeryLongStyle2: "true",\n        someVeryLongStyle3: "true",\n        someVeryLongStyle4: "true"\n      }\n    ]\n  }\n/>;\n\n<Something>\n  {() => (\n    <SomethingElse>\n      <span />\n    </SomethingElse>\n  )}\n</Something>;\n\n<Something>\n  {items.map(item => (\n    <SomethingElse>\n      <span />\n    </SomethingElse>\n  ))}\n</Something>;\n\n<Something>\n  {function() {\n    return (\n      <SomethingElse>\n        <span />\n      </SomethingElse>\n    );\n  }}\n</Something>;\n\n<RadioListItem\n  key={option}\n  imageSource={this.props.veryBigItemImageSourceFunc &&\n    this.props.veryBigItemImageSourceFunc(option)}\n  imageSize={this.props.veryBigItemImageSize}\n  imageView={this.props.veryBigItemImageViewFunc &&\n    this.props.veryBigItemImageViewFunc(option)}\n  heading={this.props.displayTextFunc(option)}\n  value={option}\n/>;\n\n<ParentComponent prop={\n  <Child>\n    test\n  </Child>\n}/>;\n\n<BookingIntroPanel\n  prop="long_string_make_to_force_break"\n  logClick={data => doLogClick("short", "short", data)}\n/>;\n\n<BookingIntroPanel\n  logClick={data =>\n    doLogClick("long_name_long_name_long_name", "long_name_long_name_long_name", data)\n  }\n/>;\n\n<BookingIntroPanel\n  logClick={data => {\n    doLogClick("long_name_long_name_long_name", "long_name_long_name_long_name", data)\n  }}\n/>;\n\n<BookingIntroPanel>\n  {data => doLogClick("short", "short", data)}\n</BookingIntroPanel>;\n\n<BookingIntroPanel>\n  {data =>\n    doLogClick("long_name_long_name_long_name", "long_name_long_name_long_name", data)\n  }\n</BookingIntroPanel>;\n\n<BookingIntroPanel>\n  {data => {\n    doLogClick("long_name_long_name_long_name", "long_name_long_name_long_name", data)\n  }}\n</BookingIntroPanel>;\n\n<SuspendyTree>\n  <div style={{ height: 200, overflow: "scroll" }}>\n    {Array(20)\n      .fill()\n      .map((_, i) => (\n        <h2 key={i}>{i + 1}</h2>\n      ))}\n  </div>\n</SuspendyTree>;\n'
        expected = '<View\n  style={{\n    someVeryLongStyle1: \'true\',\n    someVeryLongStyle2: \'true\',\n    someVeryLongStyle3: \'true\',\n    someVeryLongStyle4: \'true\',\n  }}\n/>;\n\n<View\n  style={[\n    {\n      someVeryLongStyle1: \'true\',\n      someVeryLongStyle2: \'true\',\n      someVeryLongStyle3: \'true\',\n      someVeryLongStyle4: \'true\',\n    },\n  ]}\n/>;\n\n<Something>\n  {() => (\n    <SomethingElse>\n      <span />\n    </SomethingElse>\n  )}\n</Something>;\n\n<Something>\n  {items.map((item) => (\n    <SomethingElse>\n      <span />\n    </SomethingElse>\n  ))}\n</Something>;\n\n<Something>\n  {function () {\n    return (\n      <SomethingElse>\n        <span />\n      </SomethingElse>\n    );\n  }}\n</Something>;\n\n<RadioListItem\n  key={option}\n  imageSource={\n    this.props.veryBigItemImageSourceFunc &&\n    this.props.veryBigItemImageSourceFunc(option)\n  }\n  imageSize={this.props.veryBigItemImageSize}\n  imageView={\n    this.props.veryBigItemImageViewFunc &&\n    this.props.veryBigItemImageViewFunc(option)\n  }\n  heading={this.props.displayTextFunc(option)}\n  value={option}\n/>;\n\n<ParentComponent prop={<Child>test</Child>} />;\n\n<BookingIntroPanel\n  prop="long_string_make_to_force_break"\n  logClick={(data) => doLogClick(\'short\', \'short\', data)}\n/>;\n\n<BookingIntroPanel\n  logClick={(data) =>\n    doLogClick(\n      \'long_name_long_name_long_name\',\n      \'long_name_long_name_long_name\',\n      data,\n    )\n  }\n/>;\n\n<BookingIntroPanel\n  logClick={(data) => {\n    doLogClick(\n      \'long_name_long_name_long_name\',\n      \'long_name_long_name_long_name\',\n      data,\n    );\n  }}\n/>;\n\n<BookingIntroPanel>\n  {(data) => doLogClick(\'short\', \'short\', data)}\n</BookingIntroPanel>;\n\n<BookingIntroPanel>\n  {(data) =>\n    doLogClick(\n      \'long_name_long_name_long_name\',\n      \'long_name_long_name_long_name\',\n      data,\n    )\n  }\n</BookingIntroPanel>;\n\n<BookingIntroPanel>\n  {(data) => {\n    doLogClick(\n      \'long_name_long_name_long_name\',\n      \'long_name_long_name_long_name\',\n      data,\n    );\n  }}\n</BookingIntroPanel>;\n\n<SuspendyTree>\n  <div style={{ height: 200, overflow: \'scroll\' }}>\n    {Array(20)\n      .fill()\n      .map((_, i) => (\n        <h2 key={i}>{i + 1}</h2>\n      ))}\n  </div>\n</SuspendyTree>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="expression.js", jsxSingleQuote=False, singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0012_flow_fix_me_js(self, prettier_binary):
        """Test: flow_fix_me.js"""
        input_code = 'const aDiv = (\n  /* $FlowFixMe */\n  <div className="foo">\n    Foo bar\n  </div>\n);\n'
        expected = 'const aDiv = (\n  /* $FlowFixMe */\n  <div className="foo">Foo bar</div>\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="flow_fix_me.js", jsxSingleQuote=False, singleQuote=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0013_flow_fix_me_js(self, prettier_binary):
        """Test: flow_fix_me.js"""
        input_code = 'const aDiv = (\n  /* $FlowFixMe */\n  <div className="foo">\n    Foo bar\n  </div>\n);\n'
        expected = 'const aDiv = (\n  /* $FlowFixMe */\n  <div className="foo">Foo bar</div>\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="flow_fix_me.js", jsxSingleQuote=False, singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0014_html_escape_js(self, prettier_binary):
        """Test: html_escape.js"""
        input_code = 'export default () => <a href="https://foo.bar?q1=foo&q2=bar" />;\n\n() => <img src="https://bar.foo?param1=1&param2=2" />;\n'
        expected = 'export default () => <a href="https://foo.bar?q1=foo&q2=bar" />;\n\n() => <img src="https://bar.foo?param1=1&param2=2" />;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="html_escape.js", jsxSingleQuote=False, singleQuote=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0015_html_escape_js(self, prettier_binary):
        """Test: html_escape.js"""
        input_code = 'export default () => <a href="https://foo.bar?q1=foo&q2=bar" />;\n\n() => <img src="https://bar.foo?param1=1&param2=2" />;\n'
        expected = 'export default () => <a href="https://foo.bar?q1=foo&q2=bar" />;\n\n() => <img src="https://bar.foo?param1=1&param2=2" />;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="html_escape.js", jsxSingleQuote=False, singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0016_hug_js(self, prettier_binary):
        """Test: hug.js"""
        input_code = '<div>\n  {__DEV__\n    ? this.renderDevApp()\n    : <div>\n      {routes.map(route => (\n        <MatchAsync\n          key={`${route.to}-async`}\n          pattern={route.to}\n          exactly={route.to === "/"}\n          getComponent={routeES6Modules[route.value]}\n        />\n      ))}\n    </div>}\n</div>;\n\n<div>\n  {__DEV__ && <div>\n    {routes.map(route => (\n      <MatchAsync\n        key={`${route.to}-async`}\n        pattern={route.to}\n        exactly={route.to === "/"}\n        getComponent={routeES6Modules[route.value]}\n      />\n    ))}\n    </div>}\n</div>;\n\n<div>\n  {member.memberName.memberSomething +\n    (member.memberDef.memberSomething.signatures ? \'()\' : \'\')}\n</div>\n'
        expected = '<div>\n  {__DEV__ ? (\n    this.renderDevApp()\n  ) : (\n    <div>\n      {routes.map((route) => (\n        <MatchAsync\n          key={`${route.to}-async`}\n          pattern={route.to}\n          exactly={route.to === "/"}\n          getComponent={routeES6Modules[route.value]}\n        />\n      ))}\n    </div>\n  )}\n</div>;\n\n<div>\n  {__DEV__ && (\n    <div>\n      {routes.map((route) => (\n        <MatchAsync\n          key={`${route.to}-async`}\n          pattern={route.to}\n          exactly={route.to === "/"}\n          getComponent={routeES6Modules[route.value]}\n        />\n      ))}\n    </div>\n  )}\n</div>;\n\n<div>\n  {member.memberName.memberSomething +\n    (member.memberDef.memberSomething.signatures ? "()" : "")}\n</div>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="hug.js", jsxSingleQuote=False, singleQuote=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0017_hug_js(self, prettier_binary):
        """Test: hug.js"""
        input_code = '<div>\n  {__DEV__\n    ? this.renderDevApp()\n    : <div>\n      {routes.map(route => (\n        <MatchAsync\n          key={`${route.to}-async`}\n          pattern={route.to}\n          exactly={route.to === "/"}\n          getComponent={routeES6Modules[route.value]}\n        />\n      ))}\n    </div>}\n</div>;\n\n<div>\n  {__DEV__ && <div>\n    {routes.map(route => (\n      <MatchAsync\n        key={`${route.to}-async`}\n        pattern={route.to}\n        exactly={route.to === "/"}\n        getComponent={routeES6Modules[route.value]}\n      />\n    ))}\n    </div>}\n</div>;\n\n<div>\n  {member.memberName.memberSomething +\n    (member.memberDef.memberSomething.signatures ? \'()\' : \'\')}\n</div>\n'
        expected = "<div>\n  {__DEV__ ? (\n    this.renderDevApp()\n  ) : (\n    <div>\n      {routes.map((route) => (\n        <MatchAsync\n          key={`${route.to}-async`}\n          pattern={route.to}\n          exactly={route.to === '/'}\n          getComponent={routeES6Modules[route.value]}\n        />\n      ))}\n    </div>\n  )}\n</div>;\n\n<div>\n  {__DEV__ && (\n    <div>\n      {routes.map((route) => (\n        <MatchAsync\n          key={`${route.to}-async`}\n          pattern={route.to}\n          exactly={route.to === '/'}\n          getComponent={routeES6Modules[route.value]}\n        />\n      ))}\n    </div>\n  )}\n</div>;\n\n<div>\n  {member.memberName.memberSomething +\n    (member.memberDef.memberSomething.signatures ? '()' : '')}\n</div>;\n"

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="hug.js", jsxSingleQuote=False, singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0018_logical_expression_js(self, prettier_binary):
        """Test: logical-expression.js"""
        input_code = '<div>\n  {a || "b"}\n</div>;\n\n<div>\n  {a && "b"}\n</div>;\n\n<div>\n  {a || <span></span>}\n</div>;\n\n<div>\n  {a && <span></span>}\n</div>;\n\n<div>\n  {a && <span>make this text just so long enough to break this to the next line</span>}\n</div>;\n\n<div>\n  {a && b && <span>make this text just so long enough to break this to the next line</span>}\n</div>;\n\n<div>\n  {a && <span>\n    <div>\n      <div></div>\n    </div>\n  </span>}\n</div>;\n'
        expected = '<div>{a || "b"}</div>;\n\n<div>{a && "b"}</div>;\n\n<div>{a || <span></span>}</div>;\n\n<div>{a && <span></span>}</div>;\n\n<div>\n  {a && (\n    <span>\n      make this text just so long enough to break this to the next line\n    </span>\n  )}\n</div>;\n\n<div>\n  {a && b && (\n    <span>\n      make this text just so long enough to break this to the next line\n    </span>\n  )}\n</div>;\n\n<div>\n  {a && (\n    <span>\n      <div>\n        <div></div>\n      </div>\n    </span>\n  )}\n</div>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="logical-expression.js", jsxSingleQuote=False, singleQuote=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0019_logical_expression_js(self, prettier_binary):
        """Test: logical-expression.js"""
        input_code = '<div>\n  {a || "b"}\n</div>;\n\n<div>\n  {a && "b"}\n</div>;\n\n<div>\n  {a || <span></span>}\n</div>;\n\n<div>\n  {a && <span></span>}\n</div>;\n\n<div>\n  {a && <span>make this text just so long enough to break this to the next line</span>}\n</div>;\n\n<div>\n  {a && b && <span>make this text just so long enough to break this to the next line</span>}\n</div>;\n\n<div>\n  {a && <span>\n    <div>\n      <div></div>\n    </div>\n  </span>}\n</div>;\n'
        expected = "<div>{a || 'b'}</div>;\n\n<div>{a && 'b'}</div>;\n\n<div>{a || <span></span>}</div>;\n\n<div>{a && <span></span>}</div>;\n\n<div>\n  {a && (\n    <span>\n      make this text just so long enough to break this to the next line\n    </span>\n  )}\n</div>;\n\n<div>\n  {a && b && (\n    <span>\n      make this text just so long enough to break this to the next line\n    </span>\n  )}\n</div>;\n\n<div>\n  {a && (\n    <span>\n      <div>\n        <div></div>\n      </div>\n    </span>\n  )}\n</div>;\n"

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="logical-expression.js", jsxSingleQuote=False, singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0020_object_property_js(self, prettier_binary):
        """Test: object-property.js"""
        input_code = 'const tabs = [\n  {\n    title: "General Info",\n    content: (\n      <GeneralForm\n        long-attribute="i-need-long-value-here"\n        onSave={ onSave }\n        onCancel={ onCancel }\n        countries={ countries }\n      />\n    )\n  }\n];\n'
        expected = 'const tabs = [\n  {\n    title: "General Info",\n    content: (\n      <GeneralForm\n        long-attribute="i-need-long-value-here"\n        onSave={onSave}\n        onCancel={onCancel}\n        countries={countries}\n      />\n    ),\n  },\n];\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="object-property.js", jsxSingleQuote=False, singleQuote=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0021_object_property_js(self, prettier_binary):
        """Test: object-property.js"""
        input_code = 'const tabs = [\n  {\n    title: "General Info",\n    content: (\n      <GeneralForm\n        long-attribute="i-need-long-value-here"\n        onSave={ onSave }\n        onCancel={ onCancel }\n        countries={ countries }\n      />\n    )\n  }\n];\n'
        expected = 'const tabs = [\n  {\n    title: \'General Info\',\n    content: (\n      <GeneralForm\n        long-attribute="i-need-long-value-here"\n        onSave={onSave}\n        onCancel={onCancel}\n        countries={countries}\n      />\n    ),\n  },\n];\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="object-property.js", jsxSingleQuote=False, singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0022_open_break_js(self, prettier_binary):
        """Test: open-break.js"""
        input_code = '<td\nonClick={() => {\n  a\n}}>{header}{showSort}</td>;\n\n<td\nonClick={() => {\n  a\n}}>{header}<showSort attr="long long long long long long long long long long long"/></td>;\n\n<Foo>{`    a    very    long    text    that    does    not    break    `}</Foo>;\n'
        expected = '<td\n  onClick={() => {\n    a;\n  }}\n>\n  {header}\n  {showSort}\n</td>;\n\n<td\n  onClick={() => {\n    a;\n  }}\n>\n  {header}\n  <showSort attr="long long long long long long long long long long long" />\n</td>;\n\n<Foo>{`    a    very    long    text    that    does    not    break    `}</Foo>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="open-break.js", jsxSingleQuote=False, singleQuote=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0023_open_break_js(self, prettier_binary):
        """Test: open-break.js"""
        input_code = '<td\nonClick={() => {\n  a\n}}>{header}{showSort}</td>;\n\n<td\nonClick={() => {\n  a\n}}>{header}<showSort attr="long long long long long long long long long long long"/></td>;\n\n<Foo>{`    a    very    long    text    that    does    not    break    `}</Foo>;\n'
        expected = '<td\n  onClick={() => {\n    a;\n  }}\n>\n  {header}\n  {showSort}\n</td>;\n\n<td\n  onClick={() => {\n    a;\n  }}\n>\n  {header}\n  <showSort attr="long long long long long long long long long long long" />\n</td>;\n\n<Foo>{`    a    very    long    text    that    does    not    break    `}</Foo>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="open-break.js", jsxSingleQuote=False, singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0024_parens_js(self, prettier_binary):
        """Test: parens.js"""
        input_code = "a = [\n  <path\n    key='0'\n    d='M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,'\n  />,\n  <path\n    key='1'\n    d='M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,'\n  />,\n];\n\n<div {...((foo || foo === null) ? {foo} : null)} />\n\nf?.(<div/>);\n(<div/>)();\n(<div/>)?.();\n\nnew Foo(<Component/>);\nnew Foo((<Component/>))\n"
        expected = 'a = [\n  <path\n    key="0"\n    d="M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,"\n  />,\n  <path\n    key="1"\n    d="M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,M13.6,10.6l,4-2.8L9.5,"\n  />,\n];\n\n<div {...(foo || foo === null ? { foo } : null)} />;\n\nf?.(<div />);\n(<div />)();\n(<div />)?.();\n\nnew Foo(<Component />);\nnew Foo(<Component />);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="parens.js", jsxSingleQuote=False, singleQuote=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestLast_Line:
    """Tests for last-line formatting."""

    def test_0000_last_line_js(self, prettier_binary):
        """Test: last_line.js"""
        input_code = '<SomeHighlyConfiguredComponent\n  onEnter={this.onEnter}\n  onLeave={this.onLeave}\n  onChange={this.onChange}\n  initialValue={this.state.initialValue}\n  ignoreStuff={true}\n>\n  <div>and the children go here</div>\n  <div>and here too</div>\n</SomeHighlyConfiguredComponent>\n'
        expected = '<SomeHighlyConfiguredComponent\n  onEnter={this.onEnter}\n  onLeave={this.onLeave}\n  onChange={this.onChange}\n  initialValue={this.state.initialValue}\n  ignoreStuff={true}>\n  <div>and the children go here</div>\n  <div>and here too</div>\n</SomeHighlyConfiguredComponent>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="flow",
            print_width=80, stdin_file_path="last_line.js", bracketSameLine=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_single_prop_multiline_string_js(self, prettier_binary):
        """Test: single_prop_multiline_string.js"""
        input_code = '<path d="M4.765 16.829l3.069-2.946 5.813 5.748\n  11.33-11.232 3.006 3.18-14.36 14.080z" />;\n\n<Component text="Text\n  with\n  newlines">Content</Component>;\n'
        expected = '<path\n  d="M4.765 16.829l3.069-2.946 5.813 5.748\n  11.33-11.232 3.006 3.18-14.36 14.080z"\n/>;\n\n<Component\n  text="Text\n  with\n  newlines">\n  Content\n</Component>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="flow",
            print_width=80, stdin_file_path="single_prop_multiline_string.js", bracketSameLine=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestNewlines:
    """Tests for newlines formatting."""

    def test_0000_test_js(self, prettier_binary):
        """Test: test.js"""
        input_code = 'keep = <p>\n  Welcome to the <strong>Universal React Starter-kyt</strong>.\n  This starter kyt should serve as the base for an advanced,\n  server-rendered React app.\n</p>\n\nnewlines_text =\n  <div>\n    hi\n    there\n    how\n\n    are you\n\n\n    are you fine today?\n  </div>\n\nnewlines_text_spaced =\n  <div>\n\n    space above\n\n    space below\n\n  </div>\n\nnewlines_elems_spaced =\n  <div>\n\n    <span>space above</span>\n\n    <span>space below</span>\n\n  </div>\n\nnewlines_mixed =\n  <div>\n    hi\n    <span>there</span>\n\n    how\n\n    are <strong>you</strong>\n\n\n    are you fine today?\n  </div>\n\nnewlines_elems =\n  <div>\n    <div>\n\n\n      <div></div>\n\n\n    </div>\n\n\n    hi\n\n\n    <div></div>\n\n\n    <span />\n\n\n    <Big />\n\n\n  </div>\n\nregression_extra_newline = (\n  <div>\n    <span\n      className="nuclide-console-new-messages-notification-icon icon icon-nuclicon-arrow-down"\n    />\n    New Messages\n  </div>\n);\n\n\nregression_extra_newline_2 = (\n  <div>\n    (\n    <FormattedMessage\n      id="some-id"\n      defaultMessage="some loooooooooooooooooooooooooooong default"\n    />\n    )\n  </div>\n);\n'
        expected = 'keep = <p>\n  Welcome to the <strong>Universal React Starter-kyt</strong>.\n  This starter kyt should serve as the base for an advanced,\n  server-rendered React app.\n</p>\n\nnewlines_text =\n  <div>\n    hi\n    there\n    how\n\n    are you\n\n\n    are you fine today?\n  </div>\n\nnewlines_text_spaced =\n  <div>\n\n    space above\n\n    space below\n\n  </div>\n\nnewlines_elems_spaced =\n  <div>\n\n    <span>space above</span>\n\n    <span>space below</span>\n\n  </div>\n\nnewlines_mixed =\n  <div>\n    hi\n    <span>there</span>\n\n    how\n\n    are <strong>you</strong>\n\n\n    are you fine today?\n  </div>\n\nnewlines_elems =\n  <div>\n    <div>\n\n\n      <div></div>\n\n\n    </div>\n\n\n    hi\n\n\n    <div></div>\n\n\n    <span />\n\n\n    <Big />\n\n\n  </div>\n\nregression_extra_newline = (\n  <div>\n    <span\n      className="nuclide-console-new-messages-notification-icon icon icon-nuclicon-arrow-down"\n    />\n    New Messages\n  </div>\n);\n\n\nregression_extra_newline_2 = (\n  <div>\n    (\n    <FormattedMessage\n      id="some-id"\n      defaultMessage="some loooooooooooooooooooooooooooong default"\n    />\n    )\n  </div>\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="test.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestOptional_Chaining:
    """Tests for optional-chaining formatting."""

    def test_0000_optional_chaining_jsx(self, prettier_binary):
        """Test: optional-chaining.jsx"""
        input_code = "function foo() {\n  // https://github.com/marmelab/react-admin/blob/5ae855aa958ba54438b144bf0907b1437c5a5d77/examples/demo/src/orders/Totals.tsx#L38-L43\n  return (\n      <TableCell className={classes.rightAlignedCell}>\n          {record?.delivery_fees.toLocaleString(undefined, {\n              style: 'currency',\n              currency: 'USD',\n          })}\n      </TableCell>\n  )\n}\n\nfunction Component( ) {\n  return (\n    <div>\n      {aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa?.bbbbbbbbbbbbbbbbbbbbbbbbb.map(\n        (p, i) => <p key={i}>{p}</p>\n      )}\n    </div>\n  );\n}\n\nfunction Component() {\n  return (\n    <div>\n      {aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa?.bbbbbbbbbbbbbbbbbbbbbbbbb().map(\n        (p, i) => <p key={i}>{p}</p>\n      )}\n    </div>\n  );\n}\n\nfunction Component() {\n  return (\n    <div>\n      {aaa?.aaa()?.aaa()?.map(\n        (p, i) => <p key={i}>{p}</p>\n      )}\n    </div>\n  );\n}\n\nfunction Component() {\n  return (\n    <div>\n      {aaa?.aaa?.()?.aaa?.()?.map?.(\n        (p, i) => <p key={i}>{p}</p>\n      )}\n    </div>\n  );\n}\n"
        expected = 'function foo() {\n  // https://github.com/marmelab/react-admin/blob/5ae855aa958ba54438b144bf0907b1437c5a5d77/examples/demo/src/orders/Totals.tsx#L38-L43\n  return (\n    <TableCell className={classes.rightAlignedCell}>\n      {record?.delivery_fees.toLocaleString(undefined, {\n        style: "currency",\n        currency: "USD",\n      })}\n    </TableCell>\n  );\n}\n\nfunction Component() {\n  return (\n    <div>\n      {aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa?.bbbbbbbbbbbbbbbbbbbbbbbbb.map(\n        (p, i) => (\n          <p key={i}>{p}</p>\n        ),\n      )}\n    </div>\n  );\n}\n\nfunction Component() {\n  return (\n    <div>\n      {aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n        ?.bbbbbbbbbbbbbbbbbbbbbbbbb()\n        .map((p, i) => (\n          <p key={i}>{p}</p>\n        ))}\n    </div>\n  );\n}\n\nfunction Component() {\n  return (\n    <div>\n      {aaa\n        ?.aaa()\n        ?.aaa()\n        ?.map((p, i) => (\n          <p key={i}>{p}</p>\n        ))}\n    </div>\n  );\n}\n\nfunction Component() {\n  return (\n    <div>\n      {aaa\n        ?.aaa?.()\n        ?.aaa?.()\n        ?.map?.((p, i) => (\n          <p key={i}>{p}</p>\n        ))}\n    </div>\n  );\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="optional-chaining.jsx"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestParentheses:
    """Tests for parentheses formatting."""

    def test_0000_argument_js(self, prettier_binary):
        """Test: argument.js"""
        input_code = 'new A(\n  <div>\n    <div></div>\n  </div>\n)\n\nA(\n  <div>\n    <div></div>\n  </div>\n)\n\nnew A(\n  <>\n    <div></div>\n  </>\n)\n\nA(\n  <>\n    <div></div>\n  </>\n)\n'
        expected = 'new A(\n  <div>\n    <div></div>\n  </div>,\n);\n\nA(\n  <div>\n    <div></div>\n  </div>,\n);\n\nnew A(\n  <>\n    <div></div>\n  </>,\n);\n\nA(\n  <>\n    <div></div>\n  </>,\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="argument.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestSignificant_Space:
    """Tests for significant-space formatting."""

    def test_0000_comments_js(self, prettier_binary):
        """Test: comments.js"""
        input_code = "<div>\n  {\n    // TODO: don't harcode this space! not all locales use whitespace\n    // in the same way\n    ' '\n  }\n</div>\n"
        expected = '<div>\n  {\n    // TODO: don\'t harcode this space! not all locales use whitespace\n    // in the same way\n    " "\n  }\n</div>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="flow",
            print_width=80, stdin_file_path="comments.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestSingle_Attribute_Per_Line:
    """Tests for single-attribute-per-line formatting."""

    def test_0000_single_attribute_per_line_js(self, prettier_binary):
        """Test: single-attribute-per-line.js"""
        input_code = 'import React from "react";\n\nconst Component = () => (\n  <div>\n    <div data-a="1">\n      Lorem ipsum dolor sit amet, consectetur adipiscing elit.\n    </div>\n\n    <div data-a="1" data-b="2" data-c="3">\n      Lorem ipsum dolor sit amet, consectetur adipiscing elit.\n    </div>\n\n    <div data-a="Lorem ipsum dolor sit amet" data-b="Lorem ipsum dolor sit amet" data-c="Lorem ipsum dolor sit amet">\n      Lorem ipsum dolor sit amet, consectetur adipiscing elit.\n    </div>\n\n    <div data-long-attribute-a="1" data-long-attribute-b="2" data-long-attribute-c="3">\n      Lorem ipsum dolor sit amet, consectetur adipiscing elit.\n    </div>\n\n    <img src="/images/foo.png" />\n\n    <img src="/images/foo.png" alt="bar" />\n\n    <img src="/images/foo.png" alt="Lorem ipsum dolor sit amet, consectetur adipiscing elit." />\n  </div>\n);\n'
        expected = 'import React from "react";\n\nconst Component = () => (\n  <div>\n    <div data-a="1">\n      Lorem ipsum dolor sit amet, consectetur adipiscing elit.\n    </div>\n\n    <div\n      data-a="1"\n      data-b="2"\n      data-c="3"\n    >\n      Lorem ipsum dolor sit amet, consectetur adipiscing elit.\n    </div>\n\n    <div\n      data-a="Lorem ipsum dolor sit amet"\n      data-b="Lorem ipsum dolor sit amet"\n      data-c="Lorem ipsum dolor sit amet"\n    >\n      Lorem ipsum dolor sit amet, consectetur adipiscing elit.\n    </div>\n\n    <div\n      data-long-attribute-a="1"\n      data-long-attribute-b="2"\n      data-long-attribute-c="3"\n    >\n      Lorem ipsum dolor sit amet, consectetur adipiscing elit.\n    </div>\n\n    <img src="/images/foo.png" />\n\n    <img\n      src="/images/foo.png"\n      alt="bar"\n    />\n\n    <img\n      src="/images/foo.png"\n      alt="Lorem ipsum dolor sit amet, consectetur adipiscing elit."\n    />\n  </div>\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="single-attribute-per-line.js", singleAttributePerLine=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestSpread:
    """Tests for spread formatting."""

    def test_0000_attribute_js(self, prettier_binary):
        """Test: attribute.js"""
        input_code = '<div {...a}/>;\n\n<div {...(a || {})} />;\n\n<div {...(cond ? foo : bar)} />;\n\n<div {...a /* comment */}/>;\n\n<div {/* comment */...a}/>;\n\n<div {...a //comment\n}/>;\n\n<div {...a\n  //comment\n}/>;\n\n<div {\n  //comment\n  ...a\n}/>;\n\n<div {//comment\n  ...a // comment\n}/>;\n'
        expected = '<div {...a} />;\n\n<div {...(a || {})} />;\n\n<div {...(cond ? foo : bar)} />;\n\n<div {...a /* comment */} />;\n\n<div {/* comment */ ...a} />;\n\n<div\n  {\n    ...a //comment\n  }\n/>;\n\n<div\n  {\n    ...a\n    //comment\n  }\n/>;\n\n<div\n  {\n    //comment\n    ...a\n  }\n/>;\n\n<div\n  {\n    //comment\n    ...a // comment\n  }\n/>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="babel",
            print_width=80, stdin_file_path="attribute.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTemplate:
    """Tests for template formatting."""

    def test_0000_styled_components_js(self, prettier_binary):
        """Test: styled-components.js"""
        input_code = '<style jsx>{`\n  p {\n    color: red;\n  }\n`}</style>;\n\n<style jsx>{tpl`\n  p {\n    color: red;\n  }\n`}</style>;\n\n<style jsx>\n  {`p {\n     color: red;\n     }\n  `}\n</style>;\n\n// #5886\n<style jsx>{`\n  .class {\n    flex-direction: column${long_cond && long_cond && long_cond\n        ? "-reverse"\n        : ""};\n  }\n`}</style>;\n'
        expected = '<style jsx>{`\n  p {\n    color: red;\n  }\n`}</style>;\n\n<style jsx>{tpl`\n  p {\n    color: red;\n  }\n`}</style>;\n\n<style jsx>\n  {`\n    p {\n      color: red;\n    }\n  `}\n</style>;\n\n// #5886\n<style jsx>{`\n  .class {\n    flex-direction: column${long_cond && long_cond && long_cond\n        ? "-reverse"\n        : ""};\n  }\n`}</style>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="flow",
            print_width=80, stdin_file_path="styled-components.js"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


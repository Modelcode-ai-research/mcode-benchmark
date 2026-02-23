"""
Integration tests for Prettier graphql formatting.

Auto-generated from Prettier snapshot tests.
Total: 50 tests
"""

import subprocess
import pytest


class TestArguments:
    """Tests for arguments formatting."""

    def test_0000_hello_graphql(self, prettier_binary):
        """Test: hello.graphql"""
        input_code = '{\n  short(var: $var, int: 5, float: 5.6, bool: true, string: "hello world!")\n  long(var: $thisIsAReallyLongVariableNameRight, int: 52342342342, float: 5.6, bool: true, string: "hello world this is a very long string!")\n}\n'
        expected = '{\n  short(var: $var, int: 5, float: 5.6, bool: true, string: "hello world!")\n  long(\n    var: $thisIsAReallyLongVariableNameRight\n    int: 52342342342\n    float: 5.6\n    bool: true\n    string: "hello world this is a very long string!"\n  )\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="hello.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestBracket_Spacing:
    """Tests for bracket-spacing formatting."""

    def test_0000_bracket_spacing_graphql(self, prettier_binary):
        """Test: bracket_spacing.graphql"""
        input_code = 'fragment Visit on HighlightedVisit\n  @argumentDefinitions(\n    count: {type: "Int", defaultValue: 20}\n  ) {\n  name\n}\n'
        expected = 'fragment Visit on HighlightedVisit\n@argumentDefinitions(count: {type: "Int", defaultValue: 20}) {\n  name\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="bracket_spacing.graphql", bracketSpacing=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_bracket_spacing_graphql(self, prettier_binary):
        """Test: bracket_spacing.graphql"""
        input_code = 'fragment Visit on HighlightedVisit\n  @argumentDefinitions(\n    count: {type: "Int", defaultValue: 20}\n  ) {\n  name\n}\n'
        expected = 'fragment Visit on HighlightedVisit\n@argumentDefinitions(count: { type: "Int", defaultValue: 20 }) {\n  name\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="bracket_spacing.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestComments:
    """Tests for comments formatting."""

    def test_0000_argument_comment_graphql(self, prettier_binary):
        """Test: argument_comment.graphql"""
        input_code = '\nquery (\n  $string: String, # Some variable comment\n  $bool: Boolean # Some comment\n ) {\n   someField\n }\n'
        expected = 'query (\n  $string: String # Some variable comment\n  $bool: Boolean # Some comment\n) {\n  someField\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="argument_comment.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_fields_graphql(self, prettier_binary):
        """Test: fields.graphql"""
        input_code = 'query { \n  someField # Trailing comment\n}\n\n\n'
        expected = 'query {\n  someField # Trailing comment\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="fields.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_interfaces_graphql(self, prettier_binary):
        """Test: interfaces.graphql"""
        input_code = 'type Type1\nimplements\nA & B &\n# comment 1\n                 C & D &\n# comment 2\n E {a: a}\n'
        expected = 'type Type1 implements A & B &\n# comment 1\nC & D &\n# comment 2\nE {\n  a: a\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="interfaces.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_tokens_graphql(self, prettier_binary):
        """Test: tokens.graphql"""
        input_code = '# import "./claimsFragment.gql"\n\nquery claimsByBookingReferenceAndLastName($bookingReference: String!, $lastName: String!) {\n  claimsByBookingReferenceAndLastName(bookingReference: $bookingReference, lastName: $lastName) {\n    ... claim\n  }\n}\n'
        expected = '# import "./claimsFragment.gql"\n\nquery claimsByBookingReferenceAndLastName(\n  $bookingReference: String!\n  $lastName: String!\n) {\n  claimsByBookingReferenceAndLastName(\n    bookingReference: $bookingReference\n    lastName: $lastName\n  ) {\n    ...claim\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="tokens.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestDefinitions:
    """Tests for definitions formatting."""

    def test_0000_fields_graphql(self, prettier_binary):
        """Test: fields.graphql"""
        input_code = 'query MyFirstQuery {\n  hello\n}\n\nmutation\nMyFirstMutation {\n  world\n}\n\nsubscription, ThisIsASub, {\n  excellent\n}\n\n, query, ThisIsASub, {\n  excellent\n}\n\nquery {\n  noName\n}\n\n{\n  noOperationType\n}\n\nquery ($unnamed: String) {\n  id\n}\n\nquery Named($var: String) {\n  id\n}\n'
        expected = 'query MyFirstQuery {\n  hello\n}\n\nmutation MyFirstMutation {\n  world\n}\n\nsubscription ThisIsASub {\n  excellent\n}\n\nquery ThisIsASub {\n  excellent\n}\n\nquery {\n  noName\n}\n\n{\n  noOperationType\n}\n\nquery ($unnamed: String) {\n  id\n}\n\nquery Named($var: String) {\n  id\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="fields.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestDeprecation:
    """Tests for deprecation formatting."""

    def test_0000_directives_graphql(self, prettier_binary):
        """Test: directives.graphql"""
        input_code = '# https://github.com/graphql/graphql-js/pull/2733/files\n\ntype Query {\n  someField(\n    nonDeprecated: String\n    deprecated: String @deprecated(reason: "Removed in 1.0")\n    deprecatedWithEmptyReason: String @deprecated(reason: "")\n  ): String\n}\n\n\ntype Query {\n  someField(\n    nonDeprecated: String\n    deprecated: String @deprecated(reason: "Removed in 1.0")\n  ): String\n}\n\ninput SomeInputObject {\n  nonDeprecated: String\n  deprecated: String @deprecated(reason: "Removed in 1.0")\n  deprecatedWithEmptyReason: String @deprecated(reason: "")\n}\ntype Query {\n  someField(someArg: SomeInputObject): String\n}\n\ninput SomeInputObject {\n  nonDeprecated: String\n  deprecated: String @deprecated(reason: "Removed in 1.0")\n}\ntype Query {\n  someField(someArg: SomeInputObject): String\n}\n\ntype Query {\n  field(arg: SomeInputObject): String\n}\ninput SomeInputObject {\n  badField: String! @deprecated\n  optionalField: String @deprecated\n  anotherOptionalField: String! = "" @deprecated\n}\n\ndirective @BadDirective(\n  badArg: String! @deprecated\n  optionalArg: String @deprecated\n  anotherOptionalArg: String! = "" @deprecated\n) on FIELD\ntype Query {\n  test(\n    badArg: String! @deprecated\n    optionalArg: String @deprecated\n    anotherOptionalArg: String! = "" @deprecated\n  ): String\n}\n\ninput MyInput {\n  oldInput: String @deprecated\n  otherInput: String @deprecated(reason: "Use newInput")\n  newInput: String\n}\n\ntype Query {\n  field1: String @deprecated\n  field2: Int @deprecated(reason: "Because I said so")\n  enum: MyEnum\n  field3(oldArg: String @deprecated, arg: String): String\n  field4(oldArg: String @deprecated(reason: "Why not?"), arg: String): String\n  field5(arg: MyInput): String\n}\n'
        expected = '# https://github.com/graphql/graphql-js/pull/2733/files\n\ntype Query {\n  someField(\n    nonDeprecated: String\n    deprecated: String @deprecated(reason: "Removed in 1.0")\n    deprecatedWithEmptyReason: String @deprecated(reason: "")\n  ): String\n}\n\ntype Query {\n  someField(\n    nonDeprecated: String\n    deprecated: String @deprecated(reason: "Removed in 1.0")\n  ): String\n}\n\ninput SomeInputObject {\n  nonDeprecated: String\n  deprecated: String @deprecated(reason: "Removed in 1.0")\n  deprecatedWithEmptyReason: String @deprecated(reason: "")\n}\ntype Query {\n  someField(someArg: SomeInputObject): String\n}\n\ninput SomeInputObject {\n  nonDeprecated: String\n  deprecated: String @deprecated(reason: "Removed in 1.0")\n}\ntype Query {\n  someField(someArg: SomeInputObject): String\n}\n\ntype Query {\n  field(arg: SomeInputObject): String\n}\ninput SomeInputObject {\n  badField: String! @deprecated\n  optionalField: String @deprecated\n  anotherOptionalField: String! = "" @deprecated\n}\n\ndirective @BadDirective(\n  badArg: String! @deprecated\n  optionalArg: String @deprecated\n  anotherOptionalArg: String! = "" @deprecated\n) on FIELD\ntype Query {\n  test(\n    badArg: String! @deprecated\n    optionalArg: String @deprecated\n    anotherOptionalArg: String! = "" @deprecated\n  ): String\n}\n\ninput MyInput {\n  oldInput: String @deprecated\n  otherInput: String @deprecated(reason: "Use newInput")\n  newInput: String\n}\n\ntype Query {\n  field1: String @deprecated\n  field2: Int @deprecated(reason: "Because I said so")\n  enum: MyEnum\n  field3(oldArg: String @deprecated, arg: String): String\n  field4(oldArg: String @deprecated(reason: "Why not?"), arg: String): String\n  field5(arg: MyInput): String\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="directives.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestDescriptions:
    """Tests for descriptions formatting."""

    def test_0000_fragment_graphql(self, prettier_binary):
        """Test: fragment.graphql"""
        input_code = '# https://github.com/graphql/graphql-js/pull/4482\n\n"Fragment description" fragment Foo on Bar { baz }\n'
        expected = '# https://github.com/graphql/graphql-js/pull/4482\n\n"Fragment description"\nfragment Foo on Bar {\n  baz\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="fragment.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_fragment_with_variable_description_legacy_graphql(self, prettier_binary):
        """Test: fragment-with-variable-description(legacy).graphql"""
        input_code = '# https://github.com/graphql/graphql-js/pull/4482\n\nfragment Foo("desc" $foo: Int) on Bar { baz }\n'
        expected = '# https://github.com/graphql/graphql-js/pull/4482\n\nfragment Foo(\n  "desc"\n  $foo: Int\n) on Bar {\n  baz\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="fragment-with-variable-description(legacy).graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_nameless_query_with_description_graphql(self, prettier_binary):
        """Test: nameless-query-with-description.graphql"""
        input_code = '# https://github.com/graphql/graphql-js/pull/4482\n\n"Description"\nquery {\n  node {\n    id\n  }\n}\n'
        expected = '# https://github.com/graphql/graphql-js/pull/4482\n\n"Description"\nquery {\n  node {\n    id\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="nameless-query-with-description.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_operation_and_variable_definition_descriptions_graphql(self, prettier_binary):
        """Test: operation-and-variable-definition-descriptions.graphql"""
        input_code = '# https://github.com/graphql/graphql-js/pull/4482\n\n"Operation description"\nquery myQuery(\n  "Variable a description"\n  $a: Int,\n  """Variable b\\nmultiline description"""\n  $b: String\n) {\n  field(a: $a, b: $b)\n}\n'
        expected = '# https://github.com/graphql/graphql-js/pull/4482\n\n"Operation description"\nquery myQuery(\n  "Variable a description"\n  $a: Int\n  """\n  Variable b\\nmultiline description\n  """\n  $b: String\n) {\n  field(a: $a, b: $b)\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="operation-and-variable-definition-descriptions.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_variable_definition_with_description_default_value_and_directives_graphql(self, prettier_binary):
        """Test: variable-definition-with-description-default value-and-di..."""
        input_code = '# https://github.com/graphql/graphql-js/pull/4482\n\nquery (\n  "desc"\n  $foo: Int = 42 @dir\n) {\n  field(foo: $foo)\n}\n'
        expected = '# https://github.com/graphql/graphql-js/pull/4482\n\nquery (\n  "desc"\n  $foo: Int = 42 @dir\n) {\n  field(foo: $foo)\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="variable-definition-with-description-default value-and-directives.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestDirective_Decl:
    """Tests for directive-decl formatting."""

    def test_0000_directive_decl_graphql(self, prettier_binary):
        """Test: directive_decl.graphql"""
        input_code = 'directive @a on QUERY\ndirective @a(as: String) on QUERY\ndirective @a(as: String = 1) on QUERY\ndirective @a(as: String, b: Int!) on QUERY\ndirective @a(as: String! = 1 @deprecated) on QUERY\ndirective @a(as: String! = 1 @deprecated) on QUERY | MUTATION\ndirective @a(as: String! = 1 @deprecated) repeatable on QUERY | MUTATION\n\ndirective @a on QUERY\ndirective @a repeatable on QUERY\n\n\ndirective @a(as: String) on QUERY\n\n\n\n\ndirective @a(as: String = 1) on QUERY\n'
        expected = 'directive @a on QUERY\ndirective @a(as: String) on QUERY\ndirective @a(as: String = 1) on QUERY\ndirective @a(as: String, b: Int!) on QUERY\ndirective @a(as: String! = 1 @deprecated) on QUERY\ndirective @a(as: String! = 1 @deprecated) on QUERY | MUTATION\ndirective @a(as: String! = 1 @deprecated) repeatable on QUERY | MUTATION\n\ndirective @a on QUERY\ndirective @a repeatable on QUERY\n\ndirective @a(as: String) on QUERY\n\ndirective @a(as: String = 1) on QUERY\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="directive_decl.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestDirectives:
    """Tests for directives formatting."""

    def test_0000_directives_graphql(self, prettier_binary):
        """Test: directives.graphql"""
        input_code = 'query MyQuery @directive(\n  arg: 5\n) {\n  field\n  @skip(if: true) @nope\n  otherField\n  ...fragmentSpread, @include(if: ["this isn\'t even a boolean", "wow, that\'s really odd",,,,,])\n}\n\nfragment YouCanHaveDirectivesHereToo on SomeType @yesReally(what: "yes") {\n  fields\n  ... on AType @what(sup: "yo") @otherDirective { goodbye}\n  ... @notEvenATypeHere(args: [1, 2, 3]) {\n    hello\n  }\n\n  thisFieldHasALotOfDirectives @thisIsthefirst @thisIsTheSecond @thisIsTheThird @thisIstheFourthWillBeTooLongForSure (and: "it has arguments as well")\n}\n\nquery QueryWVars($x: String) @directive { hey }\n'
        expected = 'query MyQuery @directive(arg: 5) {\n  field @skip(if: true) @nope\n  otherField\n  ...fragmentSpread\n    @include(if: ["this isn\'t even a boolean", "wow, that\'s really odd"])\n}\n\nfragment YouCanHaveDirectivesHereToo on SomeType @yesReally(what: "yes") {\n  fields\n  ... on AType @what(sup: "yo") @otherDirective {\n    goodbye\n  }\n  ... @notEvenATypeHere(args: [1, 2, 3]) {\n    hello\n  }\n\n  thisFieldHasALotOfDirectives\n    @thisIsthefirst\n    @thisIsTheSecond\n    @thisIsTheThird\n    @thisIstheFourthWillBeTooLongForSure(and: "it has arguments as well")\n}\n\nquery QueryWVars($x: String) @directive {\n  hey\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="directives.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestEnum:
    """Tests for enum formatting."""

    def test_0000_enum_graphql(self, prettier_binary):
        """Test: enum.graphql"""
        input_code = 'enum State {\n  PENDING\n  VISIBLE\n  ARCHIVED\n}\n'
        expected = 'enum State {\n  PENDING\n  VISIBLE\n  ARCHIVED\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="enum.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestFields:
    """Tests for fields formatting."""

    def test_0000_fields_graphql(self, prettier_binary):
        """Test: fields.graphql"""
        input_code = '{\n  posts {, title, votes, author {,   firstName,   posts {, author { firstName } }\n    }}\n}\n'
        expected = '{\n  posts {\n    title\n    votes\n    author {\n      firstName\n      posts {\n        author {\n          firstName\n        }\n      }\n    }\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="fields.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestFragment_Variables:
    """Tests for fragment-variables formatting."""

    def test_0000_fragment_variables_graphql(self, prettier_binary):
        """Test: fragment_variables.graphql"""
        input_code = 'fragment F($var: Int) on Type {\n  field\n}\n\nfragment G($first_variable: Int,   $second_variable: String =  "Very complex default argument value") on Type {\n  field\n}'
        expected = 'fragment F($var: Int) on Type {\n  field\n}\n\nfragment G(\n  $first_variable: Int\n  $second_variable: String = "Very complex default argument value"\n) on Type {\n  field\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="fragment_variables.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestFragments:
    """Tests for fragments formatting."""

    def test_0000_fragments_graphql(self, prettier_binary):
        """Test: fragments.graphql"""
        input_code = '{\n  field\n  ...   XYZ\n  ... on TheType {\n    ...AFragment\n    ...          {\n      noTypeCondition\n    }\n  }\n}\n\nfragment XYZ on ABC {\n  field\n  ...AFragment\n}\n'
        expected = '{\n  field\n  ...XYZ\n  ... on TheType {\n    ...AFragment\n    ... {\n      noTypeCondition\n    }\n  }\n}\n\nfragment XYZ on ABC {\n  field\n  ...AFragment\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="fragments.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestHello:
    """Tests for hello formatting."""

    def test_0000_hello_graphql(self, prettier_binary):
        """Test: hello.graphql"""
        input_code = '{\n  project(name: "GraphQL") {\n    tagline\n  }\n}\n'
        expected = '{\n  project(name: "GraphQL") {\n    tagline\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="hello.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestInterface:
    """Tests for interface formatting."""

    def test_0000_interface_graphql(self, prettier_binary):
        """Test: interface.graphql"""
        input_code = '# https://github.com/graphql/graphql-spec/blob/master/spec/Section%203%20--%20Type%20System.md#interfaces\n\ninterface Actor {\n  id: ID\n  name: String\n}\n\ninterface Resource implements Node\n{\n  id: ID!\n  url: String\n}\n\ninterface Resource implements\nNode {\n  id: ID!\n  url: String\n}\n\ninterface Image implements Resource\n& Node {\n  id: ID!\n  url: String\n  thumbnail: String\n}\n\ninterface Node implements Named &\nNode {\n  id: ID!\n  name: String\n}\n\ninterface Named implements\nNode & Named {\n  id: ID!\n  name: String\n}\n\n# `InterfaceTypeExtension`\nextend interface Bar implements\nA& B & C {\n  two(argument: InputType!): Type\n}\n'
        expected = '# https://github.com/graphql/graphql-spec/blob/master/spec/Section%203%20--%20Type%20System.md#interfaces\n\ninterface Actor {\n  id: ID\n  name: String\n}\n\ninterface Resource implements Node {\n  id: ID!\n  url: String\n}\n\ninterface Resource implements Node {\n  id: ID!\n  url: String\n}\n\ninterface Image implements Resource & Node {\n  id: ID!\n  url: String\n  thumbnail: String\n}\n\ninterface Node implements Named & Node {\n  id: ID!\n  name: String\n}\n\ninterface Named implements Node & Named {\n  id: ID!\n  name: String\n}\n\n# `InterfaceTypeExtension`\nextend interface Bar implements A & B & C {\n  two(argument: InputType!): Type\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="interface.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_object_type_def_graphql(self, prettier_binary):
        """Test: object_type_def.graphql"""
        input_code = 'type Artist implements Node & Entity {\n  # The ID of an object\n  id: ID!\n\n  # The MBID of the entity.\n  mbid: MBID!\n\n  # A list of recordings linked to this entity.\n  recordings(after: String, first: Int): RecordingConnection\n\n  # A list of releases linked to this entity.\n  releases(\n    # Filter by one or more release group types.\n    type: [ReleaseGroupType]\n\n    # Filter by one or more release statuses.\n    status: [ReleaseStatus]\n    after: String\n    first: Int\n  ): ReleaseConnection\n\n}\n'
        expected = 'type Artist implements Node & Entity {\n  # The ID of an object\n  id: ID!\n\n  # The MBID of the entity.\n  mbid: MBID!\n\n  # A list of recordings linked to this entity.\n  recordings(after: String, first: Int): RecordingConnection\n\n  # A list of releases linked to this entity.\n  releases(\n    # Filter by one or more release group types.\n    type: [ReleaseGroupType]\n\n    # Filter by one or more release statuses.\n    status: [ReleaseStatus]\n    after: String\n    first: Int\n  ): ReleaseConnection\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="object_type_def.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_object_type_def_mixed_syntax_graphql(self, prettier_binary):
        """Test: object_type_def_mixed_syntax.graphql"""
        input_code = 'type MixedArtist implements Node& Entity & Releasable {\n  # The ID of an object\n  id: ID!\n\n  # The MBID of the entity.\n  mbid: MBID!\n\n  # A list of recordings linked to this entity.\n  recordings(after: String, first: Int): RecordingConnection\n\n  # A list of releases linked to this entity.\n  releases(\n    # Filter by one or more release group types.\n    type: [ReleaseGroupType]\n\n    # Filter by one or more release statuses.\n    status: [ReleaseStatus]\n    after: String\n    first: Int\n  ): ReleaseConnection\n\n}\n'
        expected = 'type MixedArtist implements Node & Entity & Releasable {\n  # The ID of an object\n  id: ID!\n\n  # The MBID of the entity.\n  mbid: MBID!\n\n  # A list of recordings linked to this entity.\n  recordings(after: String, first: Int): RecordingConnection\n\n  # A list of releases linked to this entity.\n  releases(\n    # Filter by one or more release group types.\n    type: [ReleaseGroupType]\n\n    # Filter by one or more release statuses.\n    status: [ReleaseStatus]\n    after: String\n    first: Int\n  ): ReleaseConnection\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="object_type_def_mixed_syntax.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_object_type_def_old_syntax_graphql(self, prettier_binary):
        """Test: object_type_def_old_syntax.graphql"""
        input_code = 'type OldArtist implements Node& Entity {\n  # The ID of an object\n  id: ID!\n\n  # The MBID of the entity.\n  mbid: MBID!\n\n  # A list of recordings linked to this entity.\n  recordings(after: String, first: Int): RecordingConnection\n\n  # A list of releases linked to this entity.\n  releases(\n    # Filter by one or more release group types.\n    type: [ReleaseGroupType]\n\n    # Filter by one or more release statuses.\n    status: [ReleaseStatus]\n    after: String\n    first: Int\n  ): ReleaseConnection\n\n}\n'
        expected = 'type OldArtist implements Node & Entity {\n  # The ID of an object\n  id: ID!\n\n  # The MBID of the entity.\n  mbid: MBID!\n\n  # A list of recordings linked to this entity.\n  recordings(after: String, first: Int): RecordingConnection\n\n  # A list of releases linked to this entity.\n  releases(\n    # Filter by one or more release group types.\n    type: [ReleaseGroupType]\n\n    # Filter by one or more release statuses.\n    status: [ReleaseStatus]\n    after: String\n    first: Int\n  ): ReleaseConnection\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="object_type_def_old_syntax.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_separator_detection_graphql(self, prettier_binary):
        """Test: separator-detection.graphql"""
        input_code = '# This file used to test legacy syntax of interfaces that already removed in `graphql` v16\n# Some comments are outdated\ntype Type1 implements A& B& C& D\n# {&&&&&&&&\n# Should separate by `,` not `&`\n{a: a}\n\ntype Type2 implements A& B& C& D\n# &&&&{}&&&&\n# Should separate by `,` not `&`\n{a: a}\n\ntype Type3 implements A&\n# &&&&&&&& comment line 1\n   # &&&&&&&& comment line 2\nB& C& D\n{a: a}\n\ntype Type4 implements A\n# &&&&&&&& comment line 1\n&\n   # &&&&&&&& comment line 2\nB& C& D\n{a: a}\n\ntype Type5 implements A\n# &&&&&&&& comment line 1\n   # &&&&&&&& comment line 2\n&B& C& D\n{a: a}\n'
        expected = '# This file used to test legacy syntax of interfaces that already removed in `graphql` v16\n# Some comments are outdated\ntype Type1 implements A & B & C & D {\n  # {&&&&&&&&\n  # Should separate by `,` not `&`\n  a: a\n}\n\ntype Type2 implements A & B & C & D {\n  # &&&&{}&&&&\n  # Should separate by `,` not `&`\n  a: a\n}\n\ntype Type3 implements A &\n# &&&&&&&& comment line 1\n# &&&&&&&& comment line 2\nB & C & D {\n  a: a\n}\n\ntype Type4 implements A &\n# &&&&&&&& comment line 1\n# &&&&&&&& comment line 2\nB & C & D {\n  a: a\n}\n\ntype Type5 implements A &\n# &&&&&&&& comment line 1\n# &&&&&&&& comment line 2\nB & C & D {\n  a: a\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="separator-detection.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestKitchen_Sink:
    """Tests for kitchen-sink formatting."""

    def test_0000_kitchen_sink_graphql(self, prettier_binary):
        """Test: kitchen-sink.graphql"""
        input_code = '# Copyright (c) 2015-present, Facebook, Inc.\n#\n# This source code is licensed under the MIT license found in the\n# LICENSE file in the root directory of this source tree.\n\nquery queryName($foo: ComplexType, $site: Site = MOBILE) {\n  whoever123is: node(id: [123, 456]) {\n    id ,\n    ... on User @defer {\n      field2 {\n        id ,\n        alias: field1(first:10, after:$foo,) @include(if: $foo) {\n          id,\n          ...frag\n        }\n      }\n    }\n    ... @skip(unless: $foo) {\n      id\n    }\n    ... {\n      id\n    }\n  }\n}\n\nmutation likeStory {\n  like(story: 123) @defer {\n    story {\n      id\n    }\n  }\n}\n\nsubscription StoryLikeSubscription($input: StoryLikeSubscribeInput) {\n  storyLikeSubscribe(input: $input) {\n    story {\n      likers {\n        count\n      }\n      likeSentence {\n        text\n      }\n    }\n  }\n}\n\nfragment frag on Friend {\n  foo(size: $size, bar: $b, obj: {key: "value", block: """\n      block string uses \\"""\n  """})\n}\n\n{\n  unnamed(truthy: true, falsey: false, nullish: null),\n  query\n}\n'
        expected = '# Copyright (c) 2015-present, Facebook, Inc.\n#\n# This source code is licensed under the MIT license found in the\n# LICENSE file in the root directory of this source tree.\n\nquery queryName($foo: ComplexType, $site: Site = MOBILE) {\n  whoever123is: node(id: [123, 456]) {\n    id\n    ... on User @defer {\n      field2 {\n        id\n        alias: field1(first: 10, after: $foo) @include(if: $foo) {\n          id\n          ...frag\n        }\n      }\n    }\n    ... @skip(unless: $foo) {\n      id\n    }\n    ... {\n      id\n    }\n  }\n}\n\nmutation likeStory {\n  like(story: 123) @defer {\n    story {\n      id\n    }\n  }\n}\n\nsubscription StoryLikeSubscription($input: StoryLikeSubscribeInput) {\n  storyLikeSubscribe(input: $input) {\n    story {\n      likers {\n        count\n      }\n      likeSentence {\n        text\n      }\n    }\n  }\n}\n\nfragment frag on Friend {\n  foo(\n    size: $size\n    bar: $b\n    obj: {\n      key: "value"\n      block: """\n      block string uses \\"""\n      """\n    }\n  )\n}\n\n{\n  unnamed(truthy: true, falsey: false, nullish: null)\n  query\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="kitchen-sink.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_kitchen_sink_2_graphql(self, prettier_binary):
        """Test: kitchen-sink-2.graphql"""
        input_code = '# https://github.com/graphql/graphql-js/blob/b6a04a7357d6e7b6c37e3f060825dab8f6e1659d/src/__testUtils__/kitchenSinkQuery.ts\n"Query description"\nquery queryName(\n  "Very complex variable"\n  $foo: ComplexType,\n  $site: Site = MOBILE\n) @onQuery {\n  whoever123is: node(id: [123, 456]) {\n    id\n    ... on User @onInlineFragment {\n      field2 {\n        id\n        alias: field1(first: 10, after: $foo) @include(if: $foo) {\n          id\n          ...frag @onFragmentSpread\n        }\n      }\n    }\n    ... @skip(unless: $foo) {\n      id\n    }\n    ... {\n      id\n    }\n  }\n}\n\nmutation likeStory @onMutation {\n  like(story: 123) @onField {\n    story {\n      id @onField\n    }\n  }\n}\n\nsubscription StoryLikeSubscription(\n  $input: StoryLikeSubscribeInput @onVariableDefinition\n)\n  @onSubscription {\n  storyLikeSubscribe(input: $input) {\n    story {\n      likers {\n        count\n      }\n      likeSentence {\n        text\n      }\n    }\n  }\n}\n\n"""\n  Fragment description\n"""\nfragment frag on Friend @onFragmentDefinition {\n  foo(\n    size: $size\n    bar: $b\n    obj: {\n      key: "value"\n      block: """\n      block string uses \\"""\n      """\n    }\n  )\n}\n\n{\n  unnamed(truthy: true, falsy: false, nullish: null)\n  query\n}\n\nquery {\n  __typename\n}\n'
        expected = '# https://github.com/graphql/graphql-js/blob/b6a04a7357d6e7b6c37e3f060825dab8f6e1659d/src/__testUtils__/kitchenSinkQuery.ts\n"Query description"\nquery queryName(\n  "Very complex variable"\n  $foo: ComplexType\n  $site: Site = MOBILE\n) @onQuery {\n  whoever123is: node(id: [123, 456]) {\n    id\n    ... on User @onInlineFragment {\n      field2 {\n        id\n        alias: field1(first: 10, after: $foo) @include(if: $foo) {\n          id\n          ...frag @onFragmentSpread\n        }\n      }\n    }\n    ... @skip(unless: $foo) {\n      id\n    }\n    ... {\n      id\n    }\n  }\n}\n\nmutation likeStory @onMutation {\n  like(story: 123) @onField {\n    story {\n      id @onField\n    }\n  }\n}\n\nsubscription StoryLikeSubscription(\n  $input: StoryLikeSubscribeInput @onVariableDefinition\n) @onSubscription {\n  storyLikeSubscribe(input: $input) {\n    story {\n      likers {\n        count\n      }\n      likeSentence {\n        text\n      }\n    }\n  }\n}\n\n"""\nFragment description\n"""\nfragment frag on Friend @onFragmentDefinition {\n  foo(\n    size: $size\n    bar: $b\n    obj: {\n      key: "value"\n      block: """\n      block string uses \\"""\n      """\n    }\n  )\n}\n\n{\n  unnamed(truthy: true, falsy: false, nullish: null)\n  query\n}\n\nquery {\n  __typename\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="kitchen-sink-2.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_schema_kitchen_sink_graphql(self, prettier_binary):
        """Test: schema-kitchen-sink.graphql"""
        input_code = '# Copyright (c) 2015-present, Facebook, Inc.\n#\n# This source code is licensed under the MIT license found in the\n# LICENSE file in the root directory of this source tree.\n\nschema {\n  query: QueryType\n  mutation: MutationType\n}\n\nextend schema @directive {\n  subscription: Subscription\n}\n\n"""\nThis is a description\nof the `Foo` type.\n"""\ntype Foo implements Bar {\n  one: Type\n  two(argument: InputType!): Type\n  three(argument: InputType, other: String): Int\n  four(argument: String = "string"): String\n  five(argument: [String] = ["string", "string"]): String\n  six(argument: InputType = {key: "value"}): Type\n  seven(argument: Int = null): Type\n}\n\ntype AnnotatedObject @onObject(arg: "value") {\n  annotatedField(arg: Type = "default" @onArg): Type @onField\n}\n\ntype UndefinedType\n\nextend type Foo {\n  seven(argument: [String]): Type\n}\n\nextend type Foo @onType\n\n"""\nThis is a description\n"""\ninterface Bar {\n  one: Type\n  four(argument: String = "string"): String\n}\n\ninterface AnnotatedInterface @onInterface {\n  annotatedField(arg: Type @onArg): Type @onField\n}\n\ninterface UndefinedInterface\n\nextend interface Bar {\n  two(argument: InputType!): Type\n}\n\nextend interface Bar @onInterface\n\nunion Feed = Story | Article | Advert\n\nunion AnnotatedUnion @onUnion = A | B\n\nunion AnnotatedUnionTwo @onUnion = | A | B\n\nunion UndefinedUnion\n\nextend union Feed = Photo | Video\n\nextend union Feed @onUnion\n\nscalar CustomScalar\n\nscalar AnnotatedScalar @onScalar\n\nextend scalar CustomScalar @onScalar\n\nenum Site {\n  DESKTOP\n  MOBILE\n}\n\nenum AnnotatedEnum @onEnum {\n  ANNOTATED_VALUE @onEnumValue\n  OTHER_VALUE\n}\n\nenum UndefinedEnum\n\nextend enum Site {\n  VR\n}\n\nextend enum Site @onEnum\n\ninput InputType {\n  key: String!\n  answer: Int = 42\n}\n\ninput AnnotatedInput @onInputObject {\n  annotatedField: Type @onField\n}\n\ninput UndefinedInput\n\nextend input InputType {\n  other: Float = 1.23e4\n}\n\nextend input InputType @onInputObject\n\ndirective @skip(if: Boolean!) on FIELD | FRAGMENT_SPREAD | INLINE_FRAGMENT\n\ndirective @include(if: Boolean!)\n  on FIELD\n   | FRAGMENT_SPREAD\n   | INLINE_FRAGMENT\n\ndirective @include2(if: Boolean!) on\n  | FIELD\n  | FRAGMENT_SPREAD\n  | INLINE_FRAGMENT\n'
        expected = '# Copyright (c) 2015-present, Facebook, Inc.\n#\n# This source code is licensed under the MIT license found in the\n# LICENSE file in the root directory of this source tree.\n\nschema {\n  query: QueryType\n  mutation: MutationType\n}\n\nextend schema @directive {\n  subscription: Subscription\n}\n\n"""\nThis is a description\nof the `Foo` type.\n"""\ntype Foo implements Bar {\n  one: Type\n  two(argument: InputType!): Type\n  three(argument: InputType, other: String): Int\n  four(argument: String = "string"): String\n  five(argument: [String] = ["string", "string"]): String\n  six(argument: InputType = { key: "value" }): Type\n  seven(argument: Int = null): Type\n}\n\ntype AnnotatedObject @onObject(arg: "value") {\n  annotatedField(arg: Type = "default" @onArg): Type @onField\n}\n\ntype UndefinedType\n\nextend type Foo {\n  seven(argument: [String]): Type\n}\n\nextend type Foo @onType\n\n"""\nThis is a description\n"""\ninterface Bar {\n  one: Type\n  four(argument: String = "string"): String\n}\n\ninterface AnnotatedInterface @onInterface {\n  annotatedField(arg: Type @onArg): Type @onField\n}\n\ninterface UndefinedInterface\n\nextend interface Bar {\n  two(argument: InputType!): Type\n}\n\nextend interface Bar @onInterface\n\nunion Feed = Story | Article | Advert\n\nunion AnnotatedUnion @onUnion = A | B\n\nunion AnnotatedUnionTwo @onUnion = A | B\n\nunion UndefinedUnion\n\nextend union Feed = Photo | Video\n\nextend union Feed @onUnion\n\nscalar CustomScalar\n\nscalar AnnotatedScalar @onScalar\n\nextend scalar CustomScalar @onScalar\n\nenum Site {\n  DESKTOP\n  MOBILE\n}\n\nenum AnnotatedEnum @onEnum {\n  ANNOTATED_VALUE @onEnumValue\n  OTHER_VALUE\n}\n\nenum UndefinedEnum\n\nextend enum Site {\n  VR\n}\n\nextend enum Site @onEnum\n\ninput InputType {\n  key: String!\n  answer: Int = 42\n}\n\ninput AnnotatedInput @onInputObject {\n  annotatedField: Type @onField\n}\n\ninput UndefinedInput\n\nextend input InputType {\n  other: Float = 1.23e4\n}\n\nextend input InputType @onInputObject\n\ndirective @skip(if: Boolean!) on FIELD | FRAGMENT_SPREAD | INLINE_FRAGMENT\n\ndirective @include(if: Boolean!) on FIELD | FRAGMENT_SPREAD | INLINE_FRAGMENT\n\ndirective @include2(if: Boolean!) on FIELD | FRAGMENT_SPREAD | INLINE_FRAGMENT\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="schema-kitchen-sink.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestLists:
    """Tests for lists formatting."""

    def test_0000_lists_graphql(self, prettier_binary):
        """Test: lists.graphql"""
        input_code = '{\n  shortWithList(list: [1, 2, 3])\n  longWithList(list: ["hello world this is a very long string!","hello world this is a very long string!", "hello world this is a very long string!"])\n}\n'
        expected = '{\n  shortWithList(list: [1, 2, 3])\n  longWithList(\n    list: [\n      "hello world this is a very long string!"\n      "hello world this is a very long string!"\n      "hello world this is a very long string!"\n    ]\n  )\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="lists.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestNewline:
    """Tests for newline formatting."""

    def test_0000_directive_decl_graphql(self, prettier_binary):
        """Test: directive_decl.graphql"""
        input_code = 'directive @dir(\n  # comment\n  arg1: String\n\n\n  # comment\n  arg2: String\n  arg3: String\n\n) on QUERY\n'
        expected = 'directive @dir(\n  # comment\n  arg1: String\n\n  # comment\n  arg2: String\n  arg3: String\n) on QUERY\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="directive_decl.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_directives_graphql(self, prettier_binary):
        """Test: directives.graphql"""
        input_code = 'query MyQuery @directive(\n  arg: 5\n\n  # comment\n  arg2: 10\n\n) {\n  field @skip(\n    if: true\n\n    # comment\n    cursor: 10\n\n  ) @nope\n  otherField\n  ...fragmentSpread, @include(if: ["this isn\'t even a boolean", "wow, that\'s really odd",,,,,])\n}\n'
        expected = 'query MyQuery\n@directive(\n  arg: 5\n\n  # comment\n  arg2: 10\n) {\n  field\n    @skip(\n      if: true\n\n      # comment\n      cursor: 10\n    )\n    @nope\n  otherField\n  ...fragmentSpread\n    @include(if: ["this isn\'t even a boolean", "wow, that\'s really odd"])\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="directives.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_enum_graphql(self, prettier_binary):
        """Test: enum.graphql"""
        input_code = 'enum State {\n  # pending state\n  PENDING\n\n  # visible states\n  VISIBLE\n  INVISIBLE\n\n  # archive state\n  ARCHIVED\n}\n'
        expected = 'enum State {\n  # pending state\n  PENDING\n\n  # visible states\n  VISIBLE\n  INVISIBLE\n\n  # archive state\n  ARCHIVED\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="enum.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_fields_graphql(self, prettier_binary):
        """Test: fields.graphql"""
        input_code = 'query MyFirstQuery {\n  # comment\n  field {\n\n    subfield\n\n    # comment\n    subfield\n\n  }\n\n  field\n  #comment\n  field\n\n}\n\nmutation MyFirstMutation {\n\n  # comment\n  name\n\n  comment # comment\n  kind\n\n}\n\nsubscription MySubscription {\n\n  name\n\n  comment\n  kind\n\n}\n'
        expected = 'query MyFirstQuery {\n  # comment\n  field {\n    subfield\n\n    # comment\n    subfield\n  }\n\n  field\n  #comment\n  field\n}\n\nmutation MyFirstMutation {\n  # comment\n  name\n\n  comment # comment\n  kind\n}\n\nsubscription MySubscription {\n  name\n\n  comment\n  kind\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="fields.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_input_graphql(self, prettier_binary):
        """Test: input.graphql"""
        input_code = 'input Params {\n  # Id\n  id: ID\n\n  # Name\n  name: String\n\n}\n'
        expected = 'input Params {\n  # Id\n  id: ID\n\n  # Name\n  name: String\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="input.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0005_interface_graphql(self, prettier_binary):
        """Test: interface.graphql"""
        input_code = 'interface Actor {\n  # Id\n  id: ID\n\n  # Actor fields\n  name: String\n  kind: String\n\n}\n'
        expected = 'interface Actor {\n  # Id\n  id: ID\n\n  # Actor fields\n  name: String\n  kind: String\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="interface.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0006_object_type_def_graphql(self, prettier_binary):
        """Test: object_type_def.graphql"""
        input_code = 'type Artist implements Node& Entity {\n  # The ID of an object\n  id: ID!\n\n  # The MBID of the entity.\n  mbid: MBID!\n\n  # A list of recordings linked to this entity.\n  recordings(after: String, first: Int): RecordingConnection\n\n  # A list of releases linked to this entity.\n  releases(\n    # Filter by one or more release group types.\n    type: [ReleaseGroupType]\n\n    # Filter by one or more release statuses.\n    status: [ReleaseStatus]\n    after: String\n    first: Int\n  ): ReleaseConnection\n\n}\n'
        expected = 'type Artist implements Node & Entity {\n  # The ID of an object\n  id: ID!\n\n  # The MBID of the entity.\n  mbid: MBID!\n\n  # A list of recordings linked to this entity.\n  recordings(after: String, first: Int): RecordingConnection\n\n  # A list of releases linked to this entity.\n  releases(\n    # Filter by one or more release group types.\n    type: [ReleaseGroupType]\n\n    # Filter by one or more release statuses.\n    status: [ReleaseStatus]\n    after: String\n    first: Int\n  ): ReleaseConnection\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="object_type_def.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0007_schema_graphql(self, prettier_binary):
        """Test: schema.graphql"""
        input_code = '# Schema\nschema {\n  # Query and Mutation\n  query: Root\n  mutation: Mutation\n\n  # Subscription\n  subscription: Subscription\n\n}\n'
        expected = '# Schema\nschema {\n  # Query and Mutation\n  query: Root\n  mutation: Mutation\n\n  # Subscription\n  subscription: Subscription\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="schema.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestObjects:
    """Tests for objects formatting."""

    def test_0000_objects_graphql(self, prettier_binary):
        """Test: objects.graphql"""
        input_code = '{\n  shortWithObj(obj: { hello: "world", x: 5 })\n  multilineObj(obj: {\n    hello: "world",\n    x: 5\n  })\n  longWithObj(obj: { ,,longString: "hello world this is a very long string!", list: [1, 2, 3, 4, 5, 6, 7] })\n  emptyObj(arg: {})\n}\n'
        expected = '{\n  shortWithObj(obj: { hello: "world", x: 5 })\n  multilineObj(obj: { hello: "world", x: 5 })\n  longWithObj(\n    obj: {\n      longString: "hello world this is a very long string!"\n      list: [1, 2, 3, 4, 5, 6, 7]\n    }\n  )\n  emptyObj(arg: {})\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="objects.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestPrettier_Ignore:
    """Tests for prettier-ignore formatting."""

    def test_0000_prettier_ignore_comment_graphql(self, prettier_binary):
        """Test: prettier-ignore-comment.graphql"""
        input_code = '{\n  # prettier-ignore\n  hero {\n       name\n    height\n  }\n}\n'
        expected = '{\n  # prettier-ignore\n  hero {\n       name\n    height\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="prettier-ignore-comment.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestRange:
    """Tests for range formatting."""

    def test_0000_issue2296_graphql(self, prettier_binary):
        """Test: issue2296.graphql"""
        input_code = '{NPC{life}}\n'
        expected = '{\n  NPC {\n    life\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="issue2296.graphql", rangeEnd=3
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestScalar:
    """Tests for scalar formatting."""

    def test_0000_scalar_graphql(self, prettier_binary):
        """Test: scalar.graphql"""
        input_code = 'scalar Color @deprecated\n'
        expected = 'scalar Color @deprecated\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="scalar.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestSchema:
    """Tests for schema formatting."""

    def test_0000_schema_graphql(self, prettier_binary):
        """Test: schema.graphql"""
        input_code = '"""Schema definition description"""\nschema {\n  query: Root\n  mutation: Mutation\n  subscription: Subscription\n}\n\nextend schema { subscription: Subscription }\n\n# `SchemaExtension`s don\'t require any operation types and doesn\'t print\n# curlies in their abscence.\nextend schema\n  @directive\n'
        expected = '"""\nSchema definition description\n"""\nschema {\n  query: Root\n  mutation: Mutation\n  subscription: Subscription\n}\n\nextend schema {\n  subscription: Subscription\n}\n\n# `SchemaExtension`s don\'t require any operation types and doesn\'t print\n# curlies in their abscence.\nextend schema @directive\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="schema.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestString:
    """Tests for string formatting."""

    def test_0000_description_graphql(self, prettier_binary):
        """Test: description.graphql"""
        input_code = '""" Customer """\ntype Person {name: String}\n\n""" Customer """\ntype Person {name: String}\n\n"""\n\n    Customer\n\n\n"""\ntype Person {name: String}\n\n""""""\ntype Person {name: String}\n\n"""    """\ntype Person {name: String}\n\n"""\n    1\n  2\n"""\ntype Person {name: String}\n\n\n"""\n\n\nEmpty lines before\n"""\ntype Person {name: String}\n\n"""\nEmpty lines after\n\n\n"""\ntype Person {name: String}\n\n"""\n\n\nEmpty lines around\n\n\n"""\ntype Person {name: String}\n\n"""\nFirst line\n\nSecond Line\n"""\ntype Person {name: String}\n\n"""\n\n\nFirst line\n\nSecond Line\n"""\ntype Person {name: String}\n\n"""\nFirst line\n\nSecond Line\n\n\n"""\ntype Person {name: String}\n'
        expected = '"""\nCustomer\n"""\ntype Person {\n  name: String\n}\n\n"""\nCustomer\n"""\ntype Person {\n  name: String\n}\n\n"""\nCustomer\n"""\ntype Person {\n  name: String\n}\n\n"""\n"""\ntype Person {\n  name: String\n}\n\n"""\n"""\ntype Person {\n  name: String\n}\n\n"""\n  1\n2\n"""\ntype Person {\n  name: String\n}\n\n"""\nEmpty lines before\n"""\ntype Person {\n  name: String\n}\n\n"""\nEmpty lines after\n"""\ntype Person {\n  name: String\n}\n\n"""\nEmpty lines around\n"""\ntype Person {\n  name: String\n}\n\n"""\nFirst line\n\nSecond Line\n"""\ntype Person {\n  name: String\n}\n\n"""\nFirst line\n\nSecond Line\n"""\ntype Person {\n  name: String\n}\n\n"""\nFirst line\n\nSecond Line\n"""\ntype Person {\n  name: String\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="description.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_string_graphql(self, prettier_binary):
        """Test: string.graphql"""
        input_code = 'query X($a: Int) @relay(meta: "{\\"lowPri\\": true}") { a }\n\n"""abc"""\ntype T {\n  a: Int\n}\n\n"""\nabc\n"""\ntype T {\n  a: Int\n}\n\n"""\n  a\n    b\n      c\n         """\ntype T { a: Int }\n\ntype Foo {\n"""\nThis is a description\nof the `one` field.\n"""\n  one: Type\n}\n\ntype Foo {\nq("docs" field: String): Type\nq("A long string of description of the field parameter to make this break" field: String): Type\nq("""docs""" field: String): Type\n}\n\nenum Enum {\n"""\nDescription of `one`\n"""\none\n}\n\ninput Input {\n"""\nDescription of `one`\n"""\none: string\n}\n\n{\n  foo(input: {multiline: "ab\\ncd"}) { id }\n}\n\n{\n  foo(input: {multiline: """    foo    """}) { id }\n}\n\n{\n  foo(input: {multiline: """    """}) { id }\n}\n'
        expected = 'query X($a: Int) @relay(meta: "{\\"lowPri\\": true}") {\n  a\n}\n\n"""\nabc\n"""\ntype T {\n  a: Int\n}\n\n"""\nabc\n"""\ntype T {\n  a: Int\n}\n\n"""\na\n  b\n    c\n"""\ntype T {\n  a: Int\n}\n\ntype Foo {\n  """\n  This is a description\n  of the `one` field.\n  """\n  one: Type\n}\n\ntype Foo {\n  q("docs" field: String): Type\n  q(\n    "A long string of description of the field parameter to make this break"\n    field: String\n  ): Type\n  q(\n    """\n    docs\n    """\n    field: String\n  ): Type\n}\n\nenum Enum {\n  """\n  Description of `one`\n  """\n  one\n}\n\ninput Input {\n  """\n  Description of `one`\n  """\n  one: string\n}\n\n{\n  foo(input: { multiline: "ab\\ncd" }) {\n    id\n  }\n}\n\n{\n  foo(\n    input: {\n      multiline: """\n      foo\n      """\n    }\n  ) {\n    id\n  }\n}\n\n{\n  foo(\n    input: {\n      multiline: """\n      """\n    }\n  ) {\n    id\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="string.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTrailing_Comma:
    """Tests for trailing-comma formatting."""

    def test_0000_trailing_graphql(self, prettier_binary):
        """Test: trailing.graphql"""
        input_code = 'query Query(\n  $pageID: ID!\n  $scale: Float\n  $PROJECT_UNIT_PROFILE_PICTURE_SIZE: Int\n  $PROJECT_UNIT_CARD_SIZE: Int\n) @argumentDefinitions(\n    count: {type: "Int", defaultValue: 20, someSuperSuperSuperSuperLongType: 301}\n    test: [{type: "Int", defaultValue: 20, someSuperSuperSuperSuperLongType: 301}]\n  ) {\n  cover_photo {\n    image(\n      width: $PROJECT_UNIT_CARD_SIZE,\n      height: $PROJECT_UNIT_CARD_SIZE,\n      sizing: "cover-fill",\n      scale: $scale,\n    ) {\n      uri\n    }\n  }\n}\n'
        expected = 'query Query(\n  $pageID: ID!\n  $scale: Float\n  $PROJECT_UNIT_PROFILE_PICTURE_SIZE: Int\n  $PROJECT_UNIT_CARD_SIZE: Int\n)\n@argumentDefinitions(\n  count: {\n    type: "Int"\n    defaultValue: 20\n    someSuperSuperSuperSuperLongType: 301\n  }\n  test: [\n    { type: "Int", defaultValue: 20, someSuperSuperSuperSuperLongType: 301 }\n  ]\n) {\n  cover_photo {\n    image(\n      width: $PROJECT_UNIT_CARD_SIZE\n      height: $PROJECT_UNIT_CARD_SIZE\n      sizing: "cover-fill"\n      scale: $scale\n    ) {\n      uri\n    }\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="trailing.graphql", trailingComma="all"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_trailing_graphql(self, prettier_binary):
        """Test: trailing.graphql"""
        input_code = 'query Query(\n  $pageID: ID!\n  $scale: Float\n  $PROJECT_UNIT_PROFILE_PICTURE_SIZE: Int\n  $PROJECT_UNIT_CARD_SIZE: Int\n) @argumentDefinitions(\n    count: {type: "Int", defaultValue: 20, someSuperSuperSuperSuperLongType: 301}\n    test: [{type: "Int", defaultValue: 20, someSuperSuperSuperSuperLongType: 301}]\n  ) {\n  cover_photo {\n    image(\n      width: $PROJECT_UNIT_CARD_SIZE,\n      height: $PROJECT_UNIT_CARD_SIZE,\n      sizing: "cover-fill",\n      scale: $scale,\n    ) {\n      uri\n    }\n  }\n}\n'
        expected = 'query Query(\n  $pageID: ID!\n  $scale: Float\n  $PROJECT_UNIT_PROFILE_PICTURE_SIZE: Int\n  $PROJECT_UNIT_CARD_SIZE: Int\n)\n@argumentDefinitions(\n  count: {\n    type: "Int"\n    defaultValue: 20\n    someSuperSuperSuperSuperLongType: 301\n  }\n  test: [\n    { type: "Int", defaultValue: 20, someSuperSuperSuperSuperLongType: 301 }\n  ]\n) {\n  cover_photo {\n    image(\n      width: $PROJECT_UNIT_CARD_SIZE\n      height: $PROJECT_UNIT_CARD_SIZE\n      sizing: "cover-fill"\n      scale: $scale\n    ) {\n      uri\n    }\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="trailing.graphql", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_trailing_graphql(self, prettier_binary):
        """Test: trailing.graphql"""
        input_code = 'query Query(\n  $pageID: ID!\n  $scale: Float\n  $PROJECT_UNIT_PROFILE_PICTURE_SIZE: Int\n  $PROJECT_UNIT_CARD_SIZE: Int\n) @argumentDefinitions(\n    count: {type: "Int", defaultValue: 20, someSuperSuperSuperSuperLongType: 301}\n    test: [{type: "Int", defaultValue: 20, someSuperSuperSuperSuperLongType: 301}]\n  ) {\n  cover_photo {\n    image(\n      width: $PROJECT_UNIT_CARD_SIZE,\n      height: $PROJECT_UNIT_CARD_SIZE,\n      sizing: "cover-fill",\n      scale: $scale,\n    ) {\n      uri\n    }\n  }\n}\n'
        expected = 'query Query(\n  $pageID: ID!\n  $scale: Float\n  $PROJECT_UNIT_PROFILE_PICTURE_SIZE: Int\n  $PROJECT_UNIT_CARD_SIZE: Int\n)\n@argumentDefinitions(\n  count: {\n    type: "Int"\n    defaultValue: 20\n    someSuperSuperSuperSuperLongType: 301\n  }\n  test: [\n    { type: "Int", defaultValue: 20, someSuperSuperSuperSuperLongType: 301 }\n  ]\n) {\n  cover_photo {\n    image(\n      width: $PROJECT_UNIT_CARD_SIZE\n      height: $PROJECT_UNIT_CARD_SIZE\n      sizing: "cover-fill"\n      scale: $scale\n    ) {\n      uri\n    }\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="trailing.graphql", trailingComma="none"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestUnion_Types:
    """Tests for union-types formatting."""

    def test_0000_union_types_graphql(self, prettier_binary):
        """Test: union_types.graphql"""
        input_code = 'union myUnion = ATypeName | ASecondTypeName\n\nunion tooLongNameeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee = A | B\n\nunion mySecondUnion = ATypeName | ASecondTypeName | AThirdTypeName\n\nunion myThirdUnion = AVeryVeryVeryLongNamedTypeName | ASecondVeryVeryVeryLongedNameTypeName \n\nunion longUnion = A | B | C | D | E | F | G | H | I | J | K | L |  A | B | C | D | E | F | G | H | I | J | K | L\n\nunion SearchResult = Conference| Festival | Concert | Venue | Conference| Festival | Concert | Venue\n\n# comment\n# comment2\nunion union = B | C | D'
        expected = 'union myUnion = ATypeName | ASecondTypeName\n\nunion tooLongNameeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee =\n  | A\n  | B\n\nunion mySecondUnion = ATypeName | ASecondTypeName | AThirdTypeName\n\nunion myThirdUnion =\n  | AVeryVeryVeryLongNamedTypeName\n  | ASecondVeryVeryVeryLongedNameTypeName\n\nunion longUnion =\n  | A\n  | B\n  | C\n  | D\n  | E\n  | F\n  | G\n  | H\n  | I\n  | J\n  | K\n  | L\n  | A\n  | B\n  | C\n  | D\n  | E\n  | F\n  | G\n  | H\n  | I\n  | J\n  | K\n  | L\n\nunion SearchResult =\n  | Conference\n  | Festival\n  | Concert\n  | Venue\n  | Conference\n  | Festival\n  | Concert\n  | Venue\n\n# comment\n# comment2\nunion union = B | C | D\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="union_types.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestVariable_Definitions:
    """Tests for variable-definitions formatting."""

    def test_0000_variable_definitions_graphql(self, prettier_binary):
        """Test: variable_definitions.graphql"""
        input_code = 'query short($foo:ComplexType, $site   : Site =         MOBILE,     $nonNull: Int!) {\n  hello\n}\n\nquery long($foo: ComplexType, $site: Float = 124241.12312,\n$bar: String = "Long string here", $arg: String = "Hello world!",,,,,\n$nonNull: String!) {\n  hello\n}\n\nquery lists($foo: [Int  ], $bar:    [Int!], $arg: [ Int! ]!) {\n  ok\n}\n\nquery listslong($foo: [String  ], $bar:    [String!], $arg: [ Int! ]!, $veryLongName: [ Int! ]) {\n  ok\n}\n\nquery withvariabledirective($foo:   Int   @directive) {\n  ok\n}\n\nquery withvariabledirectives($foo:   Int   @directive   @another) {\n  ok\n}\n'
        expected = 'query short($foo: ComplexType, $site: Site = MOBILE, $nonNull: Int!) {\n  hello\n}\n\nquery long(\n  $foo: ComplexType\n  $site: Float = 124241.12312\n  $bar: String = "Long string here"\n  $arg: String = "Hello world!"\n  $nonNull: String!\n) {\n  hello\n}\n\nquery lists($foo: [Int], $bar: [Int!], $arg: [Int!]!) {\n  ok\n}\n\nquery listslong(\n  $foo: [String]\n  $bar: [String!]\n  $arg: [Int!]!\n  $veryLongName: [Int!]\n) {\n  ok\n}\n\nquery withvariabledirective($foo: Int @directive) {\n  ok\n}\n\nquery withvariabledirectives($foo: Int @directive @another) {\n  ok\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="graphql",
            print_width=80, stdin_file_path="variable_definitions.graphql"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


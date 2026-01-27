"""
Integration tests for Prettier yaml formatting.

Auto-generated from Prettier snapshot tests.
Total: 50 tests
"""

import subprocess
import pytest


class TestBlock_Folded:
    """Tests for block-folded formatting."""

    def test_0000_newline_unaligned_yml(self, prettier_binary):
        """Test: newline-unaligned.yml"""
        input_code = '>\n  1\n  2\n    3\n    4\n  5\n  6\n\n  1\n  2\n    3\n    4\n  5\n  6\n\n\n  1\n  2\n    3\n    4\n  5\n  6\n\n  1\n  2\n\n    3\n    4\n\n  5\n  6\n'
        expected = '>\n  1 2\n    3\n    4\n  5 6\n\n  1 2\n    3\n    4\n  5 6\n\n\n  1 2\n    3\n    4\n  5 6\n\n  1 2\n\n    3\n    4\n\n  5 6\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="newline-unaligned.yml", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestBlock_Literal:
    """Tests for block-literal formatting."""

    def test_0000_middle_comments_yml(self, prettier_binary):
        """Test: middle-comments.yml"""
        input_code = '!!str # comment 1\n# comment 2\n|\n  123\n'
        expected = '!!str\n# comment 1\n# comment 2\n|\n  123\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="middle-comments.yml", proseWrap="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestComment:
    """Tests for comment formatting."""

    def test_0000_issue_16074_yml(self, prettier_binary):
        """Test: issue-16074.yml"""
        input_code = '---\nmyDict: {}\n  # exampleKey1: value\n  # exampleKey2: value\n\nmyList: []\n  # - name: example\n  #   value: example\n\nmyOtherMap:\n  1: example\n  2: example\n  # 3: example\n\nmyOtherList:\n  - example1\n  - example2\n  # - example3\n'
        expected = '---\nmyDict: {}\n  # exampleKey1: value\n  # exampleKey2: value\n\nmyList: []\n  # - name: example\n  #   value: example\n\nmyOtherMap:\n  1: example\n  2: example\n  # 3: example\n\nmyOtherList:\n  - example1\n  - example2\n  # - example3\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="issue-16074.yml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestFlow_Mapping:
    """Tests for flow-mapping formatting."""

    def test_0000_alias_key_yml(self, prettier_binary):
        """Test: alias-key.yml"""
        input_code = '{&123 foo, *123 : 456}\n'
        expected = '{ &123 foo, *123 : 456 }\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="alias-key.yml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_empty_yml(self, prettier_binary):
        """Test: empty.yml"""
        input_code = '{}\n'
        expected = '{}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="empty.yml", tabWidth=4
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_long_value_yml(self, prettier_binary):
        """Test: long-value.yml"""
        input_code = '{1: longlonglonglonglonglonglonglonglonglonglonglonglonglonglonglong,2: longlonglonglonglonglonglonglonglonglonglonglonglonglonglonglong,3: longlonglonglonglonglonglonglonglonglonglonglonglonglonglonglong}\n'
        expected = '{\n  1: longlonglonglonglonglonglonglonglonglonglonglonglonglonglonglong,\n  2: longlonglonglonglonglonglonglonglonglonglonglonglonglonglonglong,\n  3: longlonglonglonglonglonglonglonglonglonglonglonglonglonglonglong,\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="long-value.yml", bracketSpacing=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_short_key_yml(self, prettier_binary):
        """Test: short-key.yml"""
        input_code = '{? 1,? 2,? 3}\n'
        expected = '{ 1, 2, 3 }\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="short-key.yml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestFlow_Sequence:
    """Tests for flow-sequence formatting."""

    def test_0000_alias_key_yml(self, prettier_binary):
        """Test: alias-key.yml"""
        input_code = '[&123 foo, *123 : 456]\n'
        expected = '[&123 foo, *123 : 456]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="alias-key.yml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_empty_yml(self, prettier_binary):
        """Test: empty.yml"""
        input_code = '[]\n'
        expected = '[]\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="empty.yml", tabWidth=4
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestInsert_Pragma:
    """Tests for insert-pragma formatting."""

    def test_0000_with_pragma_yml(self, prettier_binary):
        """Test: with-pragma.yml"""
        input_code = '# @prettier\n\n    123\n'
        expected = '# @prettier\n\n123\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="with-pragma.yml", insertPragma=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestMapping:
    """Tests for mapping formatting."""

    def test_0000_common_yml(self, prettier_binary):
        """Test: common.yml"""
        input_code = 'key1: value\nkey2: longlonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglong\n'
        expected = 'key1: value\nkey2: longlonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglonglong\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="common.yml", tabWidth=4
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_quote_key_yml(self, prettier_binary):
        """Test: quote-key.yml"""
        input_code = '"a": 123\n\'b\': 123\n'
        expected = '"a": 123\n"b": 123\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="quote-key.yml", tabWidth=4
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestPlain:
    """Tests for plain formatting."""

    def test_0000_middle_comment_yml(self, prettier_binary):
        """Test: middle-comment.yml"""
        input_code = '!!str # comment\nhello\n'
        expected = '!!str # comment\nhello\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="middle-comment.yml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestPrettier_Ignore:
    """Tests for prettier-ignore formatting."""

    def test_0000_trailing_comment_yml(self, prettier_binary):
        """Test: trailing-comment.yml"""
        input_code = 'abc:     123 # hello\n# prettier-ignore\ndef:     456 # hello\n'
        expected = 'abc: 123 # hello\n# prettier-ignore\ndef:     456 # hello\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="trailing-comment.yml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestRequire_Pragma:
    """Tests for require-pragma formatting."""

    def test_0000_with_pragma_yml(self, prettier_binary):
        """Test: with-pragma.yml"""
        input_code = '# @prettier\n\n    123\n'
        expected = '# @prettier\n\n123\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="with-pragma.yml", requirePragma=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestSequence:
    """Tests for sequence formatting."""

    def test_0000_items_yml(self, prettier_binary):
        """Test: items.yml"""
        input_code = '- 123\n- 456\n- 789\n'
        expected = '- 123\n- 456\n- 789\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="items.yml", tabWidth=4
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestSpec:
    """Tests for spec formatting."""

    def test_0000_anchors_in_mapping_yml(self, prettier_binary):
        """Test: anchors-in-mapping.yml"""
        input_code = '&a a: b\nc: &d d\n'
        expected = '&a a: b\nc: &d d\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="anchors-in-mapping.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_block_scalar_strip_yml(self, prettier_binary):
        """Test: block-scalar-strip.yml"""
        input_code = '|-\n ab\n \n \n...\n'
        expected = '|-\n  ab\n...\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="block-scalar-strip.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_empty_lines_between_mapping_elements_yml(self, prettier_binary):
        """Test: empty-lines-between-mapping-elements.yml"""
        input_code = '1: 2\n\n\n3: 4\n'
        expected = '1: 2\n\n3: 4\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="empty-lines-between-mapping-elements.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_folded_block_scalar_yml(self, prettier_binary):
        """Test: folded-block-scalar.yml"""
        input_code = '>\n ab\n cd\n \n ef\n\n\n gh\n'
        expected = '>\n  ab\n  cd\n\n  ef\n\n\n  gh\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="folded-block-scalar.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_multiline_plain_scalar_with_empty_line_yml(self, prettier_binary):
        """Test: multiline-plain-scalar-with-empty-line.yml"""
        input_code = '---\nplain: a\n b\n\n c\n'
        expected = '---\nplain: a\n  b\n\n  c\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="multiline-plain-scalar-with-empty-line.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0005_non_specific_tags_on_scalars_yml(self, prettier_binary):
        """Test: non-specific-tags-on-scalars.yml"""
        input_code = '- plain\n- "double quoted"\n- \'single quoted\'\n- >\n  block\n- plain again\n'
        expected = '- plain\n- "double quoted"\n- "single quoted"\n- >\n  block\n- plain again\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="non-specific-tags-on-scalars.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0006_single_entry_block_sequence_yml(self, prettier_binary):
        """Test: single-entry-block-sequence.yml"""
        input_code = '- foo\n'
        expected = '- foo\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="single-entry-block-sequence.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0007_spec_example_2_9_single_document_with_two_comments_yml(self, prettier_binary):
        """Test: spec-example-2-9-single-document-with-two-comments.yml"""
        input_code = '---\nhr: # 1998 hr ranking\n  - Mark McGwire\n  - Sammy Sosa\nrbi:\n  # 1998 rbi ranking\n  - Sammy Sosa\n  - Ken Griffey\n'
        expected = '---\nhr: # 1998 hr ranking\n  - Mark McGwire\n  - Sammy Sosa\nrbi:\n  # 1998 rbi ranking\n  - Sammy Sosa\n  - Ken Griffey\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="spec-example-2-9-single-document-with-two-comments.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0008_spec_example_2_23_various_explicit_tags_yml(self, prettier_binary):
        """Test: spec-example-2-23-various-explicit-tags.yml"""
        input_code = '---\nnot-date: !!str 2002-04-28\n\npicture: !!binary |\n R0lGODlhDAAMAIQAAP//9/X\n 17unp5WZmZgAAAOfn515eXv\n Pz7Y6OjuDg4J+fn5OTk6enp\n 56enmleECcgggoBADs=\n\napplication specific tag: !something |\n The semantics of the tag\n above may be different for\n different documents.\n'
        expected = '---\nnot-date: !!str 2002-04-28\n\npicture: !!binary |\n  R0lGODlhDAAMAIQAAP//9/X\n  17unp5WZmZgAAAOfn515eXv\n  Pz7Y6OjuDg4J+fn5OTk6enp\n  56enmleECcgggoBADs=\n\napplication specific tag: !something |\n  The semantics of the tag\n  above may be different for\n  different documents.\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="spec-example-2-23-various-explicit-tags.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0009_spec_example_5_7_block_scalar_indicators_yml(self, prettier_binary):
        """Test: spec-example-5-7-block-scalar-indicators.yml"""
        input_code = 'literal: |\n  some\n  text\nfolded: >\n  some\n  text\n'
        expected = 'literal: |\n  some\n  text\nfolded: >\n  some\n  text\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="spec-example-5-7-block-scalar-indicators.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0010_spec_example_6_7_block_folding_yml(self, prettier_binary):
        """Test: spec-example-6-7-block-folding.yml"""
        input_code = '>\n  foo \n \n  \t bar\n\n  baz\n'
        expected = '>\n  foo \n\n  \t bar\n\n  baz\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="spec-example-6-7-block-folding.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0011_spec_example_6_19_secondary_tag_handle_yml(self, prettier_binary):
        """Test: spec-example-6-19-secondary-tag-handle.yml"""
        input_code = '%TAG !! tag:example.com,2000:app/\n---\n!!int 1 - 3 # Interval, not integer\n'
        expected = '%TAG !! tag:example.com,2000:app/\n---\n!!int 1 - 3 # Interval, not integer\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="spec-example-6-19-secondary-tag-handle.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0012_spec_example_7_2_empty_content_yml(self, prettier_binary):
        """Test: spec-example-7-2-empty-content.yml"""
        input_code = '{\n  foo : !!str,\n  !!str : bar,\n}\n'
        expected = '{ foo: !!str , !!str : bar }\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="spec-example-7-2-empty-content.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0013_spec_example_7_12_plain_lines_yml(self, prettier_binary):
        """Test: spec-example-7-12-plain-lines.yml"""
        input_code = '1st non-empty\n\n 2nd non-empty \n\t3rd non-empty\n'
        expected = '1st non-empty\n\n2nd non-empty\n3rd non-empty\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="spec-example-7-12-plain-lines.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0014_spec_example_7_23_flow_content_yml(self, prettier_binary):
        """Test: spec-example-7-23-flow-content.yml"""
        input_code = '- [ a, b ]\n- { a: b }\n- "a"\n- \'b\'\n- c\n'
        expected = '- [a, b]\n- { a: b }\n- "a"\n- "b"\n- c\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="spec-example-7-23-flow-content.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0015_spec_example_8_10_folded_lines_8_13_final_empty_lines_yml(self, prettier_binary):
        """Test: spec-example-8-10-folded-lines-8-13-final-empty-lines.yml"""
        input_code = '>\n\n folded\n line\n\n next\n line\n   * bullet\n\n   * list\n   * lines\n\n last\n line\n\n# Comment\n'
        expected = '>\n\n  folded\n  line\n\n  next\n  line\n    * bullet\n\n    * list\n    * lines\n\n  last\n  line\n\n# Comment\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="spec-example-8-10-folded-lines-8-13-final-empty-lines.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0016_spec_example_9_2_document_markers_yml(self, prettier_binary):
        """Test: spec-example-9-2-document-markers.yml"""
        input_code = '%YAML 1.2\n---\nDocument\n... # Suffix\n'
        expected = '%YAML 1.2\n---\nDocument\n... # Suffix\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="spec-example-9-2-document-markers.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0017_tags_in_block_sequence_yml(self, prettier_binary):
        """Test: tags-in-block-sequence.yml"""
        input_code = ' - !!str a\n - b\n - !!int 42\n - d\n'
        expected = '- !!str a\n- b\n- !!int 42\n- d\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="tags-in-block-sequence.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0018_whitespace_around_colon_in_mappings_yml(self, prettier_binary):
        """Test: whitespace-around-colon-in-mappings.yml"""
        input_code = '"top1" : \n  "key1" : &alias1 scalar1\n\'top2\' : \n  \'key2\' : &alias2 scalar2\ntop3: &node3 \n  *alias1 : scalar3\ntop4: \n  *alias2 : scalar4\ntop5   :    \n  scalar5\ntop6: \n  &anchor6 \'key6\' : scalar6\n'
        expected = '"top1":\n  "key1": &alias1 scalar1\n"top2":\n  "key2": &alias2 scalar2\ntop3: &node3\n  *alias1 : scalar3\ntop4:\n  *alias2 : scalar4\ntop5: scalar5\ntop6:\n  &anchor6 "key6": scalar6\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="whitespace-around-colon-in-mappings.yml", useTabs=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestYaml_Test_Suite:
    """Tests for yaml-test-suite formatting."""

    def test_0000_snippet_3GZX_yaml(self, prettier_binary):
        """Test: snippet: 3GZX.yaml"""
        input_code = 'First occurrence: &anchor Foo\nSecond occurrence: *anchor\nOverride anchor: &anchor Bar\nReuse anchor: *anchor\n'
        expected = 'First occurrence: &anchor Foo\nSecond occurrence: *anchor\nOverride anchor: &anchor Bar\nReuse anchor: *anchor\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="snippet: 3GZX.yaml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_snippet_4UYU_yaml(self, prettier_binary):
        """Test: snippet: 4UYU.yaml"""
        input_code = '"foo: bar\\": baz"\n'
        expected = '\'foo: bar": baz\'\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="snippet: 4UYU.yaml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_snippet_6JQW_yaml(self, prettier_binary):
        """Test: snippet: 6JQW.yaml"""
        input_code = '# ASCII Art\n--- |\n  \\//||\\/||\n  // ||  ||__\n'
        expected = '# ASCII Art\n---\n|\n  \\//||\\/||\n  // ||  ||__\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="snippet: 6JQW.yaml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_snippet_7ZZ5_yaml(self, prettier_binary):
        """Test: snippet: 7ZZ5.yaml"""
        input_code = '---\nnested sequences:\n- - - []\n- - - {}\nkey1: []\nkey2: {}\n'
        expected = '---\nnested sequences:\n  - - - []\n  - - - {}\nkey1: []\nkey2: {}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="snippet: 7ZZ5.yaml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_snippet_9YRD_yaml(self, prettier_binary):
        """Test: snippet: 9YRD.yaml"""
        input_code = 'a\nb  \n  c\nd\n\ne\n'
        expected = 'a\nb\nc\nd\n\ne\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="snippet: 9YRD.yaml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0005_snippet_229Q_yaml(self, prettier_binary):
        """Test: snippet: 229Q.yaml"""
        input_code = '-\n  name: Mark McGwire\n  hr:   65\n  avg:  0.278\n-\n  name: Sammy Sosa\n  hr:   63\n  avg:  0.288\n'
        expected = '- name: Mark McGwire\n  hr: 65\n  avg: 0.278\n- name: Sammy Sosa\n  hr: 63\n  avg: 0.288\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="snippet: 229Q.yaml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0006_snippet_CPZ3_yaml(self, prettier_binary):
        """Test: snippet: CPZ3.yaml"""
        input_code = '---\ntab: "\\tstring"\n'
        expected = '---\ntab: "\\tstring"\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="snippet: CPZ3.yaml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0007_snippet_DK95_9_yaml(self, prettier_binary):
        """Test: snippet: DK95-9.yaml"""
        input_code = 'foo: "bar\n \t \t baz \t \t "\n'
        expected = 'foo: "bar\n  baz \t \t "\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="snippet: DK95-9.yaml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0008_snippet_H2RW_yaml(self, prettier_binary):
        """Test: snippet: H2RW.yaml"""
        input_code = 'foo: 1\n\nbar: 2\n    \ntext: |\n  a\n    \n  b\n\n  c\n \n  d\n'
        expected = 'foo: 1\n\nbar: 2\n\ntext: |\n  a\n    \n  b\n\n  c\n\n  d\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="snippet: H2RW.yaml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0009_snippet_K4SU_yaml(self, prettier_binary):
        """Test: snippet: K4SU.yaml"""
        input_code = '- foo\n- bar\n- 42\n'
        expected = '- foo\n- bar\n- 42\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="snippet: K4SU.yaml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0010_snippet_M5C3_yaml(self, prettier_binary):
        """Test: snippet: M5C3.yaml"""
        input_code = 'literal: |2\n  value\nfolded:\n   !foo\n  >1\n value\n'
        expected = 'literal: |2\n  value\nfolded: !foo >1\n value\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="snippet: M5C3.yaml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0011_snippet_NKF9_yaml(self, prettier_binary):
        """Test: snippet: NKF9.yaml"""
        input_code = '---\nkey: value\n: empty key\n---\n{\n key: value, : empty key\n}\n---\n# empty key and value\n:\n---\n# empty key and value\n{ : }\n'
        expected = '---\nkey: value\n: empty key\n---\n{ key: value, : empty key }\n---\n# empty key and value\n:\n---\n# empty key and value\n{ : }\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="snippet: NKF9.yaml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0012_snippet_RZP5_yaml(self, prettier_binary):
        """Test: snippet: RZP5.yaml"""
        input_code = 'a: "double\n  quotes" # lala\nb: plain\n value  # lala\nc  : #lala\n  d\n? # lala\n - seq1\n: # lala\n - #lala\n  seq2\ne: &node # lala\n - x: y\nblock: > # lala\n  abcde\n'
        expected = 'a: "double\n  quotes" # lala\nb: plain\n  value # lala\nc: #lala\n  d\n? # lala\n  - seq1\n: # lala\n  - #lala\n    seq2\ne: &node # lala\n  - x: y\nblock: > # lala\n  abcde\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="snippet: RZP5.yaml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0013_snippet_U3XV_yaml(self, prettier_binary):
        """Test: snippet: U3XV.yaml"""
        input_code = '---\ntop1: &node1\n  &k1 key1: one\ntop2: &node2 # comment\n  key2: two\ntop3:\n  &k3 key3: three\ntop4:\n  &node4\n  &k4 key4: four\ntop5:\n  &node5\n  key5: five\ntop6: &val6\n  six\ntop7:\n  &val7 seven\n'
        expected = '---\ntop1: &node1\n  &k1 key1: one\ntop2: &node2 # comment\n  key2: two\ntop3:\n  &k3 key3: three\ntop4: &node4\n  &k4 key4: four\ntop5: &node5\n  key5: five\ntop6: &val6 six\ntop7: &val7 seven\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="snippet: U3XV.yaml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0014_snippet_XV9V_yaml(self, prettier_binary):
        """Test: snippet: XV9V.yaml"""
        input_code = 'Folding:\n  "Empty line\n\n  as a line feed"\nChomping: |\n  Clipped empty lines\n \n\n'
        expected = 'Folding: "Empty line\n\n  as a line feed"\nChomping: |\n  Clipped empty lines\n'

        result = prettier_binary.format_code(
            input_code,
            parser="yaml",
            print_width=80, stdin_file_path="snippet: XV9V.yaml"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


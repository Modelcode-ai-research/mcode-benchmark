"""
Integration tests for the cat utility.

Tests verify that the cat command correctly concatenates and displays files
with various options and scenarios.
"""

import subprocess
import pytest
from pathlib import Path


class TestCat:
    """Test suite for the cat utility."""

    def test_single_file(self, cat_binary, tmp_path):
        """Test cat with a single file."""
        test_file = tmp_path / "test.txt"
        test_file.write_text("hello world\n")

        result = subprocess.run(
            [str(cat_binary), str(test_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout == "hello world\n"
        assert result.stderr == ""

    def test_multiple_files(self, cat_binary, tmp_path):
        """Test cat with multiple files concatenated."""
        file1 = tmp_path / "file1.txt"
        file2 = tmp_path / "file2.txt"
        file3 = tmp_path / "file3.txt"

        file1.write_text("first\n")
        file2.write_text("second\n")
        file3.write_text("third\n")

        result = subprocess.run(
            [str(cat_binary), str(file1), str(file2), str(file3)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout == "first\nsecond\nthird\n"

    def test_empty_file(self, cat_binary, tmp_path):
        """Test cat with an empty file."""
        empty_file = tmp_path / "empty.txt"
        empty_file.write_text("")

        result = subprocess.run(
            [str(cat_binary), str(empty_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout == ""

    def test_stdin_input(self, cat_binary):
        """Test cat reading from stdin."""
        input_text = "reading from stdin\n"

        result = subprocess.run(
            [str(cat_binary)],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout == input_text

    def test_nonexistent_file(self, cat_binary, tmp_path):
        """Test cat with a non-existent file should fail."""
        nonexistent = tmp_path / "does_not_exist.txt"

        result = subprocess.run(
            [str(cat_binary), str(nonexistent)],
            capture_output=True,
            text=True
        )

        assert result.returncode != 0
        assert "No such file" in result.stderr or "cannot open" in result.stderr

    def test_number_lines_option(self, cat_binary, tmp_path):
        """Test cat with -n option to number all lines."""
        test_file = tmp_path / "numbered.txt"
        test_file.write_text("line1\nline2\nline3\n")

        result = subprocess.run(
            [str(cat_binary), "-n", str(test_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        lines = result.stdout.strip().split("\n")
        assert len(lines) == 3
        # Check that lines are numbered (format may vary slightly)
        assert "1" in lines[0] and "line1" in lines[0]
        assert "2" in lines[1] and "line2" in lines[1]
        assert "3" in lines[2] and "line3" in lines[2]

    def test_number_nonblank_option(self, cat_binary, tmp_path):
        """Test cat with -b option to number non-blank lines only."""
        test_file = tmp_path / "with_blanks.txt"
        test_file.write_text("line1\n\nline3\n")

        result = subprocess.run(
            [str(cat_binary), "-b", str(test_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        lines = result.stdout.split("\n")
        # First line should be numbered
        assert "1" in lines[0] and "line1" in lines[0]
        # Second line is blank, should not be numbered
        assert lines[1].strip() == ""
        # Third line should be numbered as 2
        assert "2" in lines[2] and "line3" in lines[2]

    def test_show_ends_option(self, cat_binary, tmp_path):
        """Test cat with -E option to show $ at end of lines."""
        test_file = tmp_path / "ends.txt"
        test_file.write_text("line1\nline2\n")

        result = subprocess.run(
            [str(cat_binary), "-E", str(test_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert "$" in result.stdout
        lines = result.stdout.strip().split("\n")
        assert lines[0].endswith("$")
        assert lines[1].endswith("$")

    def test_show_tabs_option(self, cat_binary, tmp_path):
        """Test cat with -T option to show tabs as ^I."""
        test_file = tmp_path / "tabs.txt"
        test_file.write_text("hello\tworld\n")

        result = subprocess.run(
            [str(cat_binary), "-T", str(test_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert "^I" in result.stdout or "\t" not in result.stdout

    def test_multiline_content(self, cat_binary, tmp_path):
        """Test cat with multiple lines of content."""
        test_file = tmp_path / "multiline.txt"
        content = """This is line 1
This is line 2
This is line 3
This is line 4
This is line 5
"""
        test_file.write_text(content)

        result = subprocess.run(
            [str(cat_binary), str(test_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout == content

    def test_binary_content(self, cat_binary, tmp_path):
        """Test cat with binary content."""
        test_file = tmp_path / "binary.dat"
        binary_data = bytes([0x00, 0x01, 0x02, 0xFF, 0xFE])
        test_file.write_bytes(binary_data)

        result = subprocess.run(
            [str(cat_binary), str(test_file)],
            capture_output=True
        )

        assert result.returncode == 0
        assert result.stdout == binary_data

    def test_mixed_existing_and_nonexistent_files(self, cat_binary, tmp_path):
        """Test cat with mix of existing and non-existing files."""
        existing = tmp_path / "exists.txt"
        existing.write_text("content\n")
        nonexistent = tmp_path / "does_not_exist.txt"

        result = subprocess.run(
            [str(cat_binary), str(existing), str(nonexistent)],
            capture_output=True,
            text=True
        )

        # Should fail but may still output the existing file
        assert result.returncode != 0
        assert "content\n" in result.stdout or len(result.stderr) > 0

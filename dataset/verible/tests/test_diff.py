"""
Integration tests for verible-verilog-diff.

Tests the SystemVerilog diff tool's ability to:
- Compare two files for lexical equivalence
- Detect formatting differences
- Handle obfuscated comparisons

Based on source test files:
- diff_format_match_test.sh
- diff_format_mismatch_test.sh
- diff_format_lex_error_test.sh
- diff_obfuscate_match_test.sh
- diff_obfuscate_mismatch_test.sh
- diff_user_errors_test.sh
"""

import subprocess
import pytest
from pathlib import Path


class TestVeribleDiffFormatMatch:
    """Tests for --mode=format with matching files (diff_format_match_test.sh)."""

    def test_diff_format_match(self, verible_diff: Path, tmp_path: Path):
        """Test --mode=format with matching formatted files."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        file1.write_text("  module    m   ;endmodule\n")
        file2.write_text(" module\n  m\n\n;\nendmodule\n")

        result = subprocess.run(
            [str(verible_diff), "--mode=format", str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_diff_format_match_swapped(self, verible_diff: Path, tmp_path: Path):
        """Test --mode=format with swapped file order."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        file1.write_text("  module    m   ;endmodule\n")
        file2.write_text(" module\n  m\n\n;\nendmodule\n")

        result = subprocess.run(
            [str(verible_diff), "--mode=format", str(file2), str(file1)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_diff_invalid_mode(self, verible_diff: Path, tmp_path: Path):
        """Test that invalid mode is rejected."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        file1.write_text("module m;\nendmodule\n")
        file2.write_text("module m;\nendmodule\n")

        result = subprocess.run(
            [str(verible_diff), "--mode=invalid_mode", str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1


class TestVeribleDiffFormatMismatch:
    """Tests for --mode=format with mismatched files (diff_format_mismatch_test.sh)."""

    def test_diff_format_mismatch(self, verible_diff: Path, tmp_path: Path):
        """Test --mode=format with mismatched files."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        file1.write_text("  module    m   ;endmodule\n")
        file2.write_text(" module\n  z\n\n;\nendmodule\n")  # Different identifier

        result = subprocess.run(
            [str(verible_diff), "--mode=format", str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_diff_format_mismatch_swapped(self, verible_diff: Path, tmp_path: Path):
        """Test --mode=format mismatch with swapped file order."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        file1.write_text("  module    m   ;endmodule\n")
        file2.write_text(" module\n  z\n\n;\nendmodule\n")

        result = subprocess.run(
            [str(verible_diff), "--mode=format", str(file2), str(file1)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1


class TestVeribleDiffFormatLexError:
    """Tests for --mode=format with lexical errors (diff_format_lex_error_test.sh)."""

    def test_diff_format_lex_error_file1(self, verible_diff: Path, tmp_path: Path):
        """Test --mode=format with lexical error in first file."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        file1.write_text("  module    1mm   ;endmodule\n")  # 1mm is lexical error
        file2.write_text(" module\n  m\n\n;\nendmodule\n")

        result = subprocess.run(
            [str(verible_diff), "--mode=format", str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_diff_format_lex_error_file2(self, verible_diff: Path, tmp_path: Path):
        """Test --mode=format with lexical error in second file."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        file1.write_text(" module\n  m\n\n;\nendmodule\n")
        file2.write_text("  module    1mm   ;endmodule\n")

        result = subprocess.run(
            [str(verible_diff), "--mode=format", str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1


class TestVeribleDiffObfuscateMatch:
    """Tests for --mode=obfuscate with matching files (diff_obfuscate_match_test.sh)."""

    def test_diff_obfuscate_match(self, verible_diff: Path, tmp_path: Path):
        """Test --mode=obfuscate with matching obfuscated files."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        # Same length identifiers - should match in obfuscate mode
        file1.write_text("  module    kjasdfASKJdsa18k   ;endmodule\n")
        file2.write_text("  module    Aazsda1238dFhlxv   ;endmodule\n")

        result = subprocess.run(
            [str(verible_diff), "--mode=obfuscate", str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_diff_obfuscate_match_swapped(self, verible_diff: Path, tmp_path: Path):
        """Test --mode=obfuscate match with swapped file order."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        file1.write_text("  module    kjasdfASKJdsa18k   ;endmodule\n")
        file2.write_text("  module    Aazsda1238dFhlxv   ;endmodule\n")

        result = subprocess.run(
            [str(verible_diff), "--mode=obfuscate", str(file2), str(file1)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0


class TestVeribleDiffObfuscateMismatch:
    """Tests for --mode=obfuscate with mismatched files (diff_obfuscate_mismatch_test.sh)."""

    def test_diff_obfuscate_mismatch_length(self, verible_diff: Path, tmp_path: Path):
        """Test --mode=obfuscate with different length identifiers."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        # Different length identifiers - should mismatch
        file1.write_text("  module    kjasdfAKJdsa18k   ;endmodule\n")  # Missing S
        file2.write_text("  module    Aazsda1238dFhlxv   ;endmodule\n")

        result = subprocess.run(
            [str(verible_diff), "--mode=obfuscate", str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_diff_obfuscate_mismatch_swapped(self, verible_diff: Path, tmp_path: Path):
        """Test --mode=obfuscate mismatch with swapped file order."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        file1.write_text("  module    kjasdfAKJdsa18k   ;endmodule\n")
        file2.write_text("  module    Aazsda1238dFhlxv   ;endmodule\n")

        result = subprocess.run(
            [str(verible_diff), "--mode=obfuscate", str(file2), str(file1)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1


class TestVeribleDiffUserErrors:
    """Tests for user errors (diff_user_errors_test.sh)."""

    def test_diff_wrong_number_of_arguments(self, verible_diff: Path, tmp_path: Path):
        """Test diff with wrong number of arguments (only one file)."""
        file1 = tmp_path / "file1.sv"
        file1.write_text("  module    m   ;endmodule\n")

        result = subprocess.run(
            [str(verible_diff), "--mode=format", str(file1)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 2

    def test_diff_nonexistent_file_second(self, verible_diff: Path, tmp_path: Path):
        """Test diff with nonexistent second file."""
        file1 = tmp_path / "file1.sv"
        file1.write_text("  module    m   ;endmodule\n")
        nonexistent = tmp_path / "does_not_exist.sv"

        result = subprocess.run(
            [str(verible_diff), "--mode=format", str(file1), str(nonexistent)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 2

    def test_diff_nonexistent_file_first(self, verible_diff: Path, tmp_path: Path):
        """Test diff with nonexistent first file."""
        file1 = tmp_path / "file1.sv"
        file1.write_text("  module    m   ;endmodule\n")
        nonexistent = tmp_path / "does_not_exist.sv"

        result = subprocess.run(
            [str(verible_diff), "--mode=format", str(nonexistent), str(file1)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 2


class TestVeribleDiffBasic:
    """Basic diff tests."""

    def test_diff_identical_files(self, verible_diff: Path, tmp_path: Path):
        """Test diffing identical files."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        content = "module m;\nendmodule\n"
        file1.write_text(content)
        file2.write_text(content)

        result = subprocess.run(
            [str(verible_diff), str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_diff_different_files(self, verible_diff: Path, tmp_path: Path):
        """Test diffing different files."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        file1.write_text("module m;\nendmodule\n")
        file2.write_text("module n;\nendmodule\n")

        result = subprocess.run(
            [str(verible_diff), str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_diff_whitespace_only(self, verible_diff: Path, tmp_path: Path):
        """Test diffing files with only whitespace differences."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        file1.write_text("module m;\nendmodule\n")
        file2.write_text("module   m  ;\n  endmodule\n")

        result = subprocess.run(
            [str(verible_diff), str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        # Files are lexically equivalent (only whitespace differs)
        assert result.returncode == 0

    def test_diff_empty_files(self, verible_diff: Path, tmp_path: Path):
        """Test diffing empty files."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        file1.write_text("")
        file2.write_text("")

        result = subprocess.run(
            [str(verible_diff), str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_diff_complex_files(self, verible_diff: Path, tmp_path: Path):
        """Test diffing complex files."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        content = """module complex #(
  parameter WIDTH = 8
)(
  input wire clk,
  input wire rst_n,
  input wire [WIDTH-1:0] data_in,
  output reg [WIDTH-1:0] data_out
);
  always @(posedge clk) begin
    data_out <= data_in;
  end
endmodule
"""
        file1.write_text(content)
        file2.write_text(content)

        result = subprocess.run(
            [str(verible_diff), str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_diff_different_keywords(self, verible_diff: Path, tmp_path: Path):
        """Test diffing files with different keywords."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        file1.write_text("module m;\n  wire a;\nendmodule\n")
        file2.write_text("module m;\n  reg a;\nendmodule\n")

        result = subprocess.run(
            [str(verible_diff), str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        # Different keywords should be detected
        assert result.returncode == 1

"""
Integration tests for verible-verilog-format.

Tests the SystemVerilog formatter's ability to:
- Format files from stdin/stdout
- Format files in-place
- Handle syntax errors gracefully
- Support various formatting options

Based on source test files:
- format_file_test.sh
- format_stdin_test.sh
- format_inplace_test.sh
- format_stdin_inplace_test.sh
- format_file_check_test.sh
- format_file_lines_test.sh
- format_file_lex_error_test.sh
- format_file_syntax_error_test.sh
- format_file_badlines_test.sh
- format_line_terminator_test.sh
"""

import subprocess
import pytest
from pathlib import Path


class TestVeribleFormatBasic:
    """Basic formatting tests from format_file_test.sh and format_stdin_test.sh."""

    def test_format_file_to_stdout(self, verible_format: Path, tmp_path: Path):
        """Test formatting from a file, printing to stdout."""
        input_file = tmp_path / "input.sv"
        input_file.write_text("  module    m   ;endmodule\n")

        result = subprocess.run(
            [str(verible_format), str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout == "module m;\nendmodule\n"

    def test_format_stdin(self, verible_format: Path):
        """Test formatting from stdin using '-'."""
        input_text = "  module    m   ;endmodule\n"

        result = subprocess.run(
            [str(verible_format), "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout == "module m;\nendmodule\n"

    def test_format_inplace(self, verible_format: Path, tmp_path: Path):
        """Test formatting a file in-place (format_inplace_test.sh)."""
        input_file = tmp_path / "input.sv"
        input_file.write_text("  module    m   ;endmodule\n")

        result = subprocess.run(
            [str(verible_format), "--inplace", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert input_file.read_text() == "module m;\nendmodule\n"

    def test_format_stdin_ignores_inplace(self, verible_format: Path):
        """Test that --inplace is ignored when reading from stdin (format_stdin_inplace_test.sh)."""
        input_text = "  module    m   ;endmodule\n"

        result = subprocess.run(
            [str(verible_format), "--inplace", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout == "module m;\nendmodule\n"


class TestVeribleFormatLines:
    """Tests for partial formatting with --lines (format_file_lines_test.sh)."""

    def test_format_lines_range(self, verible_format: Path, tmp_path: Path):
        """Test formatting specific line ranges."""
        input_content = """   parameter   int  var_line_1  =  1  ;
   parameter   int  var_line_2  =  2  ;
   parameter   int  var_line_3  =  3  ;
   parameter   int  var_line_4  =  4  ;
// verilog_format: off
   parameter   int  var_line_6  =  6  ;
   parameter   int  var_line_7  =  7  ;
// verilog_format: on
   parameter   int  var_line_9  =  9  ;
   parameter   int  var_line_10  =  10  ;
   parameter   int  var_line_11  =  11  ;
   parameter   int  var_line_12  =  12  ;
   parameter   int  var_line_13  =  13  ;
   parameter   int  var_line_14  =  14  ;
   parameter   int  var_line_15  =  15  ;
   parameter   int  var_line_16  =  16  ;
   parameter   int  var_line_17  =  17  ;
"""
        input_file = tmp_path / "input.sv"
        input_file.write_text(input_content)

        result = subprocess.run(
            [str(verible_format), "--lines", "4-9", "--lines", "12-13,15,16", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        # Lines 4, 9, 12, 13, 15, 16 should be formatted
        # Lines 6-7 are in verilog_format: off block so unchanged
        assert "parameter int var_line_4 = 4;" in result.stdout
        assert "parameter int var_line_9 = 9;" in result.stdout
        assert "parameter int var_line_12 = 12;" in result.stdout
        # Line 1 should not be formatted
        assert "   parameter   int  var_line_1  =  1  ;" in result.stdout

    def test_format_bad_lines_argument(self, verible_format: Path, tmp_path: Path):
        """Test that malformed --lines argument causes error (format_file_badlines_test.sh)."""
        input_file = tmp_path / "input.sv"
        input_file.write_text("   parameter   int  var_line_1  =  1  ;\n")

        result = subprocess.run(
            [str(verible_format), "--lines", "NaN", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1


class TestVeribleFormatVerify:
    """Tests for --verify flag (format_file_check_test.sh)."""

    def test_verify_formatted_file(self, verible_format: Path, tmp_path: Path):
        """Test --verify returns 0 for already formatted file."""
        formatted_file = tmp_path / "formatted.sv"
        formatted_file.write_text("module m;\nendmodule\n")

        result = subprocess.run(
            [str(verible_format), "--verbose", "--verify", "--inplace", str(formatted_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_verify_unformatted_file(self, verible_format: Path, tmp_path: Path):
        """Test --verify returns 1 for unformatted file."""
        unformatted_file = tmp_path / "unformatted.sv"
        unformatted_file.write_text("  module    m   ;endmodule\n")

        result = subprocess.run(
            [str(verible_format), "--verbose", "--verify", "--inplace", str(unformatted_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_verify_multiple_files_all_formatted(self, verible_format: Path, tmp_path: Path):
        """Test --verify with multiple formatted files returns 0."""
        file1 = tmp_path / "formatted1.sv"
        file2 = tmp_path / "formatted2.sv"
        file1.write_text("module m;\nendmodule\n")
        file2.write_text("module m;\nendmodule\n")

        result = subprocess.run(
            [str(verible_format), "--verbose", "--verify", "--inplace", str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_verify_multiple_files_one_unformatted(self, verible_format: Path, tmp_path: Path):
        """Test --verify with one unformatted file returns 1."""
        formatted_file = tmp_path / "formatted.sv"
        unformatted_file = tmp_path / "unformatted.sv"
        formatted_file.write_text("module m;\nendmodule\n")
        unformatted_file.write_text("  module    m   ;endmodule\n")

        result = subprocess.run(
            [str(verible_format), "--verbose", "--verify", "--inplace",
             str(formatted_file), str(unformatted_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_verify_multiple_unformatted_files(self, verible_format: Path, tmp_path: Path):
        """Test --verify with multiple unformatted files."""
        file1 = tmp_path / "unformatted1.sv"
        file2 = tmp_path / "unformatted2.sv"
        file1.write_text("  module    m   ;endmodule\n")
        file2.write_text("  module    m   ;endmodule\n")

        result = subprocess.run(
            [str(verible_format), "--verbose", "--verify", "--inplace", str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1


class TestVeribleFormatLexError:
    """Tests for lexical error handling (format_file_lex_error_test.sh)."""

    def test_format_lex_error_nofailsafe(self, verible_format: Path, tmp_path: Path):
        """Test that lexical errors return 1 with --nofailsafe_success."""
        input_file = tmp_path / "input.sv"
        # 777m is a lexical error (identifier can't start with number)
        input_file.write_text("  module    777m   endmodule\n")

        result = subprocess.run(
            [str(verible_format), "--nofailsafe_success", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        # Output should match input (unchanged on error)
        assert result.stdout == "  module    777m   endmodule\n"

    def test_format_lex_error_failsafe(self, verible_format: Path, tmp_path: Path):
        """Test --failsafe_success explicitly returns 0."""
        input_file = tmp_path / "input.sv"
        input_file.write_text("  module    777m   endmodule\n")

        result = subprocess.run(
            [str(verible_format), "--failsafe_success", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout == "  module    777m   endmodule\n"

    def test_format_lex_error_default(self, verible_format: Path, tmp_path: Path):
        """Test that default is failsafe_success=true."""
        input_file = tmp_path / "input.sv"
        input_file.write_text("  module    777m   endmodule\n")

        result = subprocess.run(
            [str(verible_format), str(input_file)],
            capture_output=True,
            text=True
        )

        # Default is --failsafe_success, so returns 0
        assert result.returncode == 0
        assert result.stdout == "  module    777m   endmodule\n"


class TestVeribleFormatSyntaxError:
    """Tests for syntax error handling (format_file_syntax_error_test.sh)."""

    def test_format_syntax_error_nofailsafe(self, verible_format: Path, tmp_path: Path):
        """Test that syntax errors return 1 with --nofailsafe_success."""
        input_file = tmp_path / "input.sv"
        # Missing semicolon after 'm'
        input_file.write_text("  module    m   endmodule\n")

        result = subprocess.run(
            [str(verible_format), "--nofailsafe_success", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        assert result.stdout == "  module    m   endmodule\n"

    def test_format_syntax_error_failsafe(self, verible_format: Path, tmp_path: Path):
        """Test --failsafe_success with syntax error."""
        input_file = tmp_path / "input.sv"
        input_file.write_text("  module    m   endmodule\n")

        result = subprocess.run(
            [str(verible_format), "--failsafe_success", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout == "  module    m   endmodule\n"

    def test_format_syntax_error_default(self, verible_format: Path, tmp_path: Path):
        """Test that syntax errors return 0 by default."""
        input_file = tmp_path / "input.sv"
        input_file.write_text("  module    m   endmodule\n")

        result = subprocess.run(
            [str(verible_format), str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout == "  module    m   endmodule\n"


class TestVeribleFormatLineTerminator:
    """Tests for --line_terminator flag (format_line_terminator_test.sh)."""

    def test_line_terminator_auto_preserves_lf(self, verible_format: Path, tmp_path: Path):
        """Test --line_terminator=auto preserves LF."""
        input_file = tmp_path / "input.sv"
        input_file.write_bytes(b"module m;\nendmodule\n")

        result = subprocess.run(
            [str(verible_format), "--line_terminator=auto", str(input_file)],
            capture_output=True
        )

        assert result.returncode == 0
        assert b"\r\n" not in result.stdout
        assert result.stdout == b"module m;\nendmodule\n"

    def test_line_terminator_auto_preserves_crlf(self, verible_format: Path, tmp_path: Path):
        """Test --line_terminator=auto preserves CRLF."""
        input_file = tmp_path / "input.sv"
        input_file.write_bytes(b"module m;\r\nendmodule\r\n")

        result = subprocess.run(
            [str(verible_format), "--line_terminator=auto", str(input_file)],
            capture_output=True
        )

        assert result.returncode == 0
        assert result.stdout == b"module m;\r\nendmodule\r\n"

    def test_line_terminator_lf_converts_crlf(self, verible_format: Path, tmp_path: Path):
        """Test --line_terminator=LF converts CRLF to LF."""
        input_file = tmp_path / "input.sv"
        input_file.write_bytes(b"module m;\r\nendmodule\r\n")

        result = subprocess.run(
            [str(verible_format), "--line_terminator=LF", str(input_file)],
            capture_output=True
        )

        assert result.returncode == 0
        assert result.stdout == b"module m;\nendmodule\n"

    def test_line_terminator_crlf_converts_lf(self, verible_format: Path, tmp_path: Path):
        """Test --line_terminator=CRLF converts LF to CRLF."""
        input_file = tmp_path / "input.sv"
        input_file.write_bytes(b"module m;\nendmodule\n")

        result = subprocess.run(
            [str(verible_format), "--line_terminator=CRLF", str(input_file)],
            capture_output=True
        )

        assert result.returncode == 0
        assert result.stdout == b"module m;\r\nendmodule\r\n"

    def test_line_terminator_auto_inplace_lf(self, verible_format: Path, tmp_path: Path):
        """Test --line_terminator=auto --inplace preserves LF."""
        input_file = tmp_path / "input.sv"
        input_file.write_bytes(b"module m;\nendmodule\n")

        result = subprocess.run(
            [str(verible_format), "--line_terminator=auto", "--inplace", str(input_file)],
            capture_output=True
        )

        assert result.returncode == 0
        assert input_file.read_bytes() == b"module m;\nendmodule\n"

    def test_line_terminator_auto_inplace_crlf(self, verible_format: Path, tmp_path: Path):
        """Test --line_terminator=auto --inplace preserves CRLF."""
        input_file = tmp_path / "input.sv"
        input_file.write_bytes(b"module m;\r\nendmodule\r\n")

        result = subprocess.run(
            [str(verible_format), "--line_terminator=auto", "--inplace", str(input_file)],
            capture_output=True
        )

        assert result.returncode == 0
        assert input_file.read_bytes() == b"module m;\r\nendmodule\r\n"


class TestVeribleFormatPreserves:
    """Tests for content preservation."""

    def test_format_preserves_keywords(self, verible_format: Path):
        """Test that keywords are preserved."""
        content = "module m;\n  wire w;\n  always @* begin end\nendmodule\n"

        result = subprocess.run(
            [str(verible_format), "-"],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert "module" in result.stdout
        assert "wire" in result.stdout
        assert "always" in result.stdout
        assert "begin" in result.stdout
        assert "end" in result.stdout
        assert "endmodule" in result.stdout

    def test_format_preserves_comments(self, verible_format: Path):
        """Test that comments are preserved."""
        content = "// single line comment\nmodule m; /* block */ endmodule\n"

        result = subprocess.run(
            [str(verible_format), "-"],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert "// single line comment" in result.stdout
        assert "/* block */" in result.stdout

    def test_format_preserves_strings(self, verible_format: Path):
        """Test that string literals are preserved."""
        content = 'module m;\n  initial $display("Hello World");\nendmodule\n'

        result = subprocess.run(
            [str(verible_format), "-"],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert '"Hello World"' in result.stdout

    def test_format_preserves_numbers(self, verible_format: Path):
        """Test that numeric literals are preserved."""
        content = "module m;\n  wire [7:0] w = 8'hFF;\nendmodule\n"

        result = subprocess.run(
            [str(verible_format), "-"],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert "7:0" in result.stdout
        assert "8'hFF" in result.stdout

    def test_format_off_directive(self, verible_format: Path):
        """Test verilog_format: off/on directives."""
        content = """module m;
// verilog_format: off
  wire     unformatted   ;
// verilog_format: on
  wire formatted;
endmodule
"""

        result = subprocess.run(
            [str(verible_format), "-"],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        # Unformatted section should be preserved
        assert "  wire     unformatted   ;" in result.stdout


class TestVeribleFormatComplex:
    """Tests for complex constructs."""

    def test_format_complex_module(self, verible_format: Path):
        """Test formatting a complex module."""
        content = """module processor #(
  parameter WIDTH = 32,
  parameter DEPTH = 8
)(
  input  wire              clk,
  input  wire              rst_n,
  input  wire [WIDTH-1:0]  data_in,
  output reg  [WIDTH-1:0]  data_out
);

  reg [WIDTH-1:0] pipeline [DEPTH-1:0];
  integer idx;

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      for (idx = 0; idx < DEPTH; idx = idx + 1) begin
        pipeline[idx] <= '0;
      end
      data_out <= '0;
    end else begin
      pipeline[0] <= data_in;
      for (idx = 1; idx < DEPTH; idx = idx + 1) begin
        pipeline[idx] <= pipeline[idx-1];
      end
      data_out <= pipeline[DEPTH-1];
    end
  end

endmodule
"""
        result = subprocess.run(
            [str(verible_format), "-"],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_format_class(self, verible_format: Path):
        """Test formatting a class."""
        content = """class myclass;
  int member_var;
  function void method();
  endfunction
endclass
"""
        result = subprocess.run(
            [str(verible_format), "-"],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert "class" in result.stdout
        assert "endclass" in result.stdout

    def test_format_interface(self, verible_format: Path):
        """Test formatting an interface."""
        content = """interface myinterface;
  logic signal;
endinterface
"""
        result = subprocess.run(
            [str(verible_format), "-"],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert "interface" in result.stdout
        assert "endinterface" in result.stdout

    def test_format_empty_input(self, verible_format: Path):
        """Test formatting empty input."""
        result = subprocess.run(
            [str(verible_format), "-"],
            input="",
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout == ""


class TestVeribleFormatOptions:
    """Tests for various formatting options."""

    def test_format_indentation_spaces(self, verible_format: Path):
        """Test --indentation_spaces option."""
        content = "module m;\nwire a;\nendmodule\n"

        result = subprocess.run(
            [str(verible_format), "--indentation_spaces=4", "-"],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_format_column_limit(self, verible_format: Path):
        """Test --column_limit option."""
        content = "module m; wire very_long_signal_name; endmodule\n"

        result = subprocess.run(
            [str(verible_format), "--column_limit=40", "-"],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_format_wrap_end_else_clauses(self, verible_format: Path):
        """Test --wrap_end_else_clauses option."""
        content = """module m;
always @* begin
  if (a) begin
    x = 1;
  end else begin
    x = 0;
  end
end
endmodule
"""
        result = subprocess.run(
            [str(verible_format), "--wrap_end_else_clauses", "-"],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_format_helpfull(self, verible_format: Path):
        """Test --helpfull shows options."""
        result = subprocess.run(
            [str(verible_format), "--helpfull"],
            capture_output=True,
            text=True
        )

        # --helpfull exits with code 1 but shows help
        assert "--indentation_spaces" in result.stdout or "--indentation_spaces" in result.stderr


class TestVeribleFormatMultipleFiles:
    """Tests for multiple file handling."""

    def test_format_multiple_files_inplace(self, verible_format: Path, tmp_path: Path):
        """Test formatting multiple files in-place."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        file1.write_text("  module    m1   ;endmodule\n")
        file2.write_text("  module    m2   ;endmodule\n")

        result = subprocess.run(
            [str(verible_format), "--inplace", str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert file1.read_text() == "module m1;\nendmodule\n"
        assert file2.read_text() == "module m2;\nendmodule\n"

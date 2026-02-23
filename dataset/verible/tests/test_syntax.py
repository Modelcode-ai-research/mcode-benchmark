"""
Integration tests for verible-verilog-syntax.

Tests the SystemVerilog syntax checker's ability to:
- Parse valid SystemVerilog code
- Detect syntax errors
- Output tokens and syntax trees
- Export to JSON format

Based on source test file: verilog_syntax_test.sh
"""

import subprocess
import json
import pytest
from pathlib import Path


class TestVeribleSyntaxBasic:
    """Basic syntax checker tests."""

    def test_syntax_no_input_args(self, verible_syntax: Path):
        """Test running with no input args (should succeed)."""
        result = subprocess.run(
            [str(verible_syntax)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_syntax_help(self, verible_syntax: Path):
        """Test --help flag."""
        result = subprocess.run(
            [str(verible_syntax), "--help"],
            capture_output=True,
            text=True
        )

        # --help exits with code 1
        assert result.returncode == 1

    def test_syntax_nonexistent_file(self, verible_syntax: Path):
        """Test with nonexistent input file."""
        result = subprocess.run(
            [str(verible_syntax), "/nonexistent/path/file.sv"],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1


class TestVeribleSyntaxReadFile:
    """Tests for reading from file."""

    def test_syntax_file_with_errors(self, verible_syntax: Path, tmp_path: Path):
        """Test parsing file with multiple syntax errors."""
        input_file = tmp_path / "errors.sv"
        input_file.write_text("module 1;\nendmodule\nmodule 2;\nendmodule\n")

        result = subprocess.run(
            [str(verible_syntax), str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        # Should report syntax errors at tokens "1" and "2"
        assert "syntax error" in result.stdout
        assert '1' in result.stdout or '"1"' in result.stdout

    def test_syntax_valid_module(self, verible_syntax: Path, tmp_path: Path):
        """Test parsing a valid module."""
        input_file = tmp_path / "valid.sv"
        input_file.write_text("module m;\nendmodule\n")

        result = subprocess.run(
            [str(verible_syntax), str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0


class TestVeribleSyntaxReadStdin:
    """Tests for reading from stdin."""

    def test_syntax_stdin_with_errors(self, verible_syntax: Path):
        """Test parsing from stdin with syntax errors."""
        input_text = "module 1;\nendmodule\nmodule 2;\nendmodule\n"

        result = subprocess.run(
            [str(verible_syntax), "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        # Errors should reference "-" as the filename
        assert "-:" in result.stdout
        assert "syntax error" in result.stdout

    def test_syntax_stdin_valid(self, verible_syntax: Path):
        """Test parsing valid code from stdin."""
        input_text = "module m;\nendmodule\n"

        result = subprocess.run(
            [str(verible_syntax), "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0


class TestVeribleSyntaxExportJson:
    """Tests for --export_json flag."""

    def test_syntax_export_json_errors(self, verible_syntax: Path):
        """Test --export_json with syntax errors."""
        input_text = "module 1;\nendmodule\nmodule 2;\nendmodule\n"

        result = subprocess.run(
            [str(verible_syntax), "--export_json", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        # Output should be JSON
        try:
            data = json.loads(result.stdout)
            assert isinstance(data, dict)
            # Should have errors array
            if "-" in data:
                assert "errors" in data["-"]
        except json.JSONDecodeError:
            pytest.fail("Output is not valid JSON")

    def test_syntax_export_json_with_error_limit(self, verible_syntax: Path):
        """Test --export_json with --error_limit=1."""
        input_text = "module 1;\nendmodule\nmodule 2;\nendmodule\n"

        result = subprocess.run(
            [str(verible_syntax), "--export_json", "--error_limit=1", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        data = json.loads(result.stdout)
        # Should only have 1 error
        if "-" in data and "errors" in data["-"]:
            assert len(data["-"]["errors"]) == 1


class TestVeribleSyntaxErrorLimit:
    """Tests for --error_limit flag."""

    def test_syntax_error_limit(self, verible_syntax: Path):
        """Test --error_limit limits reported errors."""
        input_text = "module 1;\nendmodule\nmodule 2;\nendmodule\n"

        result = subprocess.run(
            [str(verible_syntax), "--error_limit=1", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        # Should only report one error
        error_count = result.stdout.count("syntax error")
        assert error_count == 1


class TestVeribleSyntaxPrintTokens:
    """Tests for --printtokens flag."""

    def test_syntax_printtokens(self, verible_syntax: Path):
        """Test --printtokens shows filtered tokens."""
        input_text = "module mm;\nendmodule\n"

        result = subprocess.run(
            [str(verible_syntax), "--printtokens", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert "module" in result.stdout
        assert "SymbolIdentifier" in result.stdout
        assert "mm" in result.stdout
        assert "endmodule" in result.stdout

    def test_syntax_printtokens_export_json(self, verible_syntax: Path):
        """Test --printtokens --export_json."""
        input_text = "module mm;\nendmodule\n"

        result = subprocess.run(
            [str(verible_syntax), "--printtokens", "--export_json", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        data = json.loads(result.stdout)
        assert "-" in data
        assert "tokens" in data["-"]
        tokens = data["-"]["tokens"]
        assert len(tokens) > 0
        # Check for module token
        tags = [t.get("tag") for t in tokens]
        assert "module" in tags


class TestVeribleSyntaxPrintRawTokens:
    """Tests for --printrawtokens flag."""

    def test_syntax_printrawtokens(self, verible_syntax: Path):
        """Test --printrawtokens shows all tokens including whitespace."""
        input_text = "module mm;\nendmodule\n"

        result = subprocess.run(
            [str(verible_syntax), "--printrawtokens", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert "module" in result.stdout
        # Raw tokens should include whitespace
        assert "space" in result.stdout.lower() or "newline" in result.stdout.lower()

    def test_syntax_printrawtokens_export_json(self, verible_syntax: Path):
        """Test --printrawtokens --export_json."""
        input_text = "module mm;\nendmodule\n"

        result = subprocess.run(
            [str(verible_syntax), "--printrawtokens", "--export_json", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        data = json.loads(result.stdout)
        assert "-" in data
        assert "rawtokens" in data["-"]
        rawtokens = data["-"]["rawtokens"]
        assert len(rawtokens) > 0


class TestVeribleSyntaxPrintTree:
    """Tests for --printtree flag."""

    def test_syntax_printtree(self, verible_syntax: Path):
        """Test --printtree shows parse tree."""
        input_text = "module mm;\nendmodule\n"

        result = subprocess.run(
            [str(verible_syntax), "--printtree", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert "Parse Tree:" in result.stdout
        assert "Node" in result.stdout
        assert "kModuleDeclaration" in result.stdout or "kDescriptionList" in result.stdout

    def test_syntax_printtree_export_json(self, verible_syntax: Path):
        """Test --printtree --export_json."""
        input_text = "module mm;\nendmodule\n"

        result = subprocess.run(
            [str(verible_syntax), "--printtree", "--export_json", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        data = json.loads(result.stdout)
        assert "-" in data
        assert "tree" in data["-"]
        tree = data["-"]["tree"]
        assert "tag" in tree
        assert "children" in tree


class TestVeribleSyntaxVerifyTree:
    """Tests for --verifytree flag."""

    def test_syntax_verifytree(self, verible_syntax: Path):
        """Test --verifytree verifies tree integrity."""
        input_text = "module mm;\nendmodule\n"

        result = subprocess.run(
            [str(verible_syntax), "--verifytree", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0


class TestVeribleSyntaxLang:
    """Tests for --lang flag."""

    def test_syntax_lang_sv_on_library(self, verible_syntax: Path):
        """Test --lang=sv fails on library file."""
        input_text = "library foo_lib foo/lib/*.v;\n"

        result = subprocess.run(
            [str(verible_syntax), "--lang=sv", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_syntax_lang_lib_on_library(self, verible_syntax: Path):
        """Test --lang=lib succeeds on library file."""
        input_text = "library foo_lib foo/lib/*.v;\n"

        result = subprocess.run(
            [str(verible_syntax), "--lang=lib", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_syntax_lang_auto_on_library(self, verible_syntax: Path):
        """Test --lang=auto auto-detects library file."""
        input_text = "library foo_lib foo/lib/*.v;\n"

        result = subprocess.run(
            [str(verible_syntax), "--lang=auto", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_syntax_lang_sv_on_sv(self, verible_syntax: Path):
        """Test --lang=sv succeeds on SV file."""
        input_text = "module m; endmodule\n"

        result = subprocess.run(
            [str(verible_syntax), "--lang=sv", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_syntax_lang_lib_on_sv(self, verible_syntax: Path):
        """Test --lang=lib fails on SV file."""
        input_text = "module m; endmodule\n"

        result = subprocess.run(
            [str(verible_syntax), "--lang=lib", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_syntax_lang_auto_on_sv(self, verible_syntax: Path):
        """Test --lang=auto succeeds on SV file."""
        input_text = "module m; endmodule\n"

        result = subprocess.run(
            [str(verible_syntax), "--lang=auto", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_syntax_parse_as_module_body_directive(self, verible_syntax: Path):
        """Test verilog_syntax: parse-as-module-body directive."""
        input_text = "// verilog_syntax: parse-as-module-body\nwire www;\n"

        result = subprocess.run(
            [str(verible_syntax), "--lang=sv", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0


class TestVeribleSyntaxConstructs:
    """Tests for various SystemVerilog constructs."""

    def test_syntax_class(self, verible_syntax: Path, tmp_path: Path):
        """Test parsing a class declaration."""
        input_file = tmp_path / "test.sv"
        input_file.write_text("class c;\nendclass\n")

        result = subprocess.run(
            [str(verible_syntax), str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_syntax_interface(self, verible_syntax: Path, tmp_path: Path):
        """Test parsing an interface declaration."""
        input_file = tmp_path / "test.sv"
        input_file.write_text("interface i;\nendinterface\n")

        result = subprocess.run(
            [str(verible_syntax), str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_syntax_package(self, verible_syntax: Path, tmp_path: Path):
        """Test parsing a package declaration."""
        input_file = tmp_path / "test.sv"
        input_file.write_text("package p;\nendpackage\n")

        result = subprocess.run(
            [str(verible_syntax), str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_syntax_module_with_ports(self, verible_syntax: Path, tmp_path: Path):
        """Test parsing module with ports."""
        input_file = tmp_path / "test.sv"
        input_file.write_text("module m(input a, b, output z);\nendmodule\n")

        result = subprocess.run(
            [str(verible_syntax), str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_syntax_always_block(self, verible_syntax: Path, tmp_path: Path):
        """Test parsing always block."""
        input_file = tmp_path / "test.sv"
        input_file.write_text("""module m;
  always @(posedge clk) begin
    q <= d;
  end
endmodule
""")

        result = subprocess.run(
            [str(verible_syntax), str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_syntax_empty_file(self, verible_syntax: Path, tmp_path: Path):
        """Test parsing empty file."""
        input_file = tmp_path / "empty.sv"
        input_file.write_text("")

        result = subprocess.run(
            [str(verible_syntax), str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_syntax_complex_module(self, verible_syntax: Path, tmp_path: Path):
        """Test parsing a more complex module."""
        input_file = tmp_path / "complex.sv"
        input_file.write_text("""module complex #(
  parameter WIDTH = 8
)(
  input wire clk,
  input wire rst_n,
  input wire [WIDTH-1:0] data_in,
  output reg [WIDTH-1:0] data_out
);

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      data_out <= '0;
    end else begin
      data_out <= data_in;
    end
  end

endmodule
""")

        result = subprocess.run(
            [str(verible_syntax), str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0


class TestVeribleSyntaxMultipleFiles:
    """Tests for multiple file handling."""

    def test_syntax_multiple_files(self, verible_syntax: Path, tmp_path: Path):
        """Test parsing multiple files."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        file1.write_text("module m1;\nendmodule\n")
        file2.write_text("module m2;\nendmodule\n")

        result = subprocess.run(
            [str(verible_syntax), str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

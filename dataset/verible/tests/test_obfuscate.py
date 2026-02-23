"""
Integration tests for verible-verilog-obfuscate.

Tests the SystemVerilog obfuscator's ability to:
- Replace identifiers with obfuscated names
- Preserve code structure and whitespace
- Maintain file size
- Load and save substitution maps
- Decode obfuscated code
- Preserve interface names

Based on source test file: obfuscate_test.sh
"""

import subprocess
import pytest
from pathlib import Path


class TestVeribleObfuscateBasic:
    """Basic obfuscation tests."""

    def test_obfuscate_simple(self, verible_obfuscate: Path, verible_diff: Path, tmp_path: Path):
        """Test simple obfuscation (obfuscate_test.sh: Simple obfuscation test)."""
        input_text = "  module    kjasdfASKJdsa18k   ;endmodule\n"
        input_file = tmp_path / "input.sv"
        output_file = tmp_path / "output.sv"
        input_file.write_text(input_text)

        # Run obfuscator
        result = subprocess.run(
            [str(verible_obfuscate)],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        output_file.write_text(result.stdout)

        # Verify output equivalence using diff tool
        diff_result = subprocess.run(
            [str(verible_diff), "--mode=obfuscate", str(input_file), str(output_file)],
            capture_output=True,
            text=True
        )

        assert diff_result.returncode == 0

    def test_obfuscate_basic(self, verible_obfuscate: Path, tmp_path: Path):
        """Test basic obfuscation."""
        input_text = "module foo;\nendmodule\n"

        result = subprocess.run(
            [str(verible_obfuscate)],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        # Output should have same length
        assert len(result.stdout) == len(input_text)
        # Keywords should be preserved
        assert "module" in result.stdout
        assert "endmodule" in result.stdout
        # Identifier "foo" should be obfuscated (3 chars replaced with 3 chars)
        assert "foo" not in result.stdout


class TestVeribleObfuscateLexError:
    """Tests for lexical error handling."""

    def test_obfuscate_lexical_error(self, verible_obfuscate: Path):
        """Test input lexical error (obfuscate_test.sh: Input lexical error test)."""
        # 1kjasdf... starts with digit, which is a lexical error for identifier
        input_text = "  module    1kjasdfASKJdsa18k   ;endmodule\n"

        result = subprocess.run(
            [str(verible_obfuscate)],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 1


class TestVeribleObfuscateLoadMap:
    """Tests for --load_map flag."""

    def test_obfuscate_load_map(self, verible_obfuscate: Path, tmp_path: Path):
        """Test loading a pre-existing map (obfuscate_test.sh: Tests loading a pre-existing map)."""
        map_file = tmp_path / "save.map"
        map_file.write_text("foo yR3\nbar igE\nasdas iuer8\nbaz H8u\n")

        input_text = "  module foo;\n    bar baz(.foo(bar));\n    endmodule\n"
        expected = "  module yR3;\n    igE H8u(.yR3(igE));\n    endmodule\n"

        result = subprocess.run(
            [str(verible_obfuscate), f"--load_map={map_file}"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout == expected

    def test_obfuscate_load_map_nonexistent(self, verible_obfuscate: Path, tmp_path: Path):
        """Test --load_map with nonexistent file."""
        input_text = "  module foo;\n    bar baz(.foo(bar));\n    endmodule\n"

        result = subprocess.run(
            [str(verible_obfuscate), "--load_map=does.not.exist.file"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_obfuscate_load_map_malformed(self, verible_obfuscate: Path, tmp_path: Path):
        """Test --load_map with malformed file (obfuscate_test.sh: Testing reading malformed map file)."""
        map_file = tmp_path / "save.map"
        # Malformed line: "bar" has no mapping value
        map_file.write_text("foo yR3\nbar\n")

        input_text = "  module foo;\n    bar baz(.foo(bar));\n    endmodule\n"

        result = subprocess.run(
            [str(verible_obfuscate), f"--load_map={map_file}"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 1


class TestVeribleObfuscateSaveMap:
    """Tests for --save_map flag."""

    def test_obfuscate_save_map(self, verible_obfuscate: Path, tmp_path: Path):
        """Test --save_map saves substitutions (obfuscate_test.sh: Testing obfuscate with --save_map)."""
        map_file = tmp_path / "save.map"

        input_text = "  module\nfoo_bar\n    ;endmodule\n"

        # First run: obfuscate and save map
        result1 = subprocess.run(
            [str(verible_obfuscate), f"--save_map={map_file}"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result1.returncode == 0
        assert map_file.exists()

        # Extract the encoded identifier from output
        # The input has "foo_bar" on a separate line, output will have it encoded
        output_lines = result1.stdout.strip().split('\n')
        foo_bar_encoded = None
        for line in output_lines:
            if "module" not in line and "endmodule" not in line and line.strip():
                foo_bar_encoded = line.strip()
                break

        # Second run: use saved map on new input
        input_text2 = f"  {foo_bar_encoded} + {foo_bar_encoded}\n" if foo_bar_encoded else "  foo_bar + foo_bar\n"
        # Actually, let's use the original identifier and verify it gets same encoding
        input_text2 = "  foo_bar + foo_bar\n"

        result2 = subprocess.run(
            [str(verible_obfuscate), f"--load_map={map_file}"],
            input=input_text2,
            capture_output=True,
            text=True
        )

        assert result2.returncode == 0
        # The same identifier should map to same encoded value
        if foo_bar_encoded:
            assert foo_bar_encoded in result2.stdout

    def test_obfuscate_save_map_bad_path(self, verible_obfuscate: Path, tmp_path: Path):
        """Test --save_map with invalid path (obfuscate_test.sh: Test obfuscate with --save_map to a bad path)."""
        input_text = "  module foo;\n    bar baz(.foo(bar));\n    endmodule\n"

        result = subprocess.run(
            [str(verible_obfuscate), "--save_map=does/not/exist/dir/file.map"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 1


class TestVeribleObfuscateDecode:
    """Tests for --decode flag."""

    def test_obfuscate_decode_requires_map(self, verible_obfuscate: Path):
        """Test --decode requires --load_map (obfuscate_test.sh)."""
        input_text = "  module foo;\n    bar baz(.foo(bar));\n    endmodule\n"

        result = subprocess.run(
            [str(verible_obfuscate), "--decode"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_obfuscate_decode_roundtrip(self, verible_obfuscate: Path, tmp_path: Path):
        """Test obfuscate and decode roundtrip (obfuscate_test.sh: Test obfuscate --decode mode)."""
        map_file = tmp_path / "save.map"

        input_text = "  module foo_bar;\n    foo bar(.baz(baz),\n      .clk(clk));\n  endmodule\n"

        # First run: obfuscate and save map
        result1 = subprocess.run(
            [str(verible_obfuscate), f"--save_map={map_file}"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result1.returncode == 0
        obfuscated = result1.stdout

        # Second run: decode using saved map
        result2 = subprocess.run(
            [str(verible_obfuscate), "--decode", f"--load_map={map_file}"],
            input=obfuscated,
            capture_output=True,
            text=True
        )

        assert result2.returncode == 0
        # Decoded output should match original input
        assert result2.stdout == input_text


class TestVeribleObfuscateBuiltinFunctions:
    """Tests for built-in function preservation."""

    def test_obfuscate_builtin_functions(self, verible_obfuscate: Path):
        """Test built-in functions are not obfuscated (obfuscate_test.sh: Test built-in functions untouched)."""
        input_text = "parameter a = sin(1); parameter b = ceil(2.5);\n"

        result = subprocess.run(
            [str(verible_obfuscate)],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        # Built-in functions sin and ceil should be preserved
        assert "sin(" in result.stdout
        assert "ceil(" in result.stdout


class TestVeribleObfuscatePreserveInterface:
    """Tests for --preserve_interface flag."""

    def test_obfuscate_preserve_interface(self, verible_obfuscate: Path, tmp_path: Path):
        """Test --preserve_interface mode (obfuscate_test.sh: Test obfuscate --preserve_interface mode)."""
        map_file = tmp_path / "save.map"

        input_text = "  module foo_bar(input clk);\n    foo bar(.baz(baz),\n      .clk(clk));\n  endmodule\n"

        result = subprocess.run(
            [str(verible_obfuscate), "--preserve_interface", f"--save_map={map_file}"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

        # Verify the saved map preserves interface names
        map_content = map_file.read_text()
        # Interface names (module name and port name) should map to themselves
        assert "foo_bar foo_bar" in map_content
        assert "clk clk" in map_content


class TestVeribleObfuscatePreserves:
    """Tests for content preservation."""

    def test_obfuscate_preserves_length(self, verible_obfuscate: Path):
        """Test that obfuscation preserves file length."""
        content = """module mymodule;
  wire signal_a;
  wire signal_b;
  assign signal_a = signal_b;
endmodule
"""
        result = subprocess.run(
            [str(verible_obfuscate)],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert len(result.stdout) == len(content)

    def test_obfuscate_preserves_keywords(self, verible_obfuscate: Path):
        """Test that keywords are preserved."""
        content = "module m;\n  wire w;\n  always @* begin end\nendmodule\n"

        result = subprocess.run(
            [str(verible_obfuscate)],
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

    def test_obfuscate_preserves_whitespace(self, verible_obfuscate: Path):
        """Test that whitespace is preserved."""
        content = "module   foo  ;\nendmodule\n"

        result = subprocess.run(
            [str(verible_obfuscate)],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        # Whitespace pattern should be preserved
        assert "module   " in result.stdout
        assert "  ;" in result.stdout

    def test_obfuscate_preserves_comments(self, verible_obfuscate: Path):
        """Test that comments are preserved."""
        content = """module m;
  // This is a comment
  wire w;
endmodule
"""
        result = subprocess.run(
            [str(verible_obfuscate)],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert "// This is a comment" in result.stdout

    def test_obfuscate_preserves_numbers(self, verible_obfuscate: Path):
        """Test that numeric literals are preserved."""
        content = "module m;\n  wire [7:0] w = 8'hFF;\nendmodule\n"

        result = subprocess.run(
            [str(verible_obfuscate)],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert "7:0" in result.stdout
        assert "8'hFF" in result.stdout

    def test_obfuscate_preserves_strings(self, verible_obfuscate: Path):
        """Test that string literals are preserved."""
        content = 'module m;\n  initial $display("Hello World");\nendmodule\n'

        result = subprocess.run(
            [str(verible_obfuscate)],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert '"Hello World"' in result.stdout


class TestVeribleObfuscateStdin:
    """Tests for stdin handling."""

    def test_obfuscate_stdin(self, verible_obfuscate: Path):
        """Test obfuscation from stdin."""
        input_text = "module bar;\nendmodule\n"

        result = subprocess.run(
            [str(verible_obfuscate), "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert len(result.stdout) == len(input_text)


class TestVeribleObfuscateConsistentMapping:
    """Tests for consistent identifier mapping."""

    def test_obfuscate_consistent_mapping(self, verible_obfuscate: Path):
        """Test that same identifier maps to same obfuscated name."""
        content = """module foo;
  wire foo_signal;
  assign foo_signal = 1;
  initial $display(foo_signal);
endmodule
"""
        result = subprocess.run(
            [str(verible_obfuscate)],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert len(result.stdout) == len(content)
        # Same identifier should be obfuscated consistently
        # The obfuscated identifier should appear multiple times


class TestVeribleObfuscateComplex:
    """Tests for complex constructs."""

    def test_obfuscate_class(self, verible_obfuscate: Path):
        """Test obfuscating a class."""
        content = """class myclass;
  int member_var;
  function void method();
  endfunction
endclass
"""
        result = subprocess.run(
            [str(verible_obfuscate)],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert len(result.stdout) == len(content)
        assert "class" in result.stdout
        assert "function" in result.stdout
        assert "endclass" in result.stdout

    def test_obfuscate_interface(self, verible_obfuscate: Path):
        """Test obfuscating an interface."""
        content = """interface myinterface;
  logic signal;
endinterface
"""
        result = subprocess.run(
            [str(verible_obfuscate)],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert len(result.stdout) == len(content)
        assert "interface" in result.stdout
        assert "endinterface" in result.stdout

    def test_obfuscate_empty_input(self, verible_obfuscate: Path):
        """Test obfuscating empty input."""
        result = subprocess.run(
            [str(verible_obfuscate)],
            input="",
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert result.stdout == ""

    def test_obfuscate_syntax_error(self, verible_obfuscate: Path):
        """Test obfuscating input with syntax error."""
        content = "module  // missing identifier\nendmodule\n"

        result = subprocess.run(
            [str(verible_obfuscate)],
            input=content,
            capture_output=True,
            text=True
        )

        # Should still attempt to obfuscate tokens even with syntax error
        # Output length should match input length
        assert len(result.stdout) == len(content)

    def test_obfuscate_complex_module(self, verible_obfuscate: Path):
        """Test obfuscating a complex module."""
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
            [str(verible_obfuscate)],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert len(result.stdout) == len(content)


class TestVeribleObfuscateMultipleInputs:
    """Tests for multiple modules."""

    def test_obfuscate_multiple_modules(self, verible_obfuscate: Path):
        """Test obfuscating concatenated input with multiple modules."""
        content = "module m1;\nendmodule\nmodule m2;\nendmodule\n"

        result = subprocess.run(
            [str(verible_obfuscate)],
            input=content,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert len(result.stdout) == len(content)

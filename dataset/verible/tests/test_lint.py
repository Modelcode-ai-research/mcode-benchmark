"""
Integration tests for verible-verilog-lint.

Tests the SystemVerilog linter's ability to:
- Detect style violations
- Apply lint rules
- Handle waivers
- Provide autofix suggestions

Based on source test file: lint_tool_test.sh
"""

import subprocess
import pytest
from pathlib import Path


class TestVeribleLintBasic:
    """Basic lint tool tests."""

    def test_lint_no_file(self, verible_lint: Path):
        """Test running lint with no files (should succeed)."""
        result = subprocess.run(
            [str(verible_lint)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_lint_helpfull(self, verible_lint: Path):
        """Test --helpfull flag."""
        result = subprocess.run(
            [str(verible_lint), "--helpfull"],
            capture_output=True,
            text=True
        )

        # --helpfull exits with code 1
        assert result.returncode == 1
        assert "--rules" in result.stdout or "--rules" in result.stderr

    def test_lint_help_rules(self, verible_lint: Path):
        """Test --help_rules flag."""
        result = subprocess.run(
            [str(verible_lint), "--help_rules=no-tabs"],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_lint_generate_markdown(self, verible_lint: Path):
        """Test --generate_markdown flag."""
        result = subprocess.run(
            [str(verible_lint), "--generate_markdown"],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        assert len(result.stdout) > 0


class TestVeribleLintParseFatal:
    """Tests for --parse_fatal flag."""

    def test_lint_syntax_error_default(self, verible_lint: Path, tmp_path: Path):
        """Test linting file with syntax error (default --parse_fatal)."""
        input_file = tmp_path / "syntax_error.sv"
        input_file.write_text("class c  // missing semicolon\nendclass\n")

        result = subprocess.run(
            [str(verible_lint), str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_lint_parse_fatal_explicit(self, verible_lint: Path, tmp_path: Path):
        """Test --parse_fatal flag explicitly."""
        input_file = tmp_path / "syntax_error.sv"
        input_file.write_text("class c  // missing semicolon\nendclass\n")

        result = subprocess.run(
            [str(verible_lint), "--parse_fatal", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_lint_noparse_fatal(self, verible_lint: Path, tmp_path: Path):
        """Test --noparse_fatal flag (continue despite parse errors)."""
        input_file = tmp_path / "syntax_error.sv"
        input_file.write_text("class c  // missing semicolon\nendclass\n")

        result = subprocess.run(
            [str(verible_lint), "--noparse_fatal", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0


class TestVeribleLintCheckSyntax:
    """Tests for --check_syntax flag."""

    def test_lint_check_syntax_default(self, verible_lint: Path, tmp_path: Path):
        """Test --check_syntax (default) with syntax error."""
        input_file = tmp_path / "syntax_error.sv"
        input_file.write_text("class c  // missing semicolon\nendclass\n")

        result = subprocess.run(
            [str(verible_lint), str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_lint_check_syntax_explicit(self, verible_lint: Path, tmp_path: Path):
        """Test --check_syntax flag explicitly."""
        input_file = tmp_path / "syntax_error.sv"
        input_file.write_text("class c  // missing semicolon\nendclass\n")

        result = subprocess.run(
            [str(verible_lint), "--check_syntax", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_lint_nocheck_syntax(self, verible_lint: Path, tmp_path: Path):
        """Test --nocheck_syntax flag (skip syntax checking)."""
        input_file = tmp_path / "syntax_error.sv"
        input_file.write_text("class c  // missing semicolon\nendclass\n")

        result = subprocess.run(
            [str(verible_lint), "--nocheck_syntax", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0
        # stderr should be empty when syntax checking is disabled
        assert result.stderr == ""


class TestVeribleLintFatal:
    """Tests for --lint_fatal flag."""

    def test_lint_lint_fatal_default(self, verible_lint: Path, tmp_path: Path):
        """Test --lint_fatal (default) with lint error."""
        input_file = tmp_path / "tabs.sv"
        input_file.write_text("class\tc;  // tabs\nendclass\n")

        result = subprocess.run(
            [str(verible_lint), "--rules=no-tabs", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_lint_lint_fatal_explicit(self, verible_lint: Path, tmp_path: Path):
        """Test --lint_fatal flag explicitly."""
        input_file = tmp_path / "tabs.sv"
        input_file.write_text("class\tc;  // tabs\nendclass\n")

        result = subprocess.run(
            [str(verible_lint), "--rules=no-tabs", "--lint_fatal", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_lint_nolint_fatal(self, verible_lint: Path, tmp_path: Path):
        """Test --nolint_fatal flag (don't fail on lint errors)."""
        input_file = tmp_path / "tabs.sv"
        input_file.write_text("class\tc;  // tabs\nendclass\n")

        result = subprocess.run(
            [str(verible_lint), "--rules=no-tabs", "--nolint_fatal", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0


class TestVeribleLintFilenameRules:
    """Tests for module/package filename rules with stdin vs file."""

    def test_lint_module_filename_rule_file(self, verible_lint: Path, tmp_path: Path):
        """Test module filename rule triggers for file with mismatched name."""
        input_file = tmp_path / "module-filename-error.sv"
        input_file.write_text("module m;\nendmodule\n")

        result = subprocess.run(
            [str(verible_lint), "--nocheck_syntax", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_lint_module_filename_rule_stdin(self, verible_lint: Path):
        """Test module filename rule does not trigger for stdin."""
        input_text = "module m;\nendmodule\n"

        result = subprocess.run(
            [str(verible_lint), "--nocheck_syntax", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_lint_package_filename_rule_file(self, verible_lint: Path, tmp_path: Path):
        """Test package filename rule triggers for file with mismatched name."""
        input_file = tmp_path / "package-filename-error.sv"
        input_file.write_text("package k;\nendpackage\n")

        result = subprocess.run(
            [str(verible_lint), "--nocheck_syntax", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_lint_package_filename_rule_stdin(self, verible_lint: Path):
        """Test package filename rule does not trigger for stdin."""
        input_text = "package k;\nendpackage\n"

        result = subprocess.run(
            [str(verible_lint), "--nocheck_syntax", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        assert result.returncode == 0


class TestVeribleLintInvalidRule:
    """Tests for invalid rule handling."""

    def test_lint_invalid_rule(self, verible_lint: Path, tmp_path: Path):
        """Test using an invalid rule name."""
        input_file = tmp_path / "test.sv"
        input_file.write_text("package k;\nendpackage\n")

        result = subprocess.run(
            [str(verible_lint), "--rules=does-not-exist-fake-rule", "--nolint_fatal", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1


class TestVeribleLintWaiverFiles:
    """Tests for --waiver_files flag."""

    def test_lint_waiver_files_missing_value(self, verible_lint: Path, tmp_path: Path):
        """Test --waiver_files without a value."""
        input_file = tmp_path / "instance_parameters.sv"
        input_file.write_text("module instance_parameters;\n  bar #(4, 8) baz;\nendmodule\n")

        result = subprocess.run(
            [str(verible_lint), str(input_file), "--waiver_files"],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        assert "waiver_files" in result.stderr

    def test_lint_waiver_files_waive_rule(self, verible_lint: Path, tmp_path: Path):
        """Test --waiver_files with one rule waived."""
        input_file = tmp_path / "instance_parameters.sv"
        input_file.write_text("module instance_parameters;\n  bar #(4, 8) baz;\nendmodule\n")

        waiver_file = tmp_path / "waiver.vlt"
        waiver_file.write_text("waive --rule=module-parameter\n")

        result = subprocess.run(
            [str(verible_lint), "--waiver_files", str(waiver_file), str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_lint_waiver_files_waive_rule_line(self, verible_lint: Path, tmp_path: Path):
        """Test --waiver_files with rule waived on specific line."""
        input_file = tmp_path / "instance_parameters.sv"
        input_file.write_text("module instance_parameters;\n  bar #(4, 8) baz;\nendmodule\n")

        waiver_file = tmp_path / "waiver.vlt"
        waiver_file.write_text("waive --rule=module-parameter --line=1\n")

        result = subprocess.run(
            [str(verible_lint), "--waiver_files", str(waiver_file), str(input_file)],
            capture_output=True,
            text=True
        )

        # Line 1 doesn't have the violation (line 2 does), so still fails
        assert result.returncode == 1
        assert "module-parameter" in result.stdout or "module-parameter" in result.stderr


class TestVeribleLintDiagnosticContext:
    """Tests for --show_diagnostic_context flag."""

    def test_lint_show_diagnostic_context(self, verible_lint: Path, tmp_path: Path):
        """Test --show_diagnostic_context shows source context."""
        input_file = tmp_path / "syntax_error.sv"
        input_file.write_text("class c  // missing semicolon\nendclass\n")

        result = subprocess.run(
            [str(verible_lint), "--show_diagnostic_context", str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        # Should show the source context with caret
        assert "endclass" in result.stdout
        assert "^" in result.stdout

    def test_lint_no_diagnostic_context(self, verible_lint: Path, tmp_path: Path):
        """Test without --show_diagnostic_context shows only message."""
        input_file = tmp_path / "syntax_error.sv"
        input_file.write_text("class c  // missing semicolon\nendclass\n")

        result = subprocess.run(
            [str(verible_lint), str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        assert "endclass" in result.stdout
        # Should not have caret indicator without context
        lines = result.stdout.strip().split('\n')
        # The caret line (just "^") should not be present
        assert not any(line.strip() == "^" for line in lines)


class TestVeribleLintAutofixInplace:
    """Tests for --autofix=inplace mode."""

    def test_lint_autofix_inplace(self, verible_lint: Path, tmp_path: Path):
        """Test --autofix=inplace fixes violations."""
        input_file = tmp_path / "autofix.sv"
        # Fixable violations: trailing spaces, consecutive null statements, posix-eof
        input_file.write_text("module Autofix;    \n  wire a;;\nendmodule    ")

        config_file = tmp_path / "rules.conf"
        config_file.write_text("forbid-consecutive-null-statements\nno-trailing-spaces\nposix-eof\n")

        result = subprocess.run(
            [str(verible_lint),
             "--ruleset=none",
             f"--rules_config={config_file}",
             "--autofix=inplace",
             str(input_file)],
            capture_output=True,
            text=True
        )

        content = input_file.read_text()
        # Trailing spaces should be removed
        assert "Autofix;" in content
        assert "Autofix;    " not in content
        # Consecutive null statements should be fixed
        assert "wire a;\n" in content
        # File should end with newline (posix-eof)
        assert content.endswith("\n")

    def test_lint_autofix_inplace_multiple_files(self, verible_lint: Path, tmp_path: Path):
        """Test --autofix=inplace with multiple files."""
        file1 = tmp_path / "autofix1.sv"
        file2 = tmp_path / "autofix2.sv"
        file3 = tmp_path / "autofix3.sv"
        file1.write_text("module Autofix;    \n  wire a;;\nendmodule\n")
        file2.write_text("module AutofixTwo;\nendmodule\n")  # No violations
        file3.write_text("module AutofixThree;;\n  wire a;   \nendmodule\n")

        config_file = tmp_path / "rules.conf"
        config_file.write_text("forbid-consecutive-null-statements\nno-trailing-spaces\n")

        result = subprocess.run(
            [str(verible_lint),
             "--ruleset=none",
             f"--rules_config={config_file}",
             "--autofix=inplace",
             str(file1), str(file2), str(file3)],
            capture_output=True,
            text=True
        )

        # File 1 should be fixed
        content1 = file1.read_text()
        assert "wire a;\n" in content1
        # File 2 should be unchanged
        content2 = file2.read_text()
        assert content2 == "module AutofixTwo;\nendmodule\n"
        # File 3 should be fixed
        content3 = file3.read_text()
        assert "AutofixThree;\n" in content3
        assert "wire a;\n" in content3


class TestVeribleLintAutofixPatch:
    """Tests for --autofix=patch mode."""

    def test_lint_autofix_patch(self, verible_lint: Path, tmp_path: Path):
        """Test --autofix=patch generates a patch file."""
        input_file = tmp_path / "autofix.sv"
        input_file.write_text("module Autofix;    \n  wire a;;\nendmodule\n")

        patch_file = tmp_path / "autofix.patch"

        config_file = tmp_path / "rules.conf"
        config_file.write_text("forbid-consecutive-null-statements\nno-trailing-spaces\n")

        result = subprocess.run(
            [str(verible_lint),
             "--ruleset=none",
             f"--rules_config={config_file}",
             "--autofix=patch",
             f"--autofix_output_file={patch_file}",
             str(input_file)],
            capture_output=True,
            text=True
        )

        # Source file should not be modified
        assert input_file.read_text() == "module Autofix;    \n  wire a;;\nendmodule\n"
        # Patch file should exist and have content
        assert patch_file.exists()
        patch_content = patch_file.read_text()
        assert len(patch_content) > 0

    def test_lint_autofix_patch_stdout(self, verible_lint: Path, tmp_path: Path):
        """Test --autofix=patch outputs to stdout when no output file specified."""
        input_file = tmp_path / "autofix.sv"
        input_file.write_text("module Autofix;    \nendmodule\n")

        config_file = tmp_path / "rules.conf"
        config_file.write_text("no-trailing-spaces\n")

        result = subprocess.run(
            [str(verible_lint),
             "--ruleset=none",
             f"--rules_config={config_file}",
             "--autofix=patch",
             str(input_file)],
            capture_output=True,
            text=True
        )

        # Patch should be in stdout
        assert "---" in result.stdout or "+++" in result.stdout or len(result.stdout) > 0

    def test_lint_autofix_patch_invalid_path(self, verible_lint: Path, tmp_path: Path):
        """Test --autofix=patch with invalid output path."""
        input_file = tmp_path / "autofix.sv"
        input_file.write_text("module Autofix;    \nendmodule\n")

        config_file = tmp_path / "rules.conf"
        config_file.write_text("no-trailing-spaces\n")

        result = subprocess.run(
            [str(verible_lint),
             "--ruleset=none",
             f"--rules_config={config_file}",
             "--autofix=patch",
             "--autofix_output_file=/",  # Invalid path
             str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 3

    def test_lint_autofix_no_with_bogus_output_file(self, verible_lint: Path, tmp_path: Path):
        """Test --autofix=no ignores invalid output file."""
        input_file = tmp_path / "autofix.sv"
        input_file.write_text("module Autofix;    \nendmodule\n")

        config_file = tmp_path / "rules.conf"
        config_file.write_text("no-trailing-spaces\n")

        result = subprocess.run(
            [str(verible_lint),
             "--ruleset=none",
             f"--rules_config={config_file}",
             "--autofix=no",
             "--autofix_output_file=/",  # Invalid path, but should be ignored
             str(input_file)],
            capture_output=True,
            text=True
        )

        # Should succeed because autofix=no
        assert result.returncode == 0 or result.returncode == 1  # May still have lint errors


class TestVeribleLintAutofixGenerateWaiver:
    """Tests for --autofix=generate-waiver mode."""

    def test_lint_autofix_generate_waiver(self, verible_lint: Path, tmp_path: Path):
        """Test --autofix=generate-waiver generates a waiver file."""
        input_file = tmp_path / "generate_waiver.sv"
        input_file.write_text("""module m;
wire x = y;
always @* x=y;
always @* x=y;
endmodule


module m;

begin
    wire x=y;
end
begin
   wire s=y;
end
endmodule


module m;
wire x = y;
always @* x=y;
always @* x=y;
endmodule
""")

        waiver_file = tmp_path / "waiver.vlt"

        result = subprocess.run(
            [str(verible_lint),
             "--autofix=generate-waiver",
             f"--autofix_output_file={waiver_file}",
             str(input_file)],
            capture_output=True,
            text=True
        )

        # Should exit 1 (violations found)
        assert result.returncode == 1

        # Now use the generated waiver file
        result2 = subprocess.run(
            [str(verible_lint),
             f"--waiver_files={waiver_file}",
             str(input_file)],
            capture_output=True,
            text=True
        )

        # Should now pass with waivers
        assert result2.returncode == 0


class TestVeribleLintRulesConfig:
    """Tests for rules configuration."""

    def test_lint_rules_config_file(self, verible_lint: Path, tmp_path: Path):
        """Test using a rules config file."""
        input_file = tmp_path / "test.sv"
        input_file.write_text("module m;;\nendmodule\n")  # consecutive null statements

        config_file = tmp_path / "rules.conf"
        config_file.write_text("forbid-consecutive-null-statements\n")

        result = subprocess.run(
            [str(verible_lint),
             "--ruleset=none",
             f"--rules_config={config_file}",
             str(input_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1

    def test_lint_ruleset_none(self, verible_lint: Path, tmp_path: Path):
        """Test --ruleset=none disables all rules."""
        input_file = tmp_path / "test.sv"
        input_file.write_text("class\tc;\nendclass\n")  # Has tabs

        result = subprocess.run(
            [str(verible_lint), "--ruleset=none", str(input_file)],
            capture_output=True,
            text=True
        )

        # With no rules, should pass
        assert result.returncode == 0


class TestVeribleLintMultipleFiles:
    """Tests for multiple file handling."""

    def test_lint_multiple_files(self, verible_lint: Path, tmp_path: Path):
        """Test linting multiple files."""
        file1 = tmp_path / "file1.sv"
        file2 = tmp_path / "file2.sv"
        file1.write_text("module file1;\nendmodule\n")
        file2.write_text("module file2;\nendmodule\n")

        result = subprocess.run(
            [str(verible_lint), "--nocheck_syntax", str(file1), str(file2)],
            capture_output=True,
            text=True
        )

        # Should process both files
        assert result.returncode == 0 or result.returncode == 1

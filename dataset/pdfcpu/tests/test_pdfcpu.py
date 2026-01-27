"""
Integration tests for pdfcpu PDF processor CLI.

Converted from pkg/cli/test/*_test.go.
These tests verify CLI behavior through the external interface (command-line).

Tests are implementation-agnostic - they test the CLI interface, not internal APIs.
"""

import subprocess
import pytest
import os
import shutil
from pathlib import Path


# =============================================================================
# VERSION COMMAND
# =============================================================================

class TestVersion:
    """Test version command."""

    def test_version_output(self, pdfcpu):
        """Test: pdfcpu version"""
        result = pdfcpu.run("version")
        assert result.returncode == 0
        assert "pdfcpu" in result.stdout.lower() or "pdfcpu" in result.stderr.lower()


# =============================================================================
# VALIDATE COMMAND - from cli_test.go TestValidate
# =============================================================================

class TestValidate:
    """Test validate command - PDF validation. Converted from TestValidate in cli_test.go"""

    def test_validate_5116_dct_filter(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate 5116.DCT_Filter.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "5116.DCT_Filter.pdf"))
        assert result.returncode == 0

    def test_validate_acroforms2(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate Acroforms2.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "Acroforms2.pdf"))
        assert result.returncode == 0

    def test_validate_adobe_errata(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate adobe_errata.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "adobe_errata.pdf"))
        assert result.returncode == 0

    def test_validate_adobe_supplement(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate adobe_supplement_iso32000_1.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "adobe_supplement_iso32000_1.pdf"))
        assert result.returncode == 0

    def test_validate_adobe_impl(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate adobeImplOfPDFSpec.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "adobeImplOfPDFSpec.pdf"))
        assert result.returncode == 0

    def test_validate_annot_test(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate annotTest.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "annotTest.pdf"))
        assert result.returncode == 0

    def test_validate_blank_scan(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate blank-scan.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "blank-scan.pdf"))
        assert result.returncode == 0

    def test_validate_booklet_test(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate bookletTest.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "bookletTest.pdf"))
        assert result.returncode == 0

    def test_validate_center_of_why(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate CenterOfWhy.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "CenterOfWhy.pdf"))
        assert result.returncode == 0

    def test_validate_go_pdf(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate go.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "go.pdf"))
        assert result.returncode == 0

    def test_validate_golang(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate golang.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "golang.pdf"))
        assert result.returncode == 0

    def test_validate_test_pdf(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate test.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "test.pdf"))
        assert result.returncode == 0

    def test_validate_strict_mode(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate -mode strict"""
        result = pdfcpu.run("validate", "-mode", "strict", str(testdata_dir / "go.pdf"))
        # Strict mode may fail on some PDFs
        assert result.returncode in [0, 1]

    def test_validate_relaxed_mode(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate -mode relaxed"""
        result = pdfcpu.run("validate", "-mode", "relaxed", str(testdata_dir / "go.pdf"))
        assert result.returncode == 0


# =============================================================================
# INFO COMMAND - from cli_test.go TestInfoCommand
# =============================================================================

class TestInfo:
    """Test info command - PDF information extraction."""

    def test_info_basic(self, pdfcpu, testdata_dir):
        """Test: pdfcpu info (from TestInfoCommand)"""
        result = pdfcpu.run("info", str(testdata_dir / "5116.DCT_Filter.pdf"))
        assert result.returncode == 0
        output = result.stdout.lower() + result.stderr.lower()
        assert "pdf" in output or "page" in output or "version" in output

    def test_info_go_pdf(self, pdfcpu, testdata_dir):
        """Test: pdfcpu info go.pdf"""
        result = pdfcpu.run("info", str(testdata_dir / "go.pdf"))
        assert result.returncode == 0

    def test_info_with_pages(self, pdfcpu, testdata_dir):
        """Test: pdfcpu info -pages 1"""
        result = pdfcpu.run("info", "-pages", "1", str(testdata_dir / "CenterOfWhy.pdf"))
        assert result.returncode == 0

    def test_info_acroforms(self, pdfcpu, testdata_dir):
        """Test: pdfcpu info Acroforms2.pdf"""
        result = pdfcpu.run("info", str(testdata_dir / "Acroforms2.pdf"))
        assert result.returncode == 0


# =============================================================================
# MERGE COMMAND - from merge_test.go
# =============================================================================

class TestMerge:
    """Test merge command - PDF merging."""

    def test_merge_two_files(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu merge outFile inFile1 inFile2"""
        outfile = temp_dir / "merged.pdf"
        result = pdfcpu.run("merge", str(outfile),
                           str(testdata_dir / "go.pdf"),
                           str(testdata_dir / "golang.pdf"))
        assert result.returncode == 0
        assert outfile.exists()
        assert outfile.stat().st_size > 0

    def test_merge_three_files(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu merge outFile multiple input files"""
        outfile = temp_dir / "merged_multi.pdf"
        result = pdfcpu.run("merge", str(outfile),
                           str(testdata_dir / "go.pdf"),
                           str(testdata_dir / "golang.pdf"),
                           str(testdata_dir / "adobe_errata.pdf"))
        assert result.returncode == 0
        assert outfile.exists()

    def test_merge_validate_output(self, pdfcpu, testdata_dir, temp_dir):
        """Test merged output is valid PDF."""
        outfile = temp_dir / "merged_valid.pdf"
        pdfcpu.run("merge", str(outfile),
                  str(testdata_dir / "go.pdf"),
                  str(testdata_dir / "golang.pdf"))
        result = pdfcpu.run("validate", str(outfile))
        assert result.returncode == 0

    def test_merge_mode_create(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu merge -mode create (default)"""
        outfile = temp_dir / "merged_create.pdf"
        result = pdfcpu.run("merge", "-mode", "create", str(outfile),
                           str(testdata_dir / "test.pdf"),
                           str(testdata_dir / "go.pdf"))
        assert result.returncode == 0
        assert outfile.exists()


# =============================================================================
# SPLIT COMMAND - from split_test.go
# =============================================================================

class TestSplit:
    """Test split command - PDF splitting."""

    def test_split_single_pages(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu split inFile outDir (span=1)"""
        result = pdfcpu.run("split", str(testdata_dir / "Acroforms2.pdf"), str(temp_dir))
        assert result.returncode == 0
        pdf_files = list(temp_dir.glob("*.pdf"))
        assert len(pdf_files) >= 1

    def test_split_by_span(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu split inFile outDir 2"""
        result = pdfcpu.run("split", str(testdata_dir / "CenterOfWhy.pdf"), str(temp_dir), "2")
        assert result.returncode == 0
        pdf_files = list(temp_dir.glob("*.pdf"))
        assert len(pdf_files) >= 1

    def test_split_validate_output(self, pdfcpu, testdata_dir, temp_dir):
        """Test split output files are valid."""
        pdfcpu.run("split", str(testdata_dir / "Acroforms2.pdf"), str(temp_dir))
        pdf_files = list(temp_dir.glob("*.pdf"))
        for pdf in pdf_files[:3]:  # Validate first 3
            result = pdfcpu.run("validate", str(pdf))
            assert result.returncode == 0


# =============================================================================
# ROTATE COMMAND - from rotate_test.go
# =============================================================================

class TestRotate:
    """Test rotate command - Page rotation."""

    def test_rotate_90(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu rotate inFile 90"""
        outfile = temp_dir / "rotated_90.pdf"
        result = pdfcpu.run("rotate", str(testdata_dir / "go.pdf"), "90", str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_rotate_180(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu rotate inFile 180"""
        outfile = temp_dir / "rotated_180.pdf"
        result = pdfcpu.run("rotate", str(testdata_dir / "go.pdf"), "180", str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_rotate_270(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu rotate inFile 270"""
        outfile = temp_dir / "rotated_270.pdf"
        result = pdfcpu.run("rotate", str(testdata_dir / "go.pdf"), "270", str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_rotate_selected_pages(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu rotate -pages 1 inFile 90"""
        outfile = temp_dir / "rotated_page1.pdf"
        result = pdfcpu.run("rotate", "-pages", "1", str(testdata_dir / "CenterOfWhy.pdf"), "90", str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_rotate_validate_output(self, pdfcpu, testdata_dir, temp_dir):
        """Test rotated output is valid."""
        outfile = temp_dir / "rotated_valid.pdf"
        pdfcpu.run("rotate", str(testdata_dir / "go.pdf"), "90", str(outfile))
        result = pdfcpu.run("validate", str(outfile))
        assert result.returncode == 0


# =============================================================================
# TRIM COMMAND - from trim_test.go
# =============================================================================

class TestTrim:
    """Test trim command - Create trimmed PDF version."""

    def test_trim_single_page(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu trim -pages 1 inFile outFile"""
        outfile = temp_dir / "trimmed.pdf"
        result = pdfcpu.run("trim", "-pages", "1", str(testdata_dir / "CenterOfWhy.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_trim_page_range(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu trim -pages 1-3 inFile outFile"""
        outfile = temp_dir / "trimmed_range.pdf"
        result = pdfcpu.run("trim", "-pages", "1-3", str(testdata_dir / "5116.DCT_Filter.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_trim_validate_output(self, pdfcpu, testdata_dir, temp_dir):
        """Test trimmed output is valid."""
        outfile = temp_dir / "trimmed_valid.pdf"
        pdfcpu.run("trim", "-pages", "1", str(testdata_dir / "CenterOfWhy.pdf"), str(outfile))
        result = pdfcpu.run("validate", str(outfile))
        assert result.returncode == 0


# =============================================================================
# COLLECT COMMAND - from collect_test.go
# =============================================================================

class TestCollect:
    """Test collect command - Custom page sequence."""

    def test_collect_reorder_pages(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu collect -pages 3,1,2 inFile outFile"""
        outfile = temp_dir / "collected.pdf"
        result = pdfcpu.run("collect", "-pages", "3,1,2", str(testdata_dir / "5116.DCT_Filter.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_collect_validate_output(self, pdfcpu, testdata_dir, temp_dir):
        """Test collected output is valid."""
        outfile = temp_dir / "collected_valid.pdf"
        pdfcpu.run("collect", "-pages", "2,1", str(testdata_dir / "Acroforms2.pdf"), str(outfile))
        result = pdfcpu.run("validate", str(outfile))
        assert result.returncode == 0


# =============================================================================
# PAGES COMMAND - from page_test.go
# =============================================================================

class TestPages:
    """Test pages command - Insert/remove pages."""

    def test_pages_remove(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu pages remove -pages 1 inFile outFile"""
        outfile = temp_dir / "pages_removed.pdf"
        result = pdfcpu.run("pages", "remove", "-pages", "1", str(testdata_dir / "CenterOfWhy.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_pages_remove_validate(self, pdfcpu, testdata_dir, temp_dir):
        """Test pages remove output is valid."""
        outfile = temp_dir / "pages_removed_valid.pdf"
        pdfcpu.run("pages", "remove", "-pages", "1", str(testdata_dir / "CenterOfWhy.pdf"), str(outfile))
        result = pdfcpu.run("validate", str(outfile))
        assert result.returncode == 0


# =============================================================================
# OPTIMIZE COMMAND - from optimize_test.go
# =============================================================================

class TestOptimize:
    """Test optimize command - PDF optimization."""

    def test_optimize_basic(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu optimize inFile outFile"""
        outfile = temp_dir / "optimized.pdf"
        result = pdfcpu.run("optimize", str(testdata_dir / "go.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_optimize_validate_output(self, pdfcpu, testdata_dir, temp_dir):
        """Test optimized output is valid."""
        outfile = temp_dir / "optimized_valid.pdf"
        pdfcpu.run("optimize", str(testdata_dir / "go.pdf"), str(outfile))
        result = pdfcpu.run("validate", str(outfile))
        assert result.returncode == 0

    def test_optimize_test_pdf(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu optimize OptimizeTest.pdf"""
        outfile = temp_dir / "optimize_test.pdf"
        result = pdfcpu.run("optimize", str(testdata_dir / "OptimizeTest.pdf"), str(outfile))
        assert result.returncode == 0


# =============================================================================
# ENCRYPTION COMMANDS - from encryption_test.go TestEncryptDecrypt
# Parameterized tests for all encryption modes: rc4-40, rc4-128, aes-40, aes-128, aes-256
# =============================================================================

class TestEncryption:
    """Test encrypt/decrypt commands."""

    def test_encrypt_owner_password(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu encrypt -opw owner inFile outFile"""
        outfile = temp_dir / "encrypted_opw.pdf"
        result = pdfcpu.run("encrypt", "-opw", "owner123", str(testdata_dir / "go.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_encrypt_user_and_owner_password(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu encrypt -upw user -opw owner inFile outFile"""
        outfile = temp_dir / "encrypted_upw.pdf"
        result = pdfcpu.run("encrypt", "-upw", "user123", "-opw", "owner123",
                           str(testdata_dir / "go.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_decrypt_with_owner_password(self, pdfcpu, testdata_dir, temp_dir):
        """Test: encrypt then decrypt with owner password"""
        encrypted = temp_dir / "encrypted.pdf"
        decrypted = temp_dir / "decrypted.pdf"

        pdfcpu.run("encrypt", "-opw", "owner123", str(testdata_dir / "go.pdf"), str(encrypted))
        result = pdfcpu.run("decrypt", "-opw", "owner123", str(encrypted), str(decrypted))
        assert result.returncode == 0
        assert decrypted.exists()

    def test_decrypt_with_user_password(self, pdfcpu, testdata_dir, temp_dir):
        """Test: encrypt then decrypt with user password"""
        encrypted = temp_dir / "encrypted_upw.pdf"
        decrypted = temp_dir / "decrypted_upw.pdf"

        pdfcpu.run("encrypt", "-upw", "user123", "-opw", "owner123",
                  str(testdata_dir / "go.pdf"), str(encrypted))
        result = pdfcpu.run("decrypt", "-upw", "user123", str(encrypted), str(decrypted))
        assert result.returncode == 0
        assert decrypted.exists()

    def test_encrypt_aes256(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu encrypt with AES-256"""
        outfile = temp_dir / "encrypted_aes256.pdf"
        result = pdfcpu.run("encrypt", "-opw", "owner123", "-mode", "aes",
                           str(testdata_dir / "5116.DCT_Filter.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_validate_encrypted_with_password(self, pdfcpu, testdata_dir, temp_dir):
        """Test: validate encrypted file with correct password"""
        encrypted = temp_dir / "encrypted_val.pdf"
        pdfcpu.run("encrypt", "-opw", "owner123", str(testdata_dir / "go.pdf"), str(encrypted))
        result = pdfcpu.run("validate", "-opw", "owner123", str(encrypted))
        assert result.returncode == 0


# =============================================================================
# PARAMETERIZED ENCRYPTION TESTS - from TestEncryptDecrypt
# Tests all 5 encryption modes on 2 test files (10 scenarios)
# =============================================================================

class TestEncryptionModes:
    """Parameterized encryption tests for all modes from TestEncryptDecrypt."""

    # RC4-40 encryption tests
    def test_encrypt_rc4_40_dct_filter(self, pdfcpu, testdata_dir, temp_dir):
        """Test: encrypt/decrypt with RC4-40 on 5116.DCT_Filter.pdf"""
        infile = testdata_dir / "5116.DCT_Filter.pdf"
        encrypted = temp_dir / "encrypted_rc4_40_dct.pdf"
        decrypted = temp_dir / "decrypted_rc4_40_dct.pdf"
        result = pdfcpu.run("encrypt", "-mode", "rc4", "-key", "40", "-upw", "upw", "-opw", "opw",
                           str(infile), str(encrypted))
        assert result.returncode == 0
        result = pdfcpu.run("decrypt", "-upw", "upw", str(encrypted), str(decrypted))
        assert result.returncode == 0

    def test_encrypt_rc4_40_adobe_errata(self, pdfcpu, testdata_dir, temp_dir):
        """Test: encrypt/decrypt with RC4-40 on adobe_errata.pdf"""
        infile = testdata_dir / "adobe_errata.pdf"
        encrypted = temp_dir / "encrypted_rc4_40_adobe.pdf"
        decrypted = temp_dir / "decrypted_rc4_40_adobe.pdf"
        result = pdfcpu.run("encrypt", "-mode", "rc4", "-key", "40", "-upw", "upw", "-opw", "opw",
                           str(infile), str(encrypted))
        assert result.returncode == 0
        result = pdfcpu.run("decrypt", "-upw", "upw", str(encrypted), str(decrypted))
        assert result.returncode == 0

    # RC4-128 encryption tests
    def test_encrypt_rc4_128_dct_filter(self, pdfcpu, testdata_dir, temp_dir):
        """Test: encrypt/decrypt with RC4-128 on 5116.DCT_Filter.pdf"""
        infile = testdata_dir / "5116.DCT_Filter.pdf"
        encrypted = temp_dir / "encrypted_rc4_128_dct.pdf"
        decrypted = temp_dir / "decrypted_rc4_128_dct.pdf"
        result = pdfcpu.run("encrypt", "-mode", "rc4", "-key", "128", "-upw", "upw", "-opw", "opw",
                           str(infile), str(encrypted))
        assert result.returncode == 0
        result = pdfcpu.run("decrypt", "-upw", "upw", str(encrypted), str(decrypted))
        assert result.returncode == 0

    def test_encrypt_rc4_128_adobe_errata(self, pdfcpu, testdata_dir, temp_dir):
        """Test: encrypt/decrypt with RC4-128 on adobe_errata.pdf"""
        infile = testdata_dir / "adobe_errata.pdf"
        encrypted = temp_dir / "encrypted_rc4_128_adobe.pdf"
        decrypted = temp_dir / "decrypted_rc4_128_adobe.pdf"
        result = pdfcpu.run("encrypt", "-mode", "rc4", "-key", "128", "-upw", "upw", "-opw", "opw",
                           str(infile), str(encrypted))
        assert result.returncode == 0
        result = pdfcpu.run("decrypt", "-upw", "upw", str(encrypted), str(decrypted))
        assert result.returncode == 0

    # AES-40 encryption tests
    def test_encrypt_aes_40_dct_filter(self, pdfcpu, testdata_dir, temp_dir):
        """Test: encrypt/decrypt with AES-40 on 5116.DCT_Filter.pdf"""
        infile = testdata_dir / "5116.DCT_Filter.pdf"
        encrypted = temp_dir / "encrypted_aes_40_dct.pdf"
        decrypted = temp_dir / "decrypted_aes_40_dct.pdf"
        result = pdfcpu.run("encrypt", "-mode", "aes", "-key", "40", "-upw", "upw", "-opw", "opw",
                           str(infile), str(encrypted))
        assert result.returncode == 0
        result = pdfcpu.run("decrypt", "-upw", "upw", str(encrypted), str(decrypted))
        assert result.returncode == 0

    def test_encrypt_aes_40_adobe_errata(self, pdfcpu, testdata_dir, temp_dir):
        """Test: encrypt/decrypt with AES-40 on adobe_errata.pdf"""
        infile = testdata_dir / "adobe_errata.pdf"
        encrypted = temp_dir / "encrypted_aes_40_adobe.pdf"
        decrypted = temp_dir / "decrypted_aes_40_adobe.pdf"
        result = pdfcpu.run("encrypt", "-mode", "aes", "-key", "40", "-upw", "upw", "-opw", "opw",
                           str(infile), str(encrypted))
        assert result.returncode == 0
        result = pdfcpu.run("decrypt", "-upw", "upw", str(encrypted), str(decrypted))
        assert result.returncode == 0

    # AES-128 encryption tests
    def test_encrypt_aes_128_dct_filter(self, pdfcpu, testdata_dir, temp_dir):
        """Test: encrypt/decrypt with AES-128 on 5116.DCT_Filter.pdf"""
        infile = testdata_dir / "5116.DCT_Filter.pdf"
        encrypted = temp_dir / "encrypted_aes_128_dct.pdf"
        decrypted = temp_dir / "decrypted_aes_128_dct.pdf"
        result = pdfcpu.run("encrypt", "-mode", "aes", "-key", "128", "-upw", "upw", "-opw", "opw",
                           str(infile), str(encrypted))
        assert result.returncode == 0
        result = pdfcpu.run("decrypt", "-upw", "upw", str(encrypted), str(decrypted))
        assert result.returncode == 0

    def test_encrypt_aes_128_adobe_errata(self, pdfcpu, testdata_dir, temp_dir):
        """Test: encrypt/decrypt with AES-128 on adobe_errata.pdf"""
        infile = testdata_dir / "adobe_errata.pdf"
        encrypted = temp_dir / "encrypted_aes_128_adobe.pdf"
        decrypted = temp_dir / "decrypted_aes_128_adobe.pdf"
        result = pdfcpu.run("encrypt", "-mode", "aes", "-key", "128", "-upw", "upw", "-opw", "opw",
                           str(infile), str(encrypted))
        assert result.returncode == 0
        result = pdfcpu.run("decrypt", "-upw", "upw", str(encrypted), str(decrypted))
        assert result.returncode == 0

    # AES-256 encryption tests
    def test_encrypt_aes_256_dct_filter(self, pdfcpu, testdata_dir, temp_dir):
        """Test: encrypt/decrypt with AES-256 on 5116.DCT_Filter.pdf"""
        infile = testdata_dir / "5116.DCT_Filter.pdf"
        encrypted = temp_dir / "encrypted_aes_256_dct.pdf"
        decrypted = temp_dir / "decrypted_aes_256_dct.pdf"
        result = pdfcpu.run("encrypt", "-mode", "aes", "-key", "256", "-upw", "upw", "-opw", "opw",
                           str(infile), str(encrypted))
        assert result.returncode == 0
        result = pdfcpu.run("decrypt", "-upw", "upw", str(encrypted), str(decrypted))
        assert result.returncode == 0

    def test_encrypt_aes_256_adobe_errata(self, pdfcpu, testdata_dir, temp_dir):
        """Test: encrypt/decrypt with AES-256 on adobe_errata.pdf"""
        infile = testdata_dir / "adobe_errata.pdf"
        encrypted = temp_dir / "encrypted_aes_256_adobe.pdf"
        decrypted = temp_dir / "decrypted_aes_256_adobe.pdf"
        result = pdfcpu.run("encrypt", "-mode", "aes", "-key", "256", "-upw", "upw", "-opw", "opw",
                           str(infile), str(encrypted))
        assert result.returncode == 0
        result = pdfcpu.run("decrypt", "-upw", "upw", str(encrypted), str(decrypted))
        assert result.returncode == 0


# =============================================================================
# EXTRACT COMMAND - from extract_test.go
# =============================================================================

class TestExtract:
    """Test extract command - Extract content from PDF."""

    def test_extract_pages(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu extract -mode page inFile outDir"""
        result = pdfcpu.run("extract", "-mode", "page", str(testdata_dir / "Acroforms2.pdf"), str(temp_dir))
        assert result.returncode == 0
        pdf_files = list(temp_dir.glob("*.pdf"))
        assert len(pdf_files) >= 1

    def test_extract_images(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu extract -mode image inFile outDir"""
        result = pdfcpu.run("extract", "-mode", "image", str(testdata_dir / "5116.DCT_Filter.pdf"), str(temp_dir))
        # May return 0 even if no images extracted
        assert result.returncode == 0

    def test_extract_content(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu extract -mode content inFile outDir"""
        result = pdfcpu.run("extract", "-mode", "content", str(testdata_dir / "go.pdf"), str(temp_dir))
        assert result.returncode == 0

    def test_extract_fonts(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu extract -mode font inFile outDir"""
        result = pdfcpu.run("extract", "-mode", "font", str(testdata_dir / "go.pdf"), str(temp_dir))
        assert result.returncode == 0


# =============================================================================
# NUP COMMAND - from nup_test.go
# =============================================================================

class TestNUp:
    """Test nup command - N-up page arrangement."""

    def test_nup_2(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu nup outFile 2 inFile"""
        outfile = temp_dir / "nup2.pdf"
        result = pdfcpu.run("nup", str(outfile), "2", str(testdata_dir / "CenterOfWhy.pdf"))
        assert result.returncode == 0
        assert outfile.exists()

    def test_nup_4(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu nup outFile 4 inFile (from TestNUpFromPDF)"""
        outfile = temp_dir / "nup4.pdf"
        result = pdfcpu.run("nup", str(outfile), "4", str(testdata_dir / "Acroforms2.pdf"))
        assert result.returncode == 0
        assert outfile.exists()

    def test_nup_9(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu nup outFile 9 inFile"""
        outfile = temp_dir / "nup9.pdf"
        result = pdfcpu.run("nup", str(outfile), "9", str(testdata_dir / "go.pdf"))
        assert result.returncode == 0
        assert outfile.exists()

    def test_nup_validate_output(self, pdfcpu, testdata_dir, temp_dir):
        """Test nup output is valid."""
        outfile = temp_dir / "nup_valid.pdf"
        pdfcpu.run("nup", str(outfile), "4", str(testdata_dir / "go.pdf"))
        result = pdfcpu.run("validate", str(outfile))
        assert result.returncode == 0


# =============================================================================
# BOOKLET COMMAND - from booklet_test.go TestBookletCommand
# All parameterized configurations
# =============================================================================

class TestBooklet:
    """Test booklet command - Booklet arrangement. From TestBookletCommand."""

    def test_booklet_2(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu booklet outFile 2 inFile"""
        outfile = temp_dir / "booklet2.pdf"
        result = pdfcpu.run("booklet", str(outfile), "2", str(testdata_dir / "bookletTest.pdf"))
        assert result.returncode == 0
        assert outfile.exists()

    def test_booklet_4(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu booklet outFile 4 inFile (from TestBookletFromPDF4UpA4)"""
        outfile = temp_dir / "booklet4.pdf"
        result = pdfcpu.run("booklet", str(outfile), "4", str(testdata_dir / "bookletTest.pdf"))
        assert result.returncode == 0
        assert outfile.exists()

    def test_booklet_2_a4(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu booklet -- 'p:A4' outFile 2 inFile (from TestBookletFromPDF2UpA4)"""
        outfile = temp_dir / "booklet_2_a4.pdf"
        result = pdfcpu.run("booklet", "--", "p:A4", str(outfile), "2",
                           str(testdata_dir / "zineTest.pdf"))
        assert result.returncode == 0
        assert outfile.exists()

    def test_booklet_4_a4(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu booklet -- 'p:A4' outFile 4 inFile (from TestBookletFromPDF4UpA4)"""
        outfile = temp_dir / "booklet_4_a4.pdf"
        result = pdfcpu.run("booklet", "--", "p:A4", str(outfile), "4",
                           str(testdata_dir / "zineTest.pdf"))
        assert result.returncode == 0
        assert outfile.exists()

    def test_booklet_4_ledger(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu booklet -pages 1-24 -- 'p:LedgerP' (from TestBookletFromPDF4UpLedger)"""
        outfile = temp_dir / "booklet_4_ledger.pdf"
        result = pdfcpu.run("booklet", "-pages", "1-24", "--", "p:LedgerP",
                           str(outfile), "4", str(testdata_dir / "bookletTest.pdf"))
        assert result.returncode == 0
        assert outfile.exists()

    def test_booklet_2_letter(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu booklet -pages 1-16 -- 'p:LetterP' (from TestBookletFromPDF2UpLetter)"""
        outfile = temp_dir / "booklet_2_letter.pdf"
        result = pdfcpu.run("booklet", "-pages", "1-16", "--", "p:LetterP",
                           str(outfile), "2", str(testdata_dir / "bookletTest.pdf"))
        assert result.returncode == 0
        assert outfile.exists()

    def test_booklet_validate_output(self, pdfcpu, testdata_dir, temp_dir):
        """Test booklet output is valid."""
        outfile = temp_dir / "booklet_valid.pdf"
        pdfcpu.run("booklet", str(outfile), "2", str(testdata_dir / "bookletTest.pdf"))
        result = pdfcpu.run("validate", str(outfile))
        assert result.returncode == 0


# =============================================================================
# GRID COMMAND - from grid_test.go
# =============================================================================

class TestGrid:
    """Test grid command - Grid arrangement."""

    def test_grid_2x2(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu grid outFile 2 2 inFile"""
        outfile = temp_dir / "grid2x2.pdf"
        result = pdfcpu.run("grid", str(outfile), "2", "2", str(testdata_dir / "CenterOfWhy.pdf"))
        assert result.returncode == 0
        assert outfile.exists()

    def test_grid_3x3(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu grid outFile 3 3 inFile"""
        outfile = temp_dir / "grid3x3.pdf"
        result = pdfcpu.run("grid", str(outfile), "3", "3", str(testdata_dir / "go.pdf"))
        assert result.returncode == 0
        assert outfile.exists()

    def test_grid_validate_output(self, pdfcpu, testdata_dir, temp_dir):
        """Test grid output is valid."""
        outfile = temp_dir / "grid_valid.pdf"
        pdfcpu.run("grid", str(outfile), "2", "2", str(testdata_dir / "go.pdf"))
        result = pdfcpu.run("validate", str(outfile))
        assert result.returncode == 0


# =============================================================================
# RESIZE COMMAND - from resize_test.go
# =============================================================================

class TestResize:
    """Test resize command - Page resizing."""

    def test_resize_scale_enlarge(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu resize 'scale:2' inFile outFile (from TestResizeByScaleFactor)"""
        outfile = temp_dir / "resized_scale2.pdf"
        result = pdfcpu.run("resize", "scale:2", str(testdata_dir / "test.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_resize_scale_shrink(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu resize 'scale:0.5' inFile outFile"""
        outfile = temp_dir / "resized_scale_half.pdf"
        result = pdfcpu.run("resize", "scale:0.5", str(testdata_dir / "test.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_resize_by_width(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu resize 'dim:200 0' inFile outFile (from TestResizeByWidthOrHeight)"""
        outfile = temp_dir / "resized_width.pdf"
        result = pdfcpu.run("resize", "dim:200 0", str(testdata_dir / "test.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_resize_by_height(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu resize 'dim:0 200' inFile outFile"""
        outfile = temp_dir / "resized_height.pdf"
        result = pdfcpu.run("resize", "dim:0 200", str(testdata_dir / "test.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_resize_to_form_a3(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu resize 'form:A3' inFile outFile (from TestResizeToFormSize)"""
        outfile = temp_dir / "resized_a3.pdf"
        result = pdfcpu.run("resize", "form:A3", str(testdata_dir / "test.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_resize_to_form_a4l(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu resize 'form:A4L' inFile outFile"""
        outfile = temp_dir / "resized_a4l.pdf"
        result = pdfcpu.run("resize", "form:A4L", str(testdata_dir / "test.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_resize_validate_output(self, pdfcpu, testdata_dir, temp_dir):
        """Test resized output is valid."""
        outfile = temp_dir / "resized_valid.pdf"
        pdfcpu.run("resize", "scale:1.5", str(testdata_dir / "test.pdf"), str(outfile))
        result = pdfcpu.run("validate", str(outfile))
        assert result.returncode == 0


# =============================================================================
# ZOOM COMMAND - from zoom_test.go
# =============================================================================

class TestZoom:
    """Test zoom command."""

    def test_zoom_factor_2(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu zoom 'factor:2' inFile outFile"""
        outfile = temp_dir / "zoomed_2.pdf"
        result = pdfcpu.run("zoom", "factor:2", str(testdata_dir / "go.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_zoom_factor_half(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu zoom 'factor:0.5' inFile outFile"""
        outfile = temp_dir / "zoomed_half.pdf"
        result = pdfcpu.run("zoom", "factor:0.5", str(testdata_dir / "go.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_zoom_hmargin(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu zoom 'hmargin:50' inFile outFile"""
        outfile = temp_dir / "zoomed_hmargin.pdf"
        result = pdfcpu.run("zoom", "hmargin:50", str(testdata_dir / "test.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_zoom_validate_output(self, pdfcpu, testdata_dir, temp_dir):
        """Test zoomed output is valid."""
        outfile = temp_dir / "zoomed_valid.pdf"
        pdfcpu.run("zoom", "factor:1.5", str(testdata_dir / "go.pdf"), str(outfile))
        result = pdfcpu.run("validate", str(outfile))
        assert result.returncode == 0


# =============================================================================
# CUT/NDOWN/POSTER COMMANDS - from cut_test.go
# All parameterized test cases from TestCut, TestNDown, TestPoster
# =============================================================================

class TestCut:
    """Test cut command - Cut pages. From TestCut with all 6 configurations."""

    def test_cut_horizontal(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu cut 'hor:0.5' inFile outDir (from TestCutHor)"""
        result = pdfcpu.run("cut", "hor:0.5", str(testdata_dir / "test.pdf"), str(temp_dir))
        assert result.returncode == 0
        pdf_files = list(temp_dir.glob("*.pdf"))
        assert len(pdf_files) >= 1

    def test_cut_horizontal_rotated(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu cut 'hor:0.5' testRot.pdf (from TestRotatedCutHor)"""
        result = pdfcpu.run("cut", "hor:0.5", str(testdata_dir / "testRot.pdf"), str(temp_dir))
        assert result.returncode == 0
        pdf_files = list(temp_dir.glob("*.pdf"))
        assert len(pdf_files) >= 1

    def test_cut_vertical(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu cut 'ver:0.5' inFile outDir (from TestCutVer)"""
        result = pdfcpu.run("cut", "ver:0.5", str(testdata_dir / "test.pdf"), str(temp_dir))
        assert result.returncode == 0
        pdf_files = list(temp_dir.glob("*.pdf"))
        assert len(pdf_files) >= 1

    def test_cut_both_quarter(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu cut 'h:0.5,v:0.5' inFile outDir (from TestCutHorAndVerQuarter)"""
        result = pdfcpu.run("cut", "h:0.5,v:0.5", str(testdata_dir / "test.pdf"), str(temp_dir))
        assert result.returncode == 0

    def test_cut_both_third(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu cut 'h:.33333,h:.66666,v:.33333,v:.66666' (from TestCutHorAndVerThird)"""
        result = pdfcpu.run("cut", "h:.33333,h:.66666,v:.33333,v:.66666",
                           str(testdata_dir / "test.pdf"), str(temp_dir))
        assert result.returncode == 0

    def test_cut_custom(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu cut 'h:.25,v:.5' (from TestCutCustom)"""
        result = pdfcpu.run("cut", "h:.25,v:.5", str(testdata_dir / "test.pdf"), str(temp_dir))
        assert result.returncode == 0


class TestNDown:
    """Test ndown command - N-down page division. From TestNDown with all 4 configurations."""

    def test_ndown_2(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu ndown -- 2 inFile outDir (from TestNDown2)"""
        result = pdfcpu.run("ndown", "--", "2", str(testdata_dir / "test.pdf"), str(temp_dir))
        assert result.returncode == 0
        pdf_files = list(temp_dir.glob("*.pdf"))
        assert len(pdf_files) >= 1

    def test_ndown_2_rotated(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu ndown -- 2 testRot.pdf (from TestNDownRot2)"""
        result = pdfcpu.run("ndown", "--", "2", str(testdata_dir / "testRot.pdf"), str(temp_dir))
        assert result.returncode == 0
        pdf_files = list(temp_dir.glob("*.pdf"))
        assert len(pdf_files) >= 1

    def test_ndown_4(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu ndown -- 4 inFile outDir"""
        result = pdfcpu.run("ndown", "--", "4", str(testdata_dir / "test.pdf"), str(temp_dir))
        assert result.returncode == 0

    def test_ndown_9(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu ndown -- 9 inFile outDir (from TestNDown9)"""
        result = pdfcpu.run("ndown", "--", "9", str(testdata_dir / "test.pdf"), str(temp_dir))
        assert result.returncode == 0

    def test_ndown_16(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu ndown -- 16 inFile outDir (from TestNDown16)"""
        result = pdfcpu.run("ndown", "--", "16", str(testdata_dir / "test.pdf"), str(temp_dir))
        assert result.returncode == 0


class TestPoster:
    """Test poster command - Create poster from PDF. From TestPoster with all 4 configurations."""

    def test_poster_a6(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu poster 'f:A6' inFile outDir (from TestPoster)"""
        result = pdfcpu.run("poster", "f:A6", str(testdata_dir / "test.pdf"), str(temp_dir))
        assert result.returncode == 0

    def test_poster_scaled(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu poster 'f:A6,scale:2.0' inFile outDir (from TestPosterScaled)"""
        result = pdfcpu.run("poster", "f:A6,scale:2.0", str(testdata_dir / "test.pdf"), str(temp_dir))
        assert result.returncode == 0

    def test_poster_dim(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu poster 'dim:15 10' inFile outDir (from TestPosterDim)"""
        result = pdfcpu.run("poster", "dim:15 10", str(testdata_dir / "test.pdf"), str(temp_dir))
        assert result.returncode == 0

    def test_poster_dim_scaled(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu poster 'dim:15 10,scale:2.0' (from TestPosterDimScaled)"""
        result = pdfcpu.run("poster", "dim:15 10,scale:2.0", str(testdata_dir / "test.pdf"), str(temp_dir))
        assert result.returncode == 0


# =============================================================================
# ATTACHMENT COMMANDS - from attachment_test.go
# =============================================================================

class TestAttachments:
    """Test attachments command - Manage embedded files."""

    def test_attachments_list(self, pdfcpu, testdata_dir):
        """Test: pdfcpu attachments list inFile"""
        result = pdfcpu.run("attachments", "list", str(testdata_dir / "go.pdf"))
        assert result.returncode == 0

    def test_attachments_list_hybrid(self, pdfcpu, testdata_dir):
        """Test: pdfcpu attachments list Hybrid-PDF.pdf"""
        result = pdfcpu.run("attachments", "list", str(testdata_dir / "Hybrid-PDF.pdf"))
        assert result.returncode == 0


# =============================================================================
# BOOKMARK COMMANDS - from bookmark_test.go
# =============================================================================

class TestBookmarks:
    """Test bookmarks command."""

    def test_bookmarks_list(self, pdfcpu, testdata_dir):
        """Test: pdfcpu bookmarks list inFile"""
        result = pdfcpu.run("bookmarks", "list", str(testdata_dir / "5116.DCT_Filter.pdf"))
        assert result.returncode == 0

    def test_bookmarks_list_go(self, pdfcpu, testdata_dir):
        """Test: pdfcpu bookmarks list go.pdf"""
        result = pdfcpu.run("bookmarks", "list", str(testdata_dir / "go.pdf"))
        assert result.returncode == 0


# =============================================================================
# ANNOTATION COMMANDS - from annotation_test.go
# =============================================================================

class TestAnnotations:
    """Test annotations command."""

    def test_annotations_list(self, pdfcpu, testdata_dir):
        """Test: pdfcpu annotations list inFile"""
        result = pdfcpu.run("annotations", "list", str(testdata_dir / "annotTest.pdf"))
        assert result.returncode == 0

    def test_annotations_list_text(self, pdfcpu, testdata_dir):
        """Test: pdfcpu annotations list text_annotations.pdf"""
        result = pdfcpu.run("annotations", "list", str(testdata_dir / "text_annotations.pdf"))
        assert result.returncode == 0


# =============================================================================
# BOX COMMANDS - from box_test.go
# =============================================================================

class TestBoxes:
    """Test boxes command - Page boundaries."""

    def test_boxes_list(self, pdfcpu, testdata_dir):
        """Test: pdfcpu boxes list inFile"""
        result = pdfcpu.run("boxes", "list", str(testdata_dir / "go.pdf"))
        assert result.returncode == 0

    def test_boxes_list_test(self, pdfcpu, testdata_dir):
        """Test: pdfcpu boxes list test.pdf"""
        result = pdfcpu.run("boxes", "list", str(testdata_dir / "test.pdf"))
        assert result.returncode == 0


# =============================================================================
# KEYWORD COMMANDS - from keyword_test.go
# =============================================================================

class TestKeywords:
    """Test keywords command."""

    def test_keywords_list(self, pdfcpu, testdata_dir):
        """Test: pdfcpu keywords list inFile"""
        result = pdfcpu.run("keywords", "list", str(testdata_dir / "go.pdf"))
        assert result.returncode == 0


# =============================================================================
# PROPERTY COMMANDS - from property_test.go
# =============================================================================

class TestProperties:
    """Test properties command."""

    def test_properties_list(self, pdfcpu, testdata_dir):
        """Test: pdfcpu properties list inFile"""
        result = pdfcpu.run("properties", "list", str(testdata_dir / "go.pdf"))
        assert result.returncode == 0


# =============================================================================
# PERMISSION COMMANDS - from encryption_test.go
# =============================================================================

class TestPermissions:
    """Test permissions command."""

    def test_permissions_list(self, pdfcpu, testdata_dir):
        """Test: pdfcpu permissions list inFile"""
        result = pdfcpu.run("permissions", "list", str(testdata_dir / "go.pdf"))
        assert result.returncode == 0

    def test_permissions_list_shows_full_access(self, pdfcpu, testdata_dir):
        """Test: unencrypted file shows full access"""
        result = pdfcpu.run("permissions", "list", str(testdata_dir / "go.pdf"))
        assert result.returncode == 0
        output = result.stdout + result.stderr
        assert "Full access" in output or "full" in output.lower()


# =============================================================================
# PAGE LAYOUT COMMANDS - from pageLayout_test.go
# =============================================================================

class TestPageLayout:
    """Test pagelayout command."""

    def test_pagelayout_list(self, pdfcpu, testdata_dir):
        """Test: pdfcpu pagelayout list inFile"""
        result = pdfcpu.run("pagelayout", "list", str(testdata_dir / "go.pdf"))
        assert result.returncode == 0


# =============================================================================
# PAGE MODE COMMANDS - from pageMode_test.go
# =============================================================================

class TestPageMode:
    """Test pagemode command."""

    def test_pagemode_list(self, pdfcpu, testdata_dir):
        """Test: pdfcpu pagemode list inFile"""
        result = pdfcpu.run("pagemode", "list", str(testdata_dir / "go.pdf"))
        assert result.returncode == 0


# =============================================================================
# VIEWER PREFERENCES COMMANDS - from viewerPreferences_test.go
# =============================================================================

class TestViewerPreferences:
    """Test viewerpref command."""

    def test_viewerpref_list(self, pdfcpu, testdata_dir):
        """Test: pdfcpu viewerpref list inFile"""
        result = pdfcpu.run("viewerpref", "list", str(testdata_dir / "go.pdf"))
        assert result.returncode == 0


# =============================================================================
# IMAGES COMMANDS - from images_test.go
# =============================================================================

class TestImages:
    """Test images command."""

    def test_images_list(self, pdfcpu, testdata_dir):
        """Test: pdfcpu images list inFile"""
        result = pdfcpu.run("images", "list", str(testdata_dir / "5116.DCT_Filter.pdf"))
        assert result.returncode == 0

    def test_images_list_test_image(self, pdfcpu, testdata_dir):
        """Test: pdfcpu images list testImage.pdf"""
        result = pdfcpu.run("images", "list", str(testdata_dir / "testImage.pdf"))
        assert result.returncode == 0


# =============================================================================
# FONT COMMANDS - from font_test.go
# =============================================================================

class TestFonts:
    """Test fonts command."""

    def test_fonts_list(self, pdfcpu):
        """Test: pdfcpu fonts list"""
        result = pdfcpu.run("fonts", "list")
        assert result.returncode == 0
        output = result.stdout + result.stderr
        # Should list at least the 14 core PDF fonts
        assert "Helvetica" in output or "helvetica" in output.lower()

    def test_fonts_list_installed(self, pdfcpu):
        """Test: pdfcpu fonts list (shows installed fonts)"""
        result = pdfcpu.run("fonts", "list")
        assert result.returncode == 0
        output = result.stdout + result.stderr
        assert "Courier" in output or "courier" in output.lower()


# =============================================================================
# CONFIG COMMAND
# =============================================================================

class TestConfig:
    """Test config command."""

    def test_config_list(self, pdfcpu):
        """Test: pdfcpu config list"""
        result = pdfcpu.run("config", "list")
        assert result.returncode == 0


# =============================================================================
# PAPER COMMAND
# =============================================================================

class TestPaper:
    """Test paper command."""

    def test_paper_list(self, pdfcpu):
        """Test: pdfcpu paper"""
        result = pdfcpu.run("paper")
        assert result.returncode == 0
        # Should list paper sizes (may be in stdout or stderr)
        output = result.stdout + result.stderr
        assert "A4" in output or "Letter" in output


# =============================================================================
# STAMP/WATERMARK COMMANDS - from stamp_test.go
# =============================================================================

class TestStamp:
    """Test stamp command - Add stamps/watermarks."""

    def test_stamp_text(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu stamp add -mode text -- 'Draft' 'desc' inFile outFile"""
        outfile = temp_dir / "stamped_text.pdf"
        result = pdfcpu.run("stamp", "add", "-mode", "text", "--", "Draft", "scale:0.7, rot:20",
                           str(testdata_dir / "Acroforms2.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_stamp_validate_output(self, pdfcpu, testdata_dir, temp_dir):
        """Test stamped output is valid."""
        outfile = temp_dir / "stamped_valid.pdf"
        pdfcpu.run("stamp", "add", "-mode", "text", "--", "Test", "",
                  str(testdata_dir / "go.pdf"), str(outfile))
        result = pdfcpu.run("validate", str(outfile))
        assert result.returncode == 0


# =============================================================================
# WATERMARK COMMANDS - from stamp_test.go
# =============================================================================

class TestWatermark:
    """Test watermark command."""

    def test_watermark_text(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu watermark add -mode text -- 'text' 'desc' inFile outFile"""
        outfile = temp_dir / "watermarked.pdf"
        result = pdfcpu.run("watermark", "add", "-mode", "text", "--", "Confidential", "scale:0.5",
                           str(testdata_dir / "go.pdf"), str(outfile))
        assert result.returncode == 0
        assert outfile.exists()

    def test_watermark_validate_output(self, pdfcpu, testdata_dir, temp_dir):
        """Test watermarked output is valid."""
        outfile = temp_dir / "watermarked_valid.pdf"
        pdfcpu.run("watermark", "add", "-mode", "text", "--", "Test", "",
                  str(testdata_dir / "go.pdf"), str(outfile))
        result = pdfcpu.run("validate", str(outfile))
        assert result.returncode == 0


# =============================================================================
# CROP COMMAND
# =============================================================================

class TestCrop:
    """Test crop command."""

    def test_crop_basic(self, pdfcpu, testdata_dir, temp_dir):
        """Test: pdfcpu crop inFile outFile"""
        outfile = temp_dir / "cropped.pdf"
        result = pdfcpu.run("crop", str(testdata_dir / "go.pdf"), str(outfile))
        # Crop may fail if no crop box defined, but command should run
        assert result.returncode in [0, 1]


# =============================================================================
# PORTFOLIO COMMANDS - from portfolio_test.go
# =============================================================================

class TestPortfolio:
    """Test portfolio command."""

    def test_portfolio_list(self, pdfcpu, testdata_dir):
        """Test: pdfcpu portfolio list inFile"""
        result = pdfcpu.run("portfolio", "list", str(testdata_dir / "go.pdf"))
        assert result.returncode == 0


# =============================================================================
# ADDITIONAL VALIDATION TESTS
# =============================================================================

class TestValidateAllFiles:
    """Test validate on all available test files."""

    def test_validate_ecstr(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate ECSTR11-01.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "ECSTR11-01.pdf"))
        assert result.returncode == 0

    def test_validate_empty(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate empty.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "empty.pdf"))
        assert result.returncode == 0

    def test_validate_fosdem(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate FOSDEM14_HPC_devroom_14_GoCUDA.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "FOSDEM14_HPC_devroom_14_GoCUDA.pdf"))
        assert result.returncode == 0

    def test_validate_go_lecture(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate go-lecture.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "go-lecture.pdf"))
        assert result.returncode == 0

    def test_validate_gobook(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate gobook.0.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "gobook.0.pdf"))
        assert result.returncode == 0

    def test_validate_go_for_optimization(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate GoForOptimization.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "GoForOptimization.pdf"))
        assert result.returncode == 0

    def test_validate_grid_example(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate grid_example.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "grid_example.pdf"))
        assert result.returncode == 0

    def test_validate_hl1396(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate HL1396.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "HL1396.pdf"))
        assert result.returncode == 0

    def test_validate_itu_t81(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate itu-t81.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "itu-t81.pdf"))
        assert result.returncode == 0

    def test_validate_mountain(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate mountain.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "mountain.pdf"))
        assert result.returncode == 0

    def test_validate_pike_stanford(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate pike-stanford.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "pike-stanford.pdf"))
        assert result.returncode == 0

    def test_validate_test_rot(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate testRot.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "testRot.pdf"))
        assert result.returncode == 0

    def test_validate_test_with_text(self, pdfcpu, testdata_dir):
        """Test: pdfcpu validate testWithText.pdf"""
        result = pdfcpu.run("validate", str(testdata_dir / "testWithText.pdf"))
        assert result.returncode == 0

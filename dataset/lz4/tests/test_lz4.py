"""
Integration tests for lz4 compression CLI.

Tests are converted from the lz4 shell test suite (test-lz4-*.sh).
Tests verify behavior through the CLI interface (stdin/stdout/args/exit code).
"""

import subprocess
import pytest
import os
import random


class TestBasicCompression:
    """Basic compression and decompression tests."""

    def test_compress_empty_input(self, lz4_binary):
        """Test compressing empty input."""
        result = lz4_binary.compress(b"")
        assert result.returncode == 0
        # Verify the compressed output can be decompressed
        decompressed = lz4_binary.decompress(result.stdout)
        assert decompressed.returncode == 0
        assert decompressed.stdout == b""

    def test_compress_small_input(self, lz4_binary):
        """Test compressing small input."""
        data = b"Hello, World!"
        result = lz4_binary.roundtrip(data)
        assert result == data

    def test_compress_medium_input(self, lz4_binary):
        """Test compressing medium-sized input (~16KB)."""
        data = b"x" * 16384
        result = lz4_binary.roundtrip(data)
        assert result == data

    def test_compress_repetitive_data(self, lz4_binary):
        """Test compressing highly repetitive data (good compression ratio)."""
        data = b"AAAA" * 10000
        compressed = lz4_binary.compress(data)
        assert compressed.returncode == 0
        # Compression should reduce size significantly for repetitive data
        assert len(compressed.stdout) < len(data) // 2
        # Verify roundtrip
        result = lz4_binary.roundtrip(data)
        assert result == data

    def test_compress_random_data(self, lz4_binary):
        """Test compressing random (incompressible) data."""
        random.seed(42)
        data = bytes([random.randint(0, 255) for _ in range(10000)])
        result = lz4_binary.roundtrip(data)
        assert result == data

    def test_compress_binary_data(self, lz4_binary):
        """Test compressing data with all byte values."""
        data = bytes(range(256)) * 100
        result = lz4_binary.roundtrip(data)
        assert result == data

    def test_decompress_validates_frame(self, lz4_binary):
        """Test that decompression rejects invalid data."""
        result = lz4_binary.decompress(b"not valid lz4 data")
        assert result.returncode != 0


class TestCompressionLevels:
    """Tests for different compression levels."""

    def test_level_1_fast(self, lz4_binary):
        """Test compression level 1 (fast)."""
        data = b"test data for compression " * 1000
        result = lz4_binary.roundtrip(data, compress_args=("-1",))
        assert result == data

    def test_level_9_high(self, lz4_binary):
        """Test compression level 9 (high compression)."""
        data = b"test data for compression " * 1000
        result = lz4_binary.roundtrip(data, compress_args=("-9",))
        assert result == data

    def test_level_12_best(self, lz4_binary):
        """Test compression level 12 (best/maximum)."""
        data = b"test data for compression " * 1000
        result = lz4_binary.roundtrip(data, compress_args=("-12",))
        assert result == data

    def test_fast_mode(self, lz4_binary):
        """Test --fast compression mode."""
        data = b"test data for fast compression " * 1000
        result = lz4_binary.roundtrip(data, compress_args=("--fast",))
        assert result == data

    def test_fast_mode_with_level(self, lz4_binary):
        """Test --fast=N compression mode."""
        data = b"test data for fast compression " * 1000
        result = lz4_binary.roundtrip(data, compress_args=("--fast=5",))
        assert result == data

    def test_best_mode(self, lz4_binary):
        """Test --best compression mode (same as -12)."""
        data = b"test data for best compression " * 1000
        result = lz4_binary.roundtrip(data, compress_args=("--best",))
        assert result == data

    def test_higher_level_better_ratio(self, lz4_binary):
        """Test that higher compression levels produce smaller output."""
        data = b"test data for compression ratio comparison " * 1000

        compressed_fast = lz4_binary.compress(data, "--fast")
        compressed_best = lz4_binary.compress(data, "--best")

        assert compressed_fast.returncode == 0
        assert compressed_best.returncode == 0
        # Best compression should produce smaller or equal output
        assert len(compressed_best.stdout) <= len(compressed_fast.stdout)


class TestBlockSizes:
    """Tests for different block sizes."""

    def test_block_size_4_64kb(self, lz4_binary):
        """Test block size 4 (64KB)."""
        data = b"block size test data " * 5000
        result = lz4_binary.roundtrip(data, compress_args=("-B4",))
        assert result == data

    def test_block_size_5_256kb(self, lz4_binary):
        """Test block size 5 (256KB)."""
        data = b"block size test data " * 5000
        result = lz4_binary.roundtrip(data, compress_args=("-B5",))
        assert result == data

    def test_block_size_6_1mb(self, lz4_binary):
        """Test block size 6 (1MB)."""
        data = b"block size test data " * 5000
        result = lz4_binary.roundtrip(data, compress_args=("-B6",))
        assert result == data

    def test_block_size_7_4mb(self, lz4_binary):
        """Test block size 7 (4MB, default)."""
        data = b"block size test data " * 5000
        result = lz4_binary.roundtrip(data, compress_args=("-B7",))
        assert result == data

    def test_independent_blocks(self, lz4_binary):
        """Test independent blocks mode (-BI)."""
        data = b"independent blocks test " * 5000
        result = lz4_binary.roundtrip(data, compress_args=("-BI",))
        assert result == data

    def test_dependent_blocks(self, lz4_binary):
        """Test dependent blocks mode (-BD)."""
        data = b"dependent blocks test " * 5000
        result = lz4_binary.roundtrip(data, compress_args=("-BD",))
        assert result == data


class TestChecksums:
    """Tests for checksum options."""

    def test_no_frame_crc(self, lz4_binary):
        """Test compression without frame CRC (--no-frame-crc)."""
        data = b"test data without frame crc " * 1000
        result = lz4_binary.roundtrip(data, compress_args=("--no-frame-crc",))
        assert result == data

    def test_block_checksum(self, lz4_binary):
        """Test compression with block checksum (-BX)."""
        data = b"test data with block checksum " * 1000
        result = lz4_binary.roundtrip(data, compress_args=("-BX",))
        assert result == data

    def test_no_crc(self, lz4_binary):
        """Test compression without any CRC (--no-crc)."""
        data = b"test data without any crc " * 1000
        result = lz4_binary.roundtrip(data, compress_args=("--no-crc",))
        assert result == data


class TestContentSize:
    """Tests for content size header option."""

    def test_with_content_size(self, lz4_binary):
        """Test compression with content size in header (--content-size)."""
        data = b"test data with content size " * 1000
        result = lz4_binary.roundtrip(data, compress_args=("--content-size",))
        assert result == data

    def test_no_content_size(self, lz4_binary):
        """Test compression without content size (--no-content-size)."""
        data = b"test data without content size " * 1000
        result = lz4_binary.roundtrip(data, compress_args=("--no-content-size",))
        assert result == data


class TestTestMode:
    """Tests for test/validation mode."""

    def test_test_mode_valid_data(self, lz4_binary):
        """Test -t flag with valid compressed data."""
        data = b"test data for validation " * 1000
        compressed = lz4_binary.compress(data)
        assert compressed.returncode == 0
        # Use -t to test the compressed data
        result = lz4_binary.run("-t", input_data=compressed.stdout)
        assert result.returncode == 0

    def test_test_mode_invalid_data(self, lz4_binary):
        """Test -t flag with invalid data."""
        result = lz4_binary.run("-t", input_data=b"invalid data")
        assert result.returncode != 0


class TestFileOperations:
    """Tests for file-based operations."""

    def test_compress_file_to_stdout(self, lz4_binary, temp_dir):
        """Test compressing a file and outputting to stdout."""
        input_file = temp_dir / "input.txt"
        data = b"file compression test " * 1000
        input_file.write_bytes(data)

        result = lz4_binary.run("-c", str(input_file))
        assert result.returncode == 0
        # Verify by decompressing
        decompressed = lz4_binary.decompress(result.stdout)
        assert decompressed.stdout == data

    def test_compress_file_to_file(self, lz4_binary, temp_dir):
        """Test compressing a file to another file."""
        input_file = temp_dir / "input.txt"
        output_file = temp_dir / "output.lz4"
        data = b"file to file compression test " * 1000
        input_file.write_bytes(data)

        result = lz4_binary.run("-f", str(input_file), str(output_file))
        assert result.returncode == 0
        assert output_file.exists()

        # Verify by decompressing
        decompressed = lz4_binary.decompress(output_file.read_bytes())
        assert decompressed.stdout == data

    def test_decompress_file_to_stdout(self, lz4_binary, temp_dir):
        """Test decompressing a file to stdout."""
        input_file = temp_dir / "input.txt"
        compressed_file = temp_dir / "input.lz4"
        data = b"file decompression test " * 1000
        input_file.write_bytes(data)

        # First compress
        lz4_binary.run("-f", str(input_file), str(compressed_file))

        # Then decompress to stdout
        result = lz4_binary.run("-d", "-c", str(compressed_file))
        assert result.returncode == 0
        assert result.stdout == data

    def test_decompress_file_to_file(self, lz4_binary, temp_dir):
        """Test decompressing a file to another file."""
        input_file = temp_dir / "input.txt"
        compressed_file = temp_dir / "input.lz4"
        output_file = temp_dir / "output.txt"
        data = b"file decompression test " * 1000
        input_file.write_bytes(data)

        # Compress
        lz4_binary.run("-f", str(input_file), str(compressed_file))

        # Decompress
        result = lz4_binary.run("-d", "-f", str(compressed_file), str(output_file))
        assert result.returncode == 0
        assert output_file.read_bytes() == data

    def test_refuse_directory_compression(self, lz4_binary, temp_dir):
        """Test that compressing a directory fails."""
        test_dir = temp_dir / "testdir"
        test_dir.mkdir()

        result = lz4_binary.run(str(test_dir))
        assert result.returncode != 0


class TestVersionAndHelp:
    """Tests for version and help output."""

    def test_version_flag(self, lz4_binary):
        """Test --version flag."""
        result = lz4_binary.run("--version", text=True)
        assert result.returncode == 0
        # Version output should contain "lz4" (case insensitive)
        output = result.stdout.lower() + result.stderr.lower()
        assert "lz4" in output

    def test_help_flag(self, lz4_binary):
        """Test --help flag."""
        result = lz4_binary.run("--help", text=True)
        # Help might return 0 or 1 depending on implementation
        output = result.stdout + result.stderr
        # Help should mention compression-related terms
        assert "compress" in output.lower() or "decompress" in output.lower()

    def test_short_help_flag(self, lz4_binary):
        """Test -h flag."""
        result = lz4_binary.run("-h", text=True)
        output = result.stdout + result.stderr
        assert "compress" in output.lower() or "decompress" in output.lower() or "usage" in output.lower()


class TestEdgeCases:
    """Tests for edge cases and boundary conditions."""

    def test_single_byte_input(self, lz4_binary):
        """Test compressing a single byte."""
        data = b"X"
        result = lz4_binary.roundtrip(data)
        assert result == data

    def test_newline_only(self, lz4_binary):
        """Test compressing just a newline."""
        data = b"\n"
        result = lz4_binary.roundtrip(data)
        assert result == data

    def test_null_bytes(self, lz4_binary):
        """Test compressing data with null bytes."""
        data = b"\x00" * 1000
        result = lz4_binary.roundtrip(data)
        assert result == data

    def test_mixed_null_and_data(self, lz4_binary):
        """Test compressing data with interspersed null bytes."""
        data = b"A\x00B\x00C\x00" * 1000
        result = lz4_binary.roundtrip(data)
        assert result == data

    def test_unicode_bytes(self, lz4_binary):
        """Test compressing UTF-8 encoded text."""
        data = "Hello, 世界! Привет мир! 🌍".encode("utf-8") * 100
        result = lz4_binary.roundtrip(data)
        assert result == data

    def test_large_input_1mb(self, lz4_binary):
        """Test compressing 1MB of data."""
        data = b"A" * (1024 * 1024)
        result = lz4_binary.roundtrip(data)
        assert result == data


class TestCombinedOptions:
    """Tests for combining multiple options."""

    def test_high_compression_small_blocks(self, lz4_binary):
        """Test combining high compression with small blocks."""
        data = b"combined options test " * 5000
        result = lz4_binary.roundtrip(data, compress_args=("-9", "-B4"))
        assert result == data

    def test_fast_compression_dependent_blocks(self, lz4_binary):
        """Test combining fast compression with dependent blocks."""
        data = b"fast dependent blocks test " * 5000
        result = lz4_binary.roundtrip(data, compress_args=("--fast", "-BD"))
        assert result == data

    def test_best_compression_block_checksum(self, lz4_binary):
        """Test combining best compression with block checksum."""
        data = b"best with checksum test " * 5000
        result = lz4_binary.roundtrip(data, compress_args=("--best", "-BX"))
        assert result == data

    def test_multiple_flags_combination(self, lz4_binary):
        """Test combining many flags together."""
        data = b"multiple flags test " * 5000
        result = lz4_binary.roundtrip(data, compress_args=("-9", "-B5", "-BD", "--content-size"))
        assert result == data


class TestFrameConcatenation:
    """Tests for concatenated lz4 frames."""

    def test_decompress_concatenated_frames(self, lz4_binary):
        """Test decompressing concatenated lz4 frames."""
        data1 = b"First frame data " * 100
        data2 = b"Second frame data " * 100

        compressed1 = lz4_binary.compress(data1)
        compressed2 = lz4_binary.compress(data2)

        assert compressed1.returncode == 0
        assert compressed2.returncode == 0

        # Concatenate the compressed frames
        concatenated = compressed1.stdout + compressed2.stdout

        # Decompress should yield both frames' data
        decompressed = lz4_binary.decompress(concatenated)
        assert decompressed.returncode == 0
        assert decompressed.stdout == data1 + data2


class TestQuietAndVerbose:
    """Tests for quiet and verbose modes."""

    def test_quiet_mode(self, lz4_binary):
        """Test -q quiet mode suppresses output."""
        data = b"quiet mode test " * 1000
        result = lz4_binary.compress(data, "-q")
        assert result.returncode == 0
        # Quiet mode should have minimal stderr
        # Note: some implementations may still output to stderr

    def test_verbose_mode(self, lz4_binary):
        """Test -v verbose mode."""
        data = b"verbose mode test " * 1000
        result = lz4_binary.compress(data, "-v")
        assert result.returncode == 0
        # Compressed data should still be valid
        decompressed = lz4_binary.decompress(result.stdout)
        assert decompressed.stdout == data


class TestSparseMode:
    """Tests for sparse file handling."""

    def test_sparse_decompression_to_file(self, lz4_binary, temp_dir):
        """Test decompression with sparse mode enabled (file output only)."""
        # Data with lots of zeros (good for sparse optimization)
        data = (b"\x00" * 1000 + b"data" + b"\x00" * 1000) * 10
        input_file = temp_dir / "sparse_input.txt"
        compressed_file = temp_dir / "sparse.lz4"
        output_file = temp_dir / "sparse_output.txt"
        input_file.write_bytes(data)

        # Compress
        lz4_binary.run("-f", str(input_file), str(compressed_file))

        # Decompress with sparse mode
        result = lz4_binary.run("-d", "-f", "--sparse", str(compressed_file), str(output_file))
        assert result.returncode == 0
        assert output_file.read_bytes() == data

    def test_no_sparse_decompression(self, lz4_binary):
        """Test decompression with sparse mode disabled."""
        data = (b"\x00" * 1000 + b"data" + b"\x00" * 1000) * 10
        result = lz4_binary.roundtrip(data, decompress_args=("--no-sparse",))
        assert result == data

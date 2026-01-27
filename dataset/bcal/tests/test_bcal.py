"""
Tests for bcal (Byte CALculator) CLI.

Converted from the original bcal test suite:
https://github.com/jarun/bcal/blob/master/test.py

These tests verify:
- Storage unit conversions (B, KB, MB, GB, TB, KiB, MiB, GiB, TiB)
- Arithmetic operations with storage units
- Base conversion (binary, decimal, hexadecimal)
- Error handling for invalid inputs
- 128-bit precision arithmetic
"""

import pytest


# Test cases: (args_tuple, expected_output)
# Args are passed to bcal CLI, expected output is the stdout/stderr combined
TEST_CASES = [
    # Basic unit conversions (0-3)
    (('-m', '10', 'mb'), b'10000000 B\n'),
    (('-m', '10', 'TiB'), b'10995116277760 B\n'),
    (('-m', '.1', '   KIb    '), b'102 B\n'),
    (('-m', '.1', 'KB  '), b'100 B\n'),

    # Unknown unit error (4)
    (('-m', '10', 'lb'), b'ERROR: unknown unit\n'),

    # Arithmetic with hex and mixed units (5-7)
    (('-m', "0x4         kb   *  2     +   5        mib"), b'5250880 B\n'),
    (('-m', "5*5*5*5     mIB"), b'655360000 B\n'),
    (('-m', "5mb*5*5*5"), b'625000000 B\n'),

    # Division with truncation warning (8)
    (('-m', "5 tb / 12"), b'WARNING: result truncated\n416666666666 B\n'),

    # Complex expressions (9-13)
    (('-m', "2kb+3mb/4*5+5*56mb"), b'283752000 B\n'),
    (('-m', "( 5 * 3) * (4 * 7 b)"), b'420 B\n'),
    (('-m', "( 5 * 3 + 8) * (4 * 7 b)"), b'644 B\n'),
    (('-m', "( 5 * (3 + 8 )) * (4 * 7 b )"), b'1540 B\n'),
    (('-m', "( 5 ) * 2 mib"), b'10485760 B\n'),

    # Subtraction operations (14-15)
    (('-m', "3   mb -  2    mib"), b'902848 B\n'),
    (('-m', "2mb-3mib"), b'ERROR: negative result\n'),

    # Negative token errors (16-17)
    (('-m', "2 mib * -2"), b'ERROR: negative token\n'),
    (('-m', "2mib*-2"), b'ERROR: negative token\n'),

    # Division producing unitless results (18-20)
    (('-m', "2giB*2/2"), b'2147483648 B\n'),
    (('-m', "1miB / 4 kib"), b'256\n'),
    (('-m', "(2giB*2)/2kib"), b'2097152\n'),

    # Division by zero (21)
    (('-m', "1b / 0"), b'ERROR: division by 0\n'),

    # Unknown unit (22)
    (('-m', "2qB*2"), b'ERROR: unknown unit\n'),

    # Nested parentheses (23-28)
    (('-m', "((2giB)*2/2)"), b'2147483648 B\n'),
    (('-m', "((2giB)*(2/2)"), b'ERROR: unbalanced expression\n'),
    (('-m', "((2giB)*1)/(2/2))"), b'ERROR: unbalanced expression\n'),
    (('-m', "((2giB)*1)/(2/2)"), b'2147483648 B\n'),
    (('-m', "(((2giB)*)2/2)"), b'ERROR: invalid token\n'),
    (('-m', "(2giB)*2*"), b'ERROR: invalid token\n'),

    # 128-bit precision numbers (29-32)
    (('-m', '0b11111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111', 'b'), b'340282366920938463463374607431768211455 B\n'),
    (('-m', '0xffffffffffffffffffffffffffffffff', 'b'), b'340282366920938463463374607431768211455 B\n'),
    (('-m', '340282366920938463463374607431768211455', 'b'), b'340282366920938463463374607431768211455 B\n'),
    (('-m', '0xffffffffffffffff', 'b'), b'18446744073709551615 B\n'),

    # Truncation and division edge cases (33-38)
    (('-m', "2b / 3"), b'WARNING: result truncated\n0 B\n'),
    (('-m', "2 kIb/((3 ) )"), b'WARNING: result truncated\n682 B\n'),
    (('-m', "2 gIb/ - 3"), b'ERROR: negative token\n'),
    (('-m', "(2) kIb/((3))"), b'ERROR: invalid expression\n'),
    (('-m', "(2) 4 kIb/((3))"), b'WARNING: result truncated\nERROR: invalid expression\n'),
    (('-m', "(2) 4 kIb/((3))(2)"), b'WARNING: result truncated\nERROR: invalid expression\n'),

    # Unit mismatch (39)
    (('-m', "2 / 3 tib   "), b'ERROR: unit mismatch in /\n'),

    # Simple values (40-42)
    (('-m', " 1000 "), b'1000 B\n'),
    (('-m', " 0x1234mib  "), b'4886364160 B\n'),
    (('-m', "        "), b'ERROR: invalid value\n'),

    # Hex expressions (43-48)
    (('-m', "0x18mb"), b'24000000 B\n'),
    (('-m', "0x18mb", "kb"), b'ERROR: malformed input\n'),
    (('-m', "0x18mb82"), b'ERROR: malformed input\n'),
    (('-m', "0x18mbc4"), b'ERROR: malformed input\n'),
    (('-m', "0x18mb 82"), b'ERROR: malformed input\n'),
    (('-m', "0x18mb", "82"), b'ERROR: unknown unit\n'),

    # Base conversion (-c flag) tests (49-56)
    (("-c", "0b"), b'ERROR: invalid input\n\n'),
    (("-c", "0x"), b'ERROR: invalid input\n\n'),
    (("-c", "0"), b' (b) 0\n (d) 0\n (h) 0x0\n\n'),
    (("-c", "0b11111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111"), b' (b) 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111\n (d) 340282366920938463463374607431768211455\n (h) 0xffffffffffffffffffffffffffffffff\n\n'),
    (("-c", "0xffffffffffffffffffffffffffffffff"), b' (b) 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111\n (d) 340282366920938463463374607431768211455\n (h) 0xffffffffffffffffffffffffffffffff\n\n'),
    (("-c", "340282366920938463463374607431768211455"), b' (b) 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111\n (d) 340282366920938463463374607431768211455\n (h) 0xffffffffffffffffffffffffffffffff\n\n'),
    (("-c", "0b1111111111111111111111111111111111111111111111111111111111111111"), b' (b) 11111111 11111111 11111111 11111111 11111111 11111111 11111111 11111111\n (d) 18446744073709551615\n (h) 0xffffffffffffffff\n\n'),
    (("-c", "0b111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111"), b'ERROR: invalid input\n\n'),

    # Division producing unitless (57-58)
    (('-m', "1kib/ 4kb"), b'WARNING: result truncated\n0\n'),
    (('-m', "0kib /4kb"), b'0\n'),

    # Invalid brackets and operators (59-62)
    (('-m', "{10+2"), b'ERROR: first brackets only\n'),
    (('-m', "10 + 2]"), b'ERROR: first brackets only\n'),
    (('-m', "2 >>> 2"), b'ERROR: invalid sequence >>>\n'),
    (('-m', "2 b<3"), b'ERROR: invalid operator <\n'),

    # Bitwise shift operations (63)
    (('-m', "(2giB * 2) / (2kib >> 2)"), b'8388608\n'),

    # bc mode test (64)
    (('-b', "9876543210.987654321 * 123456789.123456789"), b'1219326312467611632.3609205901\n'),

    # Pure arithmetic (65)
    (("4 + 3 - 2 + 10 * 5 / 2 + 7 - 6 + 9 - 10 / 5 * 2",), b'36\n'),

    # Arithmetic with byte units (66)
    (('-m', "4b + 3b - 2b + 10b * 5 / 2 + 7b - 6b + 9b - 10b / 5 * 2"), b'36 B\n'),

    # Hex arithmetic (67-68)
    (('-m', "0xff / 0xf + 1337"), b'1354\n'),
    (('-m', "(0xff giB * 2) / (2kib >> 2)"), b'1069547520\n'),

    # Floating point with GiB (69)
    (('-m', "(2.2giB * 2) / (2.2kib >> 2)"), b'WARNING: result truncated\n8391587\n'),

    # Hex byte values (70-71)
    (('-m', "0xbb b * 2"), b'374 B\n'),
    (('-m', "0xbb * 2"), b'374\n'),

    # bc mode with commas (72)
    (('-b', "(50,000 - 2,000) * 1,500"), b'72000000\n'),
]


@pytest.mark.parametrize('args,expected', TEST_CASES)
def test_bcal_output(bcal_runner, args, expected):
    """Test bcal CLI output matches expected result."""
    result = bcal_runner.run(*args)
    # Combine stdout and stderr for comparison (bcal outputs errors to stdout)
    actual = result.stdout if result.stdout else b''
    if result.stderr:
        actual = result.stderr + actual
    # The original tests use stderr for some error messages
    # Try both stdout-only and combined
    if actual != expected:
        actual = result.stdout + (result.stderr if result.stderr else b'')
    if actual != expected:
        actual = (result.stderr if result.stderr else b'') + result.stdout
    if actual != expected:
        # Just use stdout as most outputs go there
        actual = result.stdout
    assert actual == expected, f"Expected {expected!r}, got stdout={result.stdout!r}, stderr={result.stderr!r}"

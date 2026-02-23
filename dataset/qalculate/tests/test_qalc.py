"""
Integration tests for qalc mathematical calculator CLI.

Total: 564 tests
Tests verify that the CLI produces correct output for mathematical expressions.

Generated from libqalculate batch test files.
Excluded: tests requiring external files, uncertainty notation, or unicode output settings.
"""

import subprocess
import pytest

class TestBitwise:
    """Tests from bitwise.batch - 24 tests."""

    def test_bitwise_000_1(self, qalc_runner):
        """Test: ¬1"""
        result = qalc_runner.evaluate("¬1")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_001_0(self, qalc_runner):
        """Test: ~0"""
        result = qalc_runner.evaluate("~0")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_002_1(self, qalc_runner):
        """Test: ~-1"""
        result = qalc_runner.evaluate("~-1")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_003_812(self, qalc_runner):
        """Test: ~ -812"""
        result = qalc_runner.evaluate("~ -812")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "811"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_004_0_0(self, qalc_runner):
        """Test: 0 >> 0"""
        result = qalc_runner.evaluate("0 >> 0")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_005_0_1(self, qalc_runner):
        """Test: 0 >> 1"""
        result = qalc_runner.evaluate("0 >> 1")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_006_18_2(self, qalc_runner):
        """Test: 18 >> 2"""
        result = qalc_runner.evaluate("18 >> 2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_007_11_0(self, qalc_runner):
        """Test: 11 >> 0"""
        result = qalc_runner.evaluate("11 >> 0")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "11"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_008_11_0(self, qalc_runner):
        """Test: -11 >> 0"""
        result = qalc_runner.evaluate("-11 >> 0")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-11"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_009_18_1(self, qalc_runner):
        """Test: -18 >> 1"""
        result = qalc_runner.evaluate("-18 >> 1")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-9"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_010_0_0(self, qalc_runner):
        """Test: 0 << 0"""
        result = qalc_runner.evaluate("0 << 0")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_011_0_1(self, qalc_runner):
        """Test: 0 << 1"""
        result = qalc_runner.evaluate("0 << 1")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_012_18_0(self, qalc_runner):
        """Test: 18 << 0"""
        result = qalc_runner.evaluate("18 << 0")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "18"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_013_18_1(self, qalc_runner):
        """Test: 18 << 1"""
        result = qalc_runner.evaluate("18 << 1")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "36"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_014_18_2(self, qalc_runner):
        """Test: -18 << 2"""
        result = qalc_runner.evaluate("-18 << 2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-72"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_015_0b1011_0010_0b0111_0001_to_bin8(self, qalc_runner):
        """Test: 0b1011 0010 ∨ 0b0111 0001 to bin8"""
        result = qalc_runner.evaluate("0b1011 0010 ∨ 0b0111 0001 to bin8")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1111 0011"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_016_0b0101_0b1001_to_bin4(self, qalc_runner):
        """Test: 0b0101 | 0b1001 to bin4"""
        result = qalc_runner.evaluate("0b0101 | 0b1001 to bin4")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1101"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_017_0b1011_0010_0b0111_0001_to_bin8(self, qalc_runner):
        """Test: 0b1011 0010 ∧ 0b0111 0001 to bin8"""
        result = qalc_runner.evaluate("0b1011 0010 ∧ 0b0111 0001 to bin8")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0011 0000"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_018_0b1011_0010_0b0111_0001_to_bin8(self, qalc_runner):
        """Test: 0b1011 0010 & 0b0111 0001 to bin8"""
        result = qalc_runner.evaluate("0b1011 0010 & 0b0111 0001 to bin8")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0011 0000"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_019_0b1011_0010_xor_0b0111_0001_to_bin8(self, qalc_runner):
        """Test: 0b1011 0010 xor 0b0111 0001 to bin8"""
        result = qalc_runner.evaluate("0b1011 0010 xor 0b0111 0001 to bin8")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1100 0011"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_020_0b1011_0010_0b0111_0001_to_bin8(self, qalc_runner):
        """Test: 0b1011 0010 ^^ 0b0111 0001 to bin8"""
        result = qalc_runner.evaluate("0b1011 0010 ^^ 0b0111 0001 to bin8")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1100 0011"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_021_0b1011_0010_0b0111_0001_to_bin8(self, qalc_runner):
        """Test: 0b1011 0010 ⊻ 0b0111 0001 to bin8"""
        result = qalc_runner.evaluate("0b1011 0010 ⊻ 0b0111 0001 to bin8")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1100 0011"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_022_0b0101_0b1001_xor_0b0101_0b0111(self, qalc_runner):
        """Test: 0b0101 | 0b1001 xor 0b0101 & 0b0111"""
        result = qalc_runner.evaluate("0b0101 | 0b1001 xor 0b0101 & 0b0111")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "13"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_bitwise_023_0b0101_0b0111_xor_0b1001_0b0101(self, qalc_runner):
        """Test: 0b0101 & 0b0111 xor 0b1001 | 0b0101"""
        result = qalc_runner.evaluate("0b0101 & 0b0111 xor 0b1001 | 0b0101")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "13"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"


class TestCalculus:
    """Tests from calculus.batch - 11 tests."""

    def test_calculus_000_diff_6x_2(self, qalc_runner):
        """Test: diff(6x^2)"""
        result = qalc_runner.evaluate("diff(6x^2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "12x"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_calculus_001_diff_sinh_x_2_5x_3xy_sqrt_x(self, qalc_runner):
        """Test: diff(sinh(x^2)/(5x) + 3xy/sqrt(x))"""
        result = qalc_runner.evaluate("diff(sinh(x^2)/(5x) + 3xy/sqrt(x))")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.4 * cosh(x^2) + (3y) / (2 * sqrt(x)) - sinh(x^2) / (5x^2)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_calculus_002_integrate_6x_2(self, qalc_runner):
        """Test: integrate(6x^2)"""
        result = qalc_runner.evaluate("integrate(6x^2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2x^3 + C"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_calculus_003_integrate_6x_2_1_5(self, qalc_runner):
        """Test: integrate(6x^2; 1; 5)"""
        result = qalc_runner.evaluate("integrate(6x^2; 1; 5)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "248"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_calculus_004_integrate_sinh_x_2_5x_3xy_sqrt_x(self, qalc_runner):
        """Test: integrate(sinh(x^2)/(5x) + 3xy/sqrt(x))"""
        result = qalc_runner.evaluate("integrate(sinh(x^2)/(5x) + 3xy/sqrt(x))")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2x * sqrt(x) * y + 0.1 * Shi(x^2) + C"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_calculus_005_integrate_sinh_x_2_5x_3xy_sqrt_x_1_2(self, qalc_runner):
        """Test: integrate(sinh(x^2)/(5x) + 3xy/sqrt(x); 1; 2)"""
        result = qalc_runner.evaluate("integrate(sinh(x^2)/(5x) + 3xy/sqrt(x); 1; 2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3.656854249y + 0.8760076036"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_calculus_006_integrate_Ei_x_3_x_sin_ln_x_1_2(self, qalc_runner):
        """Test: integrate(Ei(x) + 3^x - sin(ln(x)), 1, 2)"""
        result = qalc_runner.evaluate("integrate(Ei(x) + 3^x - sin(ln(x)), 1, 2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "8.434289610"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_calculus_007_romberg_5x_ln_x_1_5(self, qalc_runner):
        """Test: romberg(5x + ln(x), 1, 5)"""
        result = qalc_runner.evaluate("romberg(5x + ln(x), 1, 5)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "64.04718956"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_calculus_008_fresnels_5(self, qalc_runner):
        """Test: fresnels(5)"""
        result = qalc_runner.evaluate("fresnels(5)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.4991913819"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_calculus_009_gammainc_53_5_2(self, qalc_runner):
        """Test: gammainc(53, 5.2)"""
        result = qalc_runner.evaluate("gammainc(53, 5.2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1.02201E34"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_calculus_010_betainc_5i_2_32_3_2(self, qalc_runner):
        """Test: betainc(5i - 2, 32, 3.2)"""
        result = qalc_runner.evaluate("betainc(5i - 2, 32, 3.2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-9.431063439E27 - 5.083225623E27i"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"


class TestDates:
    """Tests from dates.batch - 11 tests."""

    def test_dates_000_10_31_8_30_to_time(self, qalc_runner):
        """Test: 10:31 + 8:30 to time"""
        result = qalc_runner.evaluate("10:31 + 8:30 to time")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "19:01"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_dates_001_10h_31min_8h_30min_to_time(self, qalc_runner):
        """Test: 10h 31min + 8h 30min to time"""
        result = qalc_runner.evaluate("10h 31min + 8h 30min to time")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "19:01"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_dates_002_2020_07_10T07_50CET_to_utc_8(self, qalc_runner):
        """Test: \"2020-07-10T07:50CET\" to utc+8"""
        result = qalc_runner.evaluate("\"2020-07-10T07:50CET\" to utc+8")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "\"2020-07-10T14:50:00+08:00\""
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_dates_003_2020_05_20_523d(self, qalc_runner):
        """Test: \"2020-05-20\" + 523d"""
        result = qalc_runner.evaluate("\"2020-05-20\" + 523d")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "\"2021-10-25\""
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_dates_004_addDays_2020_05_20_523(self, qalc_runner):
        """Test: addDays(2020-05-20; 523)"""
        result = qalc_runner.evaluate("addDays(2020-05-20; 523)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "\"2021-10-25\""
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_dates_005_2020_11_05_2020_10_05(self, qalc_runner):
        """Test: \"2020-11-05\" - \"2020-10-05\""""
        result = qalc_runner.evaluate("\"2020-11-05\" - \"2020-10-05\"")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "31 d"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_dates_006_2020_10_05_2020_10_15(self, qalc_runner):
        """Test: \"2020-10-05\" - \"2020-10-15\""""
        result = qalc_runner.evaluate("\"2020-10-05\" - \"2020-10-15\"")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-10 d"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_dates_007_timestamp_2020_05_20T00_00_00Z(self, qalc_runner):
        """Test: timestamp(2020-05-20T00:00:00Z)"""
        result = qalc_runner.evaluate("timestamp(2020-05-20T00:00:00Z)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1589932800"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_dates_008_stamptodate_1_589_932_800_to_utc(self, qalc_runner):
        """Test: stamptodate(1 589 932 800) to utc"""
        result = qalc_runner.evaluate("stamptodate(1 589 932 800) to utc")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "\"2020-05-20T00:00:00Z\""
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_dates_009_lunarphase_2022_02_11T00_00Z(self, qalc_runner):
        """Test: lunarphase(2022-02-11T00:00Z)"""
        result = qalc_runner.evaluate("lunarphase(2022-02-11T00:00Z)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.32288434"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_dates_010_nextlunarphase_0_5_2022_02_11T00_00Z_to_(self, qalc_runner):
        """Test: nextlunarphase(0.5, 2022-02-11T00:00Z) to utc"""
        result = qalc_runner.evaluate("nextlunarphase(0.5, 2022-02-11T00:00Z) to utc")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "\"2022-02-16T16:56:27Z\""
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"


class TestExplog:
    """Tests from explog.batch - 3 tests."""

    def test_explog_000_2i_3_3_2i_3(self, qalc_runner):
        """Test: (2i - 3)^(3.2i + 3)"""
        result = qalc_runner.evaluate("(2i - 3)^(3.2i + 3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.009212545193 - 0.009517560625i"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_explog_001_powertower_2_4(self, qalc_runner):
        """Test: powertower(2, 4)"""
        result = qalc_runner.evaluate("powertower(2, 4)", settings=['ic 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "65536"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_explog_002_allroots_4_7(self, qalc_runner):
        """Test: allroots(4, 7)"""
        result = qalc_runner.evaluate("allroots(4, 7)", settings=['ic 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1.219013654  (0.7600425817 + 0.9530632524i)  (-0.2712560568 + 1.188450437i)  (-1.098293352 + 0.5289102023i)  (-1.098293352 - 0.5289102023i)  (-0.2712560568 - 1.188450437i)  (0.7600425817 - 0.9530632524i)]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"


class TestGeometry:
    """Tests from geometry.batch - 30 tests."""

    def test_geometry_000_circle_3(self, qalc_runner):
        """Test: circle(3)"""
        result = qalc_runner.evaluate("circle(3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "28.27433388"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_001_circumference_3(self, qalc_runner):
        """Test: circumference(3)"""
        result = qalc_runner.evaluate("circumference(3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "18.84955592"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_002_cone_3_4(self, qalc_runner):
        """Test: cone(3, 4)"""
        result = qalc_runner.evaluate("cone(3, 4)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "37.69911184"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_003_cone_sa_3_4(self, qalc_runner):
        """Test: cone_sa(3, 4)"""
        result = qalc_runner.evaluate("cone_sa(3, 4)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "75.39822369"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_004_cube_3(self, qalc_runner):
        """Test: cube(3)"""
        result = qalc_runner.evaluate("cube(3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "27"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_005_cube_sa_3(self, qalc_runner):
        """Test: cube_sa(3)"""
        result = qalc_runner.evaluate("cube_sa(3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "54"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_006_cylinder_3_4(self, qalc_runner):
        """Test: cylinder(3, 4)"""
        result = qalc_runner.evaluate("cylinder(3, 4)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "113.0973355"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_007_cylinder_sa_3_4(self, qalc_runner):
        """Test: cylinder_sa(3, 4)"""
        result = qalc_runner.evaluate("cylinder_sa(3, 4)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "131.9468915"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_008_parallelogram_3_4(self, qalc_runner):
        """Test: parallelogram(3, 4)"""
        result = qalc_runner.evaluate("parallelogram(3, 4)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "12"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_009_parallelogram_perimeter_3_4(self, qalc_runner):
        """Test: parallelogram_perimeter(3,4)"""
        result = qalc_runner.evaluate("parallelogram_perimeter(3,4)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "14"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_010_rectprism_3_4_5(self, qalc_runner):
        """Test: rectprism(3, 4, 5)"""
        result = qalc_runner.evaluate("rectprism(3, 4, 5)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "60"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_011_rectprism_sa_3_4_5(self, qalc_runner):
        """Test: rectprism_sa(3, 4, 5)"""
        result = qalc_runner.evaluate("rectprism_sa(3, 4, 5)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "94"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_012_triangleprism_3_4_5(self, qalc_runner):
        """Test: triangleprism(3, 4, 5)"""
        result = qalc_runner.evaluate("triangleprism(3, 4, 5)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "30"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_013_tetrahedron_3(self, qalc_runner):
        """Test: tetrahedron(3)"""
        result = qalc_runner.evaluate("tetrahedron(3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3.181980515"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_014_tetrahedron_height_3(self, qalc_runner):
        """Test: tetrahedron_height(3)"""
        result = qalc_runner.evaluate("tetrahedron_height(3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2.449489743"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_015_tetrahedron_sa_3(self, qalc_runner):
        """Test: tetrahedron_sa(3)"""
        result = qalc_runner.evaluate("tetrahedron_sa(3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "15.58845727"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_016_sqpyramid_3(self, qalc_runner):
        """Test: sqpyramid(3)"""
        result = qalc_runner.evaluate("sqpyramid(3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "6.363961031"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_017_sqpyramid_height_3(self, qalc_runner):
        """Test: sqpyramid_height(3)"""
        result = qalc_runner.evaluate("sqpyramid_height(3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2.121320344"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_018_sqpyramid_sa_3(self, qalc_runner):
        """Test: sqpyramid_sa(3)"""
        result = qalc_runner.evaluate("sqpyramid_sa(3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "24.58845727"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_019_pyramid_3_4_5(self, qalc_runner):
        """Test: pyramid(3, 4, 5)"""
        result = qalc_runner.evaluate("pyramid(3, 4, 5)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "20"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_020_rect_3_4(self, qalc_runner):
        """Test: rect(3, 4)"""
        result = qalc_runner.evaluate("rect(3, 4)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "12"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_021_rect_perimeter_3_4(self, qalc_runner):
        """Test: rect_perimeter(3, 4)"""
        result = qalc_runner.evaluate("rect_perimeter(3, 4)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "14"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_022_sphere_4(self, qalc_runner):
        """Test: sphere(4)"""
        result = qalc_runner.evaluate("sphere(4)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "268.0825731"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_023_sphere_sa_4(self, qalc_runner):
        """Test: sphere_sa(4)"""
        result = qalc_runner.evaluate("sphere_sa(4)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "201.0619298"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_024_square_3(self, qalc_runner):
        """Test: square(3)"""
        result = qalc_runner.evaluate("square(3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "9"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_025_square_perimeter_3(self, qalc_runner):
        """Test: square_perimeter(3)"""
        result = qalc_runner.evaluate("square_perimeter(3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "12"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_026_trapezoid_3_4_5(self, qalc_runner):
        """Test: trapezoid(3, 4, 5)"""
        result = qalc_runner.evaluate("trapezoid(3, 4, 5)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "17.5"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_027_triangle_3_4(self, qalc_runner):
        """Test: triangle(3, 4)"""
        result = qalc_runner.evaluate("triangle(3, 4)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "6"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_028_triangle_perimeter_3_4_5(self, qalc_runner):
        """Test: triangle_perimeter(3, 4, 5)"""
        result = qalc_runner.evaluate("triangle_perimeter(3, 4, 5)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "12"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_geometry_029_hypot_3_4(self, qalc_runner):
        """Test: hypot(3, 4)"""
        result = qalc_runner.evaluate("hypot(3, 4)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "5"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"


class TestLimits:
    """Tests from limits.batch - 171 tests."""

    def test_limits_000_limit_x_2_4_2(self, qalc_runner):
        """Test: limit(x^2-4,2)"""
        result = qalc_runner.evaluate("limit(x^2-4,2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_001_limit_x_3_4x_2x_2_3x_0(self, qalc_runner):
        """Test: limit((x^3-4x)/(2x^2+3x),0)"""
        result = qalc_runner.evaluate("limit((x^3-4x)/(2x^2+3x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-4/3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_002_limit_x_3_x_1_2_1(self, qalc_runner):
        """Test: limit(x^3/(x+1)^2,-1)"""
        result = qalc_runner.evaluate("limit(x^3/(x+1)^2,-1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-infinity"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_003_limit_x_1_2_x_1_x_3_1_1(self, qalc_runner):
        """Test: limit((x+1)^2(x-1)/(x^3+1),-1)"""
        result = qalc_runner.evaluate("limit((x+1)^2(x-1)/(x^3+1),-1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_004_limit_x_3_2x_2_x_2x_3_x_2_2x_0(self, qalc_runner):
        """Test: limit((x^3-2x^2+x)/(2x^3+x^2-2x),0)"""
        result = qalc_runner.evaluate("limit((x^3-2x^2+x)/(2x^3+x^2-2x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_005_limit_x_2_2x_3_x_1_2_1(self, qalc_runner):
        """Test: limit((x^2+2x+3)/(x-1)^2,1)"""
        result = qalc_runner.evaluate("limit((x^2+2x+3)/(x-1)^2,1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "+infinity"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_006_limit_x_4_4x_3_x_2_x_3_x_2_x_0(self, qalc_runner):
        """Test: limit((x^4-4x^3+x^2)/(x^3+x^2+x),0)"""
        result = qalc_runner.evaluate("limit((x^4-4x^3+x^2)/(x^3+x^2+x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_007_limit_x_3_x_2_x_1_x_4_x_2_2_1(self, qalc_runner):
        """Test: limit((x^3+x^2+x+1)/(x^4+x^2-2),-1)"""
        result = qalc_runner.evaluate("limit((x^3+x^2+x+1)/(x^4+x^2-2),-1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1/3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_008_limit_x_2_x_2_3x_2_2(self, qalc_runner):
        """Test: limit((x-2)/(x^2-3x+2),2)"""
        result = qalc_runner.evaluate("limit((x-2)/(x^2-3x+2),2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_009_limit_3x_2x_1_x_4x_1_0(self, qalc_runner):
        """Test: limit((3x+2x^-1)/(x+4x^-1),0)"""
        result = qalc_runner.evaluate("limit((3x+2x^-1)/(x+4x^-1),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_010_limit_x_2_3x_2_x_2_2x_2(self, qalc_runner):
        """Test: limit((x^2-3x+2)/(x^2-2x),2)"""
        result = qalc_runner.evaluate("limit((x^2-3x+2)/(x^2-2x),2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_011_limit_1_1_x_3_1_x_3_1(self, qalc_runner):
        """Test: limit(1/(1-x)-3/(1-x^3),1)"""
        result = qalc_runner.evaluate("limit(1/(1-x)-3/(1-x^3),1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_012_limit_x_2_x_2_x_2_2x_2(self, qalc_runner):
        """Test: limit((x^2-x-2)/(x^2-2x),2)"""
        result = qalc_runner.evaluate("limit((x^2-x-2)/(x^2-2x),2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_013_limit_x_2_5_x_2_3_2(self, qalc_runner):
        """Test: limit((x^2+5)/(x^2-3),2)"""
        result = qalc_runner.evaluate("limit((x^2+5)/(x^2-3),2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "9"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_014_limit_3x_4_4x_3_1_x_1_2_1(self, qalc_runner):
        """Test: limit((3x^4-4x^3+1)/(x-1)^2,1)"""
        result = qalc_runner.evaluate("limit((3x^4-4x^3+1)/(x-1)^2,1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "6"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_015_limit_3x_6_x_3_8_2(self, qalc_runner):
        """Test: limit((3x+6)/(x^3+8),-2)"""
        result = qalc_runner.evaluate("limit((3x+6)/(x^3+8),-2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_016_limit_x_1_x_1_2(self, qalc_runner):
        """Test: limit((x+1)/(x-1),2)"""
        result = qalc_runner.evaluate("limit((x+1)/(x-1),2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_017_limit_x_3_3x_2_2x_x_2_x_6_2(self, qalc_runner):
        """Test: limit((x^3+3x^2+2x)/(x^2-x-6),-2)"""
        result = qalc_runner.evaluate("limit((x^3+3x^2+2x)/(x^2-x-6),-2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-2/5"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_018_limit_x_2_2x_1_x_3_x_1(self, qalc_runner):
        """Test: limit((x^2-2x+1)/(x^3-x),1)"""
        result = qalc_runner.evaluate("limit((x^2-2x+1)/(x^3-x),1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_019_limit_x_2_7x_44_x_2_6x_8_4(self, qalc_runner):
        """Test: limit((x^2+7x-44)/(x^2-6x+8),4)"""
        result = qalc_runner.evaluate("limit((x^2+7x-44)/(x^2-6x+8),4)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "15/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_020_limit_x_3_5x_4_x_3_1_1(self, qalc_runner):
        """Test: limit((x^3-5x+4)/(x^3-1),1)"""
        result = qalc_runner.evaluate("limit((x^3-5x+4)/(x^3-1),1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-2/3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_021_limit_x_2_4_x_2_2(self, qalc_runner):
        """Test: limit((x^2-4)/(x-2),2)"""
        result = qalc_runner.evaluate("limit((x^2-4)/(x-2),2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_022_limit_x_2_4_x_2_3x_2_2(self, qalc_runner):
        """Test: limit((x^2-4)/(x^2-3x+2),2)"""
        result = qalc_runner.evaluate("limit((x^2-4)/(x^2-3x+2),2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_023_limit_1_x_2_1_2_x_4_1_1(self, qalc_runner):
        """Test: limit(1/(x^2-1)-2/(x^4-1),1)"""
        result = qalc_runner.evaluate("limit(1/(x^2-1)-2/(x^4-1),1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_024_limit_x_3_x_2_5x_6_3(self, qalc_runner):
        """Test: limit((x-3)/(x^2-5x+6),3)"""
        result = qalc_runner.evaluate("limit((x-3)/(x^2-5x+6),3)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_025_limit_x_2_1_2x_2_1_infinity(self, qalc_runner):
        """Test: limit((x^2-1)/(2x^2+1),infinity)"""
        result = qalc_runner.evaluate("limit((x^2-1)/(2x^2+1),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_026_limit_x_3_x_2_4_2x_3_x_11_infinity(self, qalc_runner):
        """Test: limit((x^3+x^2-4)/(2x^3+x+11),-infinity)"""
        result = qalc_runner.evaluate("limit((x^3+x^2-4)/(2x^3+x+11),-infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_027_limit_3x_2_2x_1_x_3_x_2_infinity(self, qalc_runner):
        """Test: limit((3x^2+2x-1)/(x^3-x+2),infinity)"""
        result = qalc_runner.evaluate("limit((3x^2+2x-1)/(x^3-x+2),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_028_limit_x_3_x_2_2_x_infinity(self, qalc_runner):
        """Test: limit((x^3)/(x^2+2)-x,infinity)"""
        result = qalc_runner.evaluate("limit((x^3)/(x^2+2)-x,infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_029_limit_x_2_3x_4_3x_2_2x_5_infinity(self, qalc_runner):
        """Test: limit((x^2+3x-4)/(3x^2-2x+5),infinity)"""
        result = qalc_runner.evaluate("limit((x^2+3x-4)/(3x^2-2x+5),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_030_limit_x_x_1_x_2_x_2_6x_9_infinity(self, qalc_runner):
        """Test: limit((x(x-1)(x-2))/(x^2+6x-9),infinity)"""
        result = qalc_runner.evaluate("limit((x(x-1)(x-2))/(x^2+6x-9),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "+infinity"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_031_limit_sqrt_x_2_9_x_3_infinity(self, qalc_runner):
        """Test: limit((sqrt(x^2+9))/(x+3),infinity)"""
        result = qalc_runner.evaluate("limit((sqrt(x^2+9))/(x+3),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_032_limit_x_2_x_1_2x_2_x_1_3_infinity(self, qalc_runner):
        """Test: limit(((x^2+x-1)/(2x^2-x+1))^3,infinity)"""
        result = qalc_runner.evaluate("limit(((x^2+x-1)/(2x^2-x+1))^3,infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/8"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_033_limit_x_2_2x_1_5x_infinity(self, qalc_runner):
        """Test: limit((x^2+2x+1)/(5x),infinity)"""
        result = qalc_runner.evaluate("limit((x^2+2x+1)/(5x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "+infinity"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_034_limit_x_3_x_4_1_2x_5_x_x_2_infinity(self, qalc_runner):
        """Test: limit((x^3+x^4-1)/(2x^5+x-x^2),-infinity)"""
        result = qalc_runner.evaluate("limit((x^3+x^4-1)/(2x^5+x-x^2),-infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_035_limit_sqrt_x_2_1_x_2_cbrt_x_6_1_infinity(self, qalc_runner):
        """Test: limit((sqrt(x^2+1)+x)^2/(cbrt(x^6+1)),infinity)"""
        result = qalc_runner.evaluate("limit((sqrt(x^2+1)+x)^2/(cbrt(x^6+1)),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_036_limit_x_6_7x_4_40_1_x_5x_7_infinity(self, qalc_runner):
        """Test: limit((x^6+7x^4-40)/(1-x-5x^7),-infinity)"""
        result = qalc_runner.evaluate("limit((x^6+7x^4-40)/(1-x-5x^7),-infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_037_limit_x_1_x_2_3x_2_6x_5_infinity(self, qalc_runner):
        """Test: limit(((x+1)(x-2))/(3x^2+6x-5),infinity)"""
        result = qalc_runner.evaluate("limit(((x+1)(x-2))/(3x^2+6x-5),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_038_limit_sqrt_x_2_1_x_infinity(self, qalc_runner):
        """Test: limit(sqrt(x^2+1)/(x),infinity)"""
        result = qalc_runner.evaluate("limit(sqrt(x^2+1)/(x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_039_limit_3x_2_2x_1_x_2_3x_2_4_infinity(self, qalc_runner):
        """Test: limit(((3x^2+2x+1)/(x^2-3x+2))^4,infinity)"""
        result = qalc_runner.evaluate("limit(((3x^2+2x+1)/(x^2-3x+2))^4,infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "81"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_040_limit_5x_3_x_2_x_1_x_3x_2_infinity(self, qalc_runner):
        """Test: limit((5x^3-x^2+x)/(1-x-3x^2),-infinity)"""
        result = qalc_runner.evaluate("limit((5x^3-x^2+x)/(1-x-3x^2),-infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "+infinity"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_041_limit_1_x_3x_3_1_x_2_3x_3_infinity(self, qalc_runner):
        """Test: limit((1+x-3x^3)/(1+x^2+3x^3),infinity)"""
        result = qalc_runner.evaluate("limit((1+x-3x^3)/(1+x^2+3x^3),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_042_limit_x_3_8_x_4_16_10_infinity(self, qalc_runner):
        """Test: limit(((x^3-8)/(x^4+16))^10,-infinity)"""
        result = qalc_runner.evaluate("limit(((x^3-8)/(x^4+16))^10,-infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_043_limit_x_3_x_4_x_5_x_4_x_11_infinity(self, qalc_runner):
        """Test: limit(((x+3)(x+4)(x+5))/(x^4+x-11),infinity)"""
        result = qalc_runner.evaluate("limit(((x+3)(x+4)(x+5))/(x^4+x-11),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_044_limit_8x_2x_5_x_6_11x_5x_3_3x_5_infinity(self, qalc_runner):
        """Test: limit((8x-2x^5+x^6)/(11x+5x^3+3x^5),-infinity)"""
        result = qalc_runner.evaluate("limit((8x-2x^5+x^6)/(11x+5x^3+3x^5),-infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-infinity"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_045_limit_x_3_2x_2_1_x_2_2x_1_infinity(self, qalc_runner):
        """Test: limit((x^3)/(2x^2-1)-x^2/(2x+1),infinity)"""
        result = qalc_runner.evaluate("limit((x^3)/(2x^2-1)-x^2/(2x+1),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_046_limit_x_2_x_4_1_x_2_2_infinity(self, qalc_runner):
        """Test: limit(x^2-(x^4-1)/(x^2-2),infinity)"""
        result = qalc_runner.evaluate("limit(x^2-(x^4-1)/(x^2-2),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_047_limit_root_x_5_4_root_x_3_5_root_x_8_6_c(self, qalc_runner):
        """Test: limit((root(x^5,4)+root(x^3,5)+root(x^8,6))/(cbrt(x^4+2)),in"""
        result = qalc_runner.evaluate("limit((root(x^5,4)+root(x^3,5)+root(x^8,6))/(cbrt(x^4+2)),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_048_limit_x_2_2x_1_3x_2_2x_2_5x_8_x_6_infini(self, qalc_runner):
        """Test: limit((x^2(2x+1)(3x-2))/(2x^2(5x-8)(x+6)),-infinity)"""
        result = qalc_runner.evaluate("limit((x^2(2x+1)(3x-2))/(2x^2(5x-8)(x+6)),-infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3/5"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_049_limit_2x_8_8x_6_6x_4_4x_8_x_6_12x_4_5_in(self, qalc_runner):
        """Test: limit(((2x^8+8x^6+6x^4)/(4x^8-x^6+12x^4))^5,infinity)"""
        result = qalc_runner.evaluate("limit(((2x^8+8x^6+6x^4)/(4x^8-x^6+12x^4))^5,infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/32"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_050_limit_sqrt_1_2x_1_3x_0(self, qalc_runner):
        """Test: limit((sqrt(1+2x)-1)/(3x),0)"""
        result = qalc_runner.evaluate("limit((sqrt(1+2x)-1)/(3x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_051_limit_sqrt_x_1_sqrt_1_x_x_0(self, qalc_runner):
        """Test: limit((sqrt(x+1)-sqrt(1-x))/(x),0)"""
        result = qalc_runner.evaluate("limit((sqrt(x+1)-sqrt(1-x))/(x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_052_limit_x_sqrt_x_sqrt_x_0(self, qalc_runner):
        """Test: limit((x-sqrt(x))/(sqrt(x)),0)"""
        result = qalc_runner.evaluate("limit((x-sqrt(x))/(sqrt(x)),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_053_limit_sqrt_x_1_2_x_2_25_5(self, qalc_runner):
        """Test: limit((sqrt(x-1)-2)/(x^2-25),5)"""
        result = qalc_runner.evaluate("limit((sqrt(x-1)-2)/(x^2-25),5)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/40"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_054_limit_3_sqrt_x_27_sqrt_x_3_9(self, qalc_runner):
        """Test: limit((3-sqrt(x))/(27-sqrt(x^3)),9)"""
        result = qalc_runner.evaluate("limit((3-sqrt(x))/(27-sqrt(x^3)),9)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/27"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_055_limit_cbrt_1_x_cbrt_1_x_x_0(self, qalc_runner):
        """Test: limit((cbrt(1+x)-cbrt(1-x))/(x),0)"""
        result = qalc_runner.evaluate("limit((cbrt(1+x)-cbrt(1-x))/(x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2/3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_056_limit_x_2_3_1_x_3_5_1_1(self, qalc_runner):
        """Test: limit((x^(2/3)-1)/(x^(3/5)-1),1)"""
        result = qalc_runner.evaluate("limit((x^(2/3)-1)/(x^(3/5)-1),1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "10/9"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_057_limit_sqrt_x_2_sqrt_x_infinity(self, qalc_runner):
        """Test: limit(sqrt(x-2)-sqrt(x),infinity)"""
        result = qalc_runner.evaluate("limit(sqrt(x-2)-sqrt(x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_058_limit_sqrt_x_2_x_x_infinity(self, qalc_runner):
        """Test: limit(sqrt(x^2+x)-x,infinity)"""
        result = qalc_runner.evaluate("limit(sqrt(x^2+x)-x,infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_059_limit_sqrt_x_2_x_1_infinity(self, qalc_runner):
        """Test: limit(sqrt(x^2+x)-1,-infinity)"""
        result = qalc_runner.evaluate("limit(sqrt(x^2+x)-1,-infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "+infinity"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_060_limit_sqrt_x_3_sqrt_x_infinity(self, qalc_runner):
        """Test: limit(sqrt(x-3)-sqrt(x),infinity)"""
        result = qalc_runner.evaluate("limit(sqrt(x-3)-sqrt(x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_061_limit_sqrt_x_sqrt_x_3_sqrt_x_infinity(self, qalc_runner):
        """Test: limit(sqrt(x)*(sqrt(x-3)-sqrt(x)),infinity)"""
        result = qalc_runner.evaluate("limit(sqrt(x)*(sqrt(x-3)-sqrt(x)),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-3/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_062_limit_x_sqrt_x_2_1_x_infinity(self, qalc_runner):
        """Test: limit(x(sqrt(x^2+1)-x),infinity)"""
        result = qalc_runner.evaluate("limit(x(sqrt(x^2+1)-x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_063_limit_x_sqrt_x_2_1_x_infinity(self, qalc_runner):
        """Test: limit(x(sqrt(x^2+1)-x),-infinity)"""
        result = qalc_runner.evaluate("limit(x(sqrt(x^2+1)-x),-infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-infinity"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_064_limit_sqrt_x_2_1_x_infinity(self, qalc_runner):
        """Test: limit(sqrt(x^2+1)-x,infinity)"""
        result = qalc_runner.evaluate("limit(sqrt(x^2+1)-x,infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_065_limit_sqrt_x_2_1_x_infinity(self, qalc_runner):
        """Test: limit(sqrt(x^2+1)-x,-infinity)"""
        result = qalc_runner.evaluate("limit(sqrt(x^2+1)-x,-infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "+infinity"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_066_limit_sqrt_x_2_sqrt_2_x_infinity(self, qalc_runner):
        """Test: limit((sqrt(x+2)-sqrt(2))/(x),infinity)"""
        result = qalc_runner.evaluate("limit((sqrt(x+2)-sqrt(2))/(x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_067_limit_sqrt_x_5_sqrt_5_sqrt_x_5_infinity(self, qalc_runner):
        """Test: limit((sqrt(x+5)-sqrt(5))/(sqrt(x)-5),infinity)"""
        result = qalc_runner.evaluate("limit((sqrt(x+5)-sqrt(5))/(sqrt(x)-5),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_068_limit_sqrt_x_2_9_sqrt_x_2_9_6x_infinity(self, qalc_runner):
        """Test: limit((sqrt(x^2+9)-sqrt(x^2-9))/(6x),infinity)"""
        result = qalc_runner.evaluate("limit((sqrt(x^2+9)-sqrt(x^2-9))/(6x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_069_limit_sqrt_x_1_2x_x_7_infinity(self, qalc_runner):
        """Test: limit((sqrt(x-1)-2x)/(x-7),infinity)"""
        result = qalc_runner.evaluate("limit((sqrt(x-1)-2x)/(x-7),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_070_limit_sqrt_x_6x_3x_1_infinity(self, qalc_runner):
        """Test: limit((sqrt(x)-6x)/(3x+1),infinity)"""
        result = qalc_runner.evaluate("limit((sqrt(x)-6x)/(3x+1),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_071_limit_sqrt_x_2_1_sqrt_x_root_x_3_x_4_x_i(self, qalc_runner):
        """Test: limit((sqrt(x^2+1)+sqrt(x))/(root(x^3+x,4)-x),infinity)"""
        result = qalc_runner.evaluate("limit((sqrt(x^2+1)+sqrt(x))/(root(x^3+x,4)-x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_072_limit_sqrt_x_2_1_sqrt_x_root_x_2_1_4_x_i(self, qalc_runner):
        """Test: limit((sqrt(x^2+1)+sqrt(x))/(root(x^2+1,4)-x),infinity)"""
        result = qalc_runner.evaluate("limit((sqrt(x^2+1)+sqrt(x))/(root(x^2+1,4)-x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_073_limit_cbrt_x_2_sqrt_x_3_root_x_5_4_x_sqr(self, qalc_runner):
        """Test: limit((cbrt(x)-2*sqrt(x^3))/(root(x^5,4)+x*sqrt(x)),infinity"""
        result = qalc_runner.evaluate("limit((cbrt(x)-2*sqrt(x^3))/(root(x^5,4)+x*sqrt(x)),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_074_limit_1_1_x_3x_infinity(self, qalc_runner):
        """Test: limit((1+1/x)^(3x),infinity)"""
        result = qalc_runner.evaluate("limit((1+1/x)^(3x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "e^3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_075_limit_1_1_x_2_3x_infinity(self, qalc_runner):
        """Test: limit((1+1/x^2)^(3x),infinity)"""
        result = qalc_runner.evaluate("limit((1+1/x^2)^(3x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_076_limit_1_1_5x_2x_infinity(self, qalc_runner):
        """Test: limit((1+1/(5x))^(2x),infinity)"""
        result = qalc_runner.evaluate("limit((1+1/(5x))^(2x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "e^(2/5)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_077_limit_1_7_3x_x_infinity(self, qalc_runner):
        """Test: limit((1+7/(3x))^(x),infinity)"""
        result = qalc_runner.evaluate("limit((1+7/(3x))^(x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "e^2 * cbrt(e)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_078_limit_1_1_3x_x_infinity(self, qalc_runner):
        """Test: limit((1-1/3x)^x,infinity)"""
        result = qalc_runner.evaluate("limit((1-1/3x)^x,infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1 / cbrt(e)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_079_limit_1_5_x_x_infinity(self, qalc_runner):
        """Test: limit((1-5/x)^x,infinity)"""
        result = qalc_runner.evaluate("limit((1-5/x)^x,infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1 / e^5"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_080_limit_x_1_x_1_x_infinity(self, qalc_runner):
        """Test: limit(((x-1)/(x+1))^x,infinity)"""
        result = qalc_runner.evaluate("limit(((x-1)/(x+1))^x,infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1 / e^2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_081_limit_x_6_x_5_x_infinity(self, qalc_runner):
        """Test: limit(((x+6)/(x+5))^x,infinity)"""
        result = qalc_runner.evaluate("limit(((x+6)/(x+5))^x,infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "e"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_082_limit_x_3_x_x_2_infinity(self, qalc_runner):
        """Test: limit(((x-3)/(x))^(x/2),infinity)"""
        result = qalc_runner.evaluate("limit(((x-3)/(x))^(x/2),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1 / (e * sqrt(e))"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_083_limit_7x_10_1_7x_x_3_infinity(self, qalc_runner):
        """Test: limit(((7x+10)/(1+7x))^(x/3),infinity)"""
        result = qalc_runner.evaluate("limit(((7x+10)/(1+7x))^(x/3),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "e^(3/7)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_084_limit_2x_1_2x_1_x_infinity(self, qalc_runner):
        """Test: limit(((2x-1)/(2x+1))^(x),infinity)"""
        result = qalc_runner.evaluate("limit(((2x-1)/(2x+1))^(x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1 / e"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_085_limit_6_4x_2_4x_2x_infinity(self, qalc_runner):
        """Test: limit(((6+4x)/(2+4x))^(-2x),infinity)"""
        result = qalc_runner.evaluate("limit(((6+4x)/(2+4x))^(-2x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1 / e^2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_086_limit_x_5_x_4_2x_infinity(self, qalc_runner):
        """Test: limit(((x+5)/(x+4))^(2x),infinity)"""
        result = qalc_runner.evaluate("limit(((x+5)/(x+4))^(2x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "e^2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_087_limit_2x_5_2x_3x_infinity(self, qalc_runner):
        """Test: limit(((2x+5)/(2x))^(3x),infinity)"""
        result = qalc_runner.evaluate("limit(((2x+5)/(2x))^(3x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "e^7 * sqrt(e)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_088_limit_2x_1_2x_3_3x_infinity(self, qalc_runner):
        """Test: limit(((2x+1)/(2x-3))^(3x),infinity)"""
        result = qalc_runner.evaluate("limit(((2x+1)/(2x-3))^(3x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "e^6"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_089_limit_x_1_x_3_4x_infinity(self, qalc_runner):
        """Test: limit(((x-1)/(x+3))^(-4x),infinity)"""
        result = qalc_runner.evaluate("limit(((x-1)/(x+3))^(-4x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "e^16"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_090_limit_x_x_1_x_infinity(self, qalc_runner):
        """Test: limit(((x)/(x+1))^(x),infinity)"""
        result = qalc_runner.evaluate("limit(((x)/(x+1))^(x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1 / e"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_091_limit_3x_2_3x_1_2x_infinity(self, qalc_runner):
        """Test: limit(((3x-2)/(3x+1))^(2x),infinity)"""
        result = qalc_runner.evaluate("limit(((3x-2)/(3x+1))^(2x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1 / e^2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_092_limit_2x_5_2x_2_4x_2_infinity(self, qalc_runner):
        """Test: limit(((2x-5)/(2x-2))^(4x^2),infinity)"""
        result = qalc_runner.evaluate("limit(((2x-5)/(2x-2))^(4x^2),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_093_limit_3x_6_3x_1_x_2_infinity(self, qalc_runner):
        """Test: limit(((3x+6)/(3x-1))^(x^2),infinity)"""
        result = qalc_runner.evaluate("limit(((3x+6)/(3x-1))^(x^2),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "+infinity"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_094_limit_x_2_2x_2_x_2_3_x_infinity(self, qalc_runner):
        """Test: limit(((x^2+2x+2)/(x^2+3))^(x),infinity)"""
        result = qalc_runner.evaluate("limit(((x^2+2x+2)/(x^2+3))^(x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "e^2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_095_limit_1_2x_1_x_0(self, qalc_runner):
        """Test: limit((1+2x)^(1/x),0)"""
        result = qalc_runner.evaluate("limit((1+2x)^(1/x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "e^2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_096_limit_1_5x_1_8x_0(self, qalc_runner):
        """Test: limit((1+5x)^(1/8x),0)"""
        result = qalc_runner.evaluate("limit((1+5x)^(1/8x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "e^(5/8)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_097_limit_ln_3x_1_3x_5_x_infinity(self, qalc_runner):
        """Test: limit(ln(((3x+1)/(3x-5))^(-x)),infinity)"""
        result = qalc_runner.evaluate("limit(ln(((3x+1)/(3x-5))^(-x)),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_098_limit_x_ln_x_3_ln_x_infinity(self, qalc_runner):
        """Test: limit(x*(ln(x+3)-ln(x)),infinity)"""
        result = qalc_runner.evaluate("limit(x*(ln(x+3)-ln(x)),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_099_limit_x_ln_x_ln_x_2_infinity(self, qalc_runner):
        """Test: limit(x*(ln(x)-ln(x+2)),infinity)"""
        result = qalc_runner.evaluate("limit(x*(ln(x)-ln(x+2)),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_100_limit_x_1_ln_x_1_ln_x_infinity(self, qalc_runner):
        """Test: limit((x+1)*(ln(x+1)-ln(x)),infinity)"""
        result = qalc_runner.evaluate("limit((x+1)*(ln(x+1)-ln(x)),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_101_limit_sin_10x_10x_0(self, qalc_runner):
        """Test: limit(sin(10x)/(10x),0)"""
        result = qalc_runner.evaluate("limit(sin(10x)/(10x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_102_limit_sin_3x_2x_0(self, qalc_runner):
        """Test: limit(sin(3x)/(2x),0)"""
        result = qalc_runner.evaluate("limit(sin(3x)/(2x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_103_limit_tan_8x_x_0(self, qalc_runner):
        """Test: limit(tan(8x)/(x),0)"""
        result = qalc_runner.evaluate("limit(tan(8x)/(x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "8"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_104_limit_sin_3x_sin_5x_0(self, qalc_runner):
        """Test: limit(sin(3x)/sin(5x),0)"""
        result = qalc_runner.evaluate("limit(sin(3x)/sin(5x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3/5"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_105_limit_tan_5x_sin_4x_0(self, qalc_runner):
        """Test: limit(tan(5x)/sin(4x),0)"""
        result = qalc_runner.evaluate("limit(tan(5x)/sin(4x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "5/4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_106_limit_tan_5x_tan_6x_0(self, qalc_runner):
        """Test: limit(tan(5x)/tan(6x),0)"""
        result = qalc_runner.evaluate("limit(tan(5x)/tan(6x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "5/6"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_107_limit_tan_x_3x_0(self, qalc_runner):
        """Test: limit(tan(x)/(3x),0)"""
        result = qalc_runner.evaluate("limit(tan(x)/(3x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_108_limit_1_cos_x_x_0(self, qalc_runner):
        """Test: limit((1-cos(x))/(x),0)"""
        result = qalc_runner.evaluate("limit((1-cos(x))/(x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_109_limit_sin_x_x_3_0(self, qalc_runner):
        """Test: limit(sin(x)/(x^3),0)"""
        result = qalc_runner.evaluate("limit(sin(x)/(x^3),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "+infinity"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_110_limit_1_cos_2x_x_sin_x_0(self, qalc_runner):
        """Test: limit((1-cos(2x))/(x*sin(x)),0)"""
        result = qalc_runner.evaluate("limit((1-cos(2x))/(x*sin(x)),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_111_limit_sin_x_2_3_x_3_0(self, qalc_runner):
        """Test: limit((sin(x/2)^3)/(x^3),0)"""
        result = qalc_runner.evaluate("limit((sin(x/2)^3)/(x^3),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/8"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_112_limit_sin_4x_sin_7x_sin_3x_0(self, qalc_runner):
        """Test: limit((sin(4x)+sin(7x))/(sin(3x)),0)"""
        result = qalc_runner.evaluate("limit((sin(4x)+sin(7x))/(sin(3x)),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "11/3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_113_limit_tan_x_sin_x_x_3_0(self, qalc_runner):
        """Test: limit((tan(x)-sin(x))/(x^3),0)"""
        result = qalc_runner.evaluate("limit((tan(x)-sin(x))/(x^3),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_114_limit_x_3_1_sin_x_1_1(self, qalc_runner):
        """Test: limit((x^3+1)/sin(x+1),-1)"""
        result = qalc_runner.evaluate("limit((x^3+1)/sin(x+1),-1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_115_limit_tan_x_1_sqrt_x_1_1(self, qalc_runner):
        """Test: limit((tan(x-1))/(sqrt(x)-1),1)"""
        result = qalc_runner.evaluate("limit((tan(x-1))/(sqrt(x)-1),1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_116_limit_sqrt_cos_x_1_sin_x_2_0(self, qalc_runner):
        """Test: limit((sqrt(cos(x))-1)/(sin(x)^2),0)"""
        result = qalc_runner.evaluate("limit((sqrt(cos(x))-1)/(sin(x)^2),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1/4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_117_limit_sin_3x_sin_5x_sin_2x_0(self, qalc_runner):
        """Test: limit((sin(3x)+sin(5x))/sin(2x),0)"""
        result = qalc_runner.evaluate("limit((sin(3x)+sin(5x))/sin(2x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_118_limit_cos_x_cos_x_3_x_2_0(self, qalc_runner):
        """Test: limit((cos(x)-cos(x)^3)/(x^2),0)"""
        result = qalc_runner.evaluate("limit((cos(x)-cos(x)^3)/(x^2),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_119_limit_x_cot_2x_0(self, qalc_runner):
        """Test: limit(x*cot(2x),0)"""
        result = qalc_runner.evaluate("limit(x*cot(2x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_120_limit_sqrt_1_tan_x_sqrt_1_tan_x_sin_2x_p(self, qalc_runner):
        """Test: limit((sqrt(1-tan(x))-sqrt(1+tan(x)))/sin(2x),pi)"""
        result = qalc_runner.evaluate("limit((sqrt(1-tan(x))-sqrt(1+tan(x)))/sin(2x),pi)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_121_limit_ln_x_ln_sin_x_0(self, qalc_runner):
        """Test: limit(ln(x)/ln(sin(x)),0)"""
        result = qalc_runner.evaluate("limit(ln(x)/ln(sin(x)),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_122_limit_ln_sin_2x_ln_sin_x_0(self, qalc_runner):
        """Test: limit(ln(sin(2x))/ln(sin(x)),0)"""
        result = qalc_runner.evaluate("limit(ln(sin(2x))/ln(sin(x)),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_123_limit_3_x_1_6_x_1_0(self, qalc_runner):
        """Test: limit((3^x-1)/(6^x-1),0)"""
        result = qalc_runner.evaluate("limit((3^x-1)/(6^x-1),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "ln(3) / ln(6)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_124_limit_x_2_1_x_1_infinity(self, qalc_runner):
        """Test: limit(x(2^(1/x)-1),infinity)"""
        result = qalc_runner.evaluate("limit(x(2^(1/x)-1),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "ln(2)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_125_limit_e_x_x_1_x_0(self, qalc_runner):
        """Test: limit((e^x+x)^(1/x),0)"""
        result = qalc_runner.evaluate("limit((e^x+x)^(1/x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "e^2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_126_limit_e_1_x_1_x_2_infinity(self, qalc_runner):
        """Test: limit((e^((1+x)/(1-x)))/2,infinity)"""
        result = qalc_runner.evaluate("limit((e^((1+x)/(1-x)))/2,infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1 / (2e)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_127_limit_e_x_e_x_2_infinity(self, qalc_runner):
        """Test: limit((e^x-e^(-x))/(2),infinity)"""
        result = qalc_runner.evaluate("limit((e^x-e^(-x))/(2),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "+infinity"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_128_limit_e_x_e_x_e_x_e_x_infinity(self, qalc_runner):
        """Test: limit((e^x+e^(-x))/(e^x-e^(-x)),-infinity)"""
        result = qalc_runner.evaluate("limit((e^x+e^(-x))/(e^x-e^(-x)),-infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_129_limit_ln_1_x_x_0(self, qalc_runner):
        """Test: limit(ln(1+x)/(x),0)"""
        result = qalc_runner.evaluate("limit(ln(1+x)/(x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_130_limit_ln_1_3x_x_0(self, qalc_runner):
        """Test: limit(ln(1+3x)/(x),0)"""
        result = qalc_runner.evaluate("limit(ln(1+3x)/(x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_131_limit_ln_x_1_x_e_e(self, qalc_runner):
        """Test: limit((ln(x)-1)/(x-e),e)"""
        result = qalc_runner.evaluate("limit((ln(x)-1)/(x-e),e)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1 / e"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_132_limit_ln_x_1_x_1_infinity(self, qalc_runner):
        """Test: limit(ln((x-1)/(x+1)),-infinity)"""
        result = qalc_runner.evaluate("limit(ln((x-1)/(x+1)),-infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_133_limit_1_x_ln_sqrt_1_x_1_x_0(self, qalc_runner):
        """Test: limit(1/x*ln(sqrt((1+x)/(1-x))),0)"""
        result = qalc_runner.evaluate("limit(1/x*ln(sqrt((1+x)/(1-x))),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_134_limit_ln_x_x_x_2_ln_x_2_e(self, qalc_runner):
        """Test: limit((ln(x^x)-x)/(2-ln(x^2)),e)"""
        result = qalc_runner.evaluate("limit((ln(x^x)-x)/(2-ln(x^2)),e)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-e / 2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_135_limit_1_3_x_sin_3x_0(self, qalc_runner):
        """Test: limit((1-3^x)/(sin(3x)),0)"""
        result = qalc_runner.evaluate("limit((1-3^x)/(sin(3x)),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-ln(3) / 3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_136_limit_2_x_sin_2pi_x_infinity(self, qalc_runner):
        """Test: limit(2^x*sin(2pi*x),-infinity)"""
        result = qalc_runner.evaluate("limit(2^x*sin(2pi*x),-infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_137_limit_sin_2x_sqrt_x_3_sqrt_3_0(self, qalc_runner):
        """Test: limit((sin(2x))/(sqrt(x+3)-sqrt(3)),0)"""
        result = qalc_runner.evaluate("limit((sin(2x))/(sqrt(x+3)-sqrt(3)),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "4 * sqrt(3)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_138_limit_cos_x_1_x_0(self, qalc_runner):
        """Test: limit(cos(x)^(1/x),0)"""
        result = qalc_runner.evaluate("limit(cos(x)^(1/x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_139_limit_1_sin_x_pi_2x_pi_2(self, qalc_runner):
        """Test: limit((1-sin(x))/(pi-2x),pi/2)"""
        result = qalc_runner.evaluate("limit((1-sin(x))/(pi-2x),pi/2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_140_limit_sin_x_cos_x_cos_2x_pi_4(self, qalc_runner):
        """Test: limit((sin(x)-cos(x))/cos(2x),pi/4)"""
        result = qalc_runner.evaluate("limit((sin(x)-cos(x))/cos(2x),pi/4)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1 / sqrt(2)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_141_limit_asin_x_x_0(self, qalc_runner):
        """Test: limit(asin(x)/(x),0)"""
        result = qalc_runner.evaluate("limit(asin(x)/(x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_142_limit_asin_5x_3x_0(self, qalc_runner):
        """Test: limit(asin(5x)/(3x),0)"""
        result = qalc_runner.evaluate("limit(asin(5x)/(3x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "5/3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_143_limit_acos_sqrt_x_2_x_x_infinity(self, qalc_runner):
        """Test: limit(acos(sqrt(x^2+x)-x),infinity)"""
        result = qalc_runner.evaluate("limit(acos(sqrt(x^2+x)-x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "pi / 3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_144_limit_acot_x_x_2_x_infinity(self, qalc_runner):
        """Test: limit(acot(x)/(x^2-x),infinity)"""
        result = qalc_runner.evaluate("limit(acot(x)/(x^2-x),infinity)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_145_limit_sqrt_pi_2_atan_1_x_1_2_1(self, qalc_runner):
        """Test: limit(sqrt(pi/2-atan(1/(x-1)^2)),1)"""
        result = qalc_runner.evaluate("limit(sqrt(pi/2-atan(1/(x-1)^2)),1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_146_limit_x_3_2x_2_x_x_2_1_1(self, qalc_runner):
        """Test: limit((x^3-2x^2+x)/(x^2-1),1)"""
        result = qalc_runner.evaluate("limit((x^3-2x^2+x)/(x^2-1),1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_147_limit_x_3_9x_x_4_3x_3_x_3_3(self, qalc_runner):
        """Test: limit((x^3-9x)/(x^4-3x^3-x+3),3)"""
        result = qalc_runner.evaluate("limit((x^3-9x)/(x^4-3x^3-x+3),3)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "9/13"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_148_limit_cbrt_8x_2x_root_x_4_x_1(self, qalc_runner):
        """Test: limit((cbrt(8x)-2x)/(root(x,4)-x),1)"""
        result = qalc_runner.evaluate("limit((cbrt(8x)-2x)/(root(x,4)-x),1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "16/9"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_149_limit_sqrt_x_1_sqrt_2_x_2_1_1(self, qalc_runner):
        """Test: limit((sqrt(x+1)-sqrt(2))/(x^2-1),1)"""
        result = qalc_runner.evaluate("limit((sqrt(x+1)-sqrt(2))/(x^2-1),1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1 / (sqrt(2) * 4)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_150_limit_5_x_1_x_0(self, qalc_runner):
        """Test: limit((5^x-1)/(x),0)"""
        result = qalc_runner.evaluate("limit((5^x-1)/(x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "ln(5)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_151_limit_3x_3_3_3_x_3_1(self, qalc_runner):
        """Test: limit((3x^3-3)/(3^x-3),1)"""
        result = qalc_runner.evaluate("limit((3x^3-3)/(3^x-3),1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3 / ln(3)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_152_limit_e_x_e_x_x_0(self, qalc_runner):
        """Test: limit((e^x-e^(-x))/(x),0)"""
        result = qalc_runner.evaluate("limit((e^x-e^(-x))/(x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_153_limit_1_2_cos_x_pi_3x_pi_3(self, qalc_runner):
        """Test: limit((1-2*cos(x))/(pi-3x),pi/3)"""
        result = qalc_runner.evaluate("limit((1-2*cos(x))/(pi-3x),pi/3)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1 / sqrt(3)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_154_limit_sin_x_e_x_1_0(self, qalc_runner):
        """Test: limit((sin(x))/(e^x-1),0)"""
        result = qalc_runner.evaluate("limit((sin(x))/(e^x-1),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_155_limit_atan_3x_asin_2x_0(self, qalc_runner):
        """Test: limit(atan(3x)/asin(2x),0)"""
        result = qalc_runner.evaluate("limit(atan(3x)/asin(2x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_156_limit_e_x_e_x_2x_sin_x_0(self, qalc_runner):
        """Test: limit((e^x-e^(-x))/(2x-sin(x)),0)"""
        result = qalc_runner.evaluate("limit((e^x-e^(-x))/(2x-sin(x)),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_157_limit_x_3_pi_x_sin_3x_0(self, qalc_runner):
        """Test: limit((x^3+pi*x)/sin(3x),0)"""
        result = qalc_runner.evaluate("limit((x^3+pi*x)/sin(3x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "pi / 3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_158_limit_ln_1_4x_3_x_1_0(self, qalc_runner):
        """Test: limit(ln(1+4x)/(3^x-1),0)"""
        result = qalc_runner.evaluate("limit(ln(1+4x)/(3^x-1),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "4 / ln(3)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_159_limit_sin_4x_ln_1_sin_x_0(self, qalc_runner):
        """Test: limit(sin(4x)/ln(1+sin(x)),0)"""
        result = qalc_runner.evaluate("limit(sin(4x)/ln(1+sin(x)),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_160_limit_3_ln_1_2x_2_atan_3x_0(self, qalc_runner):
        """Test: limit((3*ln(1-2x))/(2*atan(3x)),0)"""
        result = qalc_runner.evaluate("limit((3*ln(1-2x))/(2*atan(3x)),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_161_limit_atan_x_x_2_2_3x_3_2x_0(self, qalc_runner):
        """Test: limit((atan(x)+x^2)/(2^(3x)-3^(2x)),0)"""
        result = qalc_runner.evaluate("limit((atan(x)+x^2)/(2^(3x)-3^(2x)),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1 / (3 * ln(2) - 2 * ln(3))"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_162_limit_atan_x_pi_2_pi_2x_pi_2(self, qalc_runner):
        """Test: limit(atan(x-pi/2)/(pi-2x),pi/2)"""
        result = qalc_runner.evaluate("limit(atan(x-pi/2)/(pi-2x),pi/2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_163_limit_e_3x_e_2x_2_asin_x_sin_x_0(self, qalc_runner):
        """Test: limit((e^(3x)-e^(-2x))/(2*asin(x)-sin(x)),0)"""
        result = qalc_runner.evaluate("limit((e^(3x)-e^(-2x))/(2*asin(x)-sin(x)),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "5"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_164_limit_ln_cos_3x_atan_4x_0(self, qalc_runner):
        """Test: limit(ln(cos(3x))/atan(4x),0)"""
        result = qalc_runner.evaluate("limit(ln(cos(3x))/atan(4x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_165_limit_1_x_2_1_2x_x_2_4x_3_0(self, qalc_runner):
        """Test: limit(((1+x)^2-(1+2x))/(x^2+4x^3),0)"""
        result = qalc_runner.evaluate("limit(((1+x)^2-(1+2x))/(x^2+4x^3),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_166_limit_x_2_3x_2_2_x_3_3x_2_1(self, qalc_runner):
        """Test: limit((x^2+3x+2)^2/(x^3-3x-2),-1)"""
        result = qalc_runner.evaluate("limit((x^2+3x+2)^2/(x^3-3x-2),-1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1/3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_167_limit_1_cos_x_4_4x_2_0(self, qalc_runner):
        """Test: limit((1-cos(x)^4)/(4x^2),0)"""
        result = qalc_runner.evaluate("limit((1-cos(x)^4)/(4x^2),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_168_limit_x_sin_x_e_x_e_x_2x_0(self, qalc_runner):
        """Test: limit((x-sin(x))/(e^x-e^(-x)-2x),0)"""
        result = qalc_runner.evaluate("limit((x-sin(x))/(e^x-e^(-x)-2x),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_169_limit_e_3x_3x_1_sin_x_2_0(self, qalc_runner):
        """Test: limit((e^(3x)-3x-1)/(sin(x)^2),0)"""
        result = qalc_runner.evaluate("limit((e^(3x)-3x-1)/(sin(x)^2),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "9/2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_limits_170_limit_x_3_x_atan_x_0(self, qalc_runner):
        """Test: limit((x^3)/(x-atan(x)),0)"""
        result = qalc_runner.evaluate("limit((x^3)/(x-atan(x)),0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"


class TestMatrixvector:
    """Tests from matrixvector.batch - 130 tests."""

    def test_matrixvector_000_1(self, qalc_runner):
        """Test: (1,)"""
        result = qalc_runner.evaluate("(1,)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  0]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_001_1(self, qalc_runner):
        """Test: 1,"""
        result = qalc_runner.evaluate("1,")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  0]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_002_expr(self, qalc_runner):
        """Test: [,,,]"""
        result = qalc_runner.evaluate("[,,,]")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[0  0  0  0]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_003_2(self, qalc_runner):
        """Test: (,,,-2)"""
        result = qalc_runner.evaluate("(,,,-2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[0  0  0  -2]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_004_1_2(self, qalc_runner):
        """Test: (1;;2)"""
        result = qalc_runner.evaluate("(1;;2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  0  2]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_005_1_1(self, qalc_runner):
        """Test: (1,1)"""
        result = qalc_runner.evaluate("(1,1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  1]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_006_1_2_4_5(self, qalc_runner):
        """Test: ((1, 2), (4, 5))"""
        result = qalc_runner.evaluate("((1, 2), (4, 5))")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2; 4  5]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_007_1_2_3_4_5_6(self, qalc_runner):
        """Test: ((1; 2; 3); (4; 5; 6))"""
        result = qalc_runner.evaluate("((1; 2; 3); (4; 5; 6))")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2  3; 4  5  6]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_008_1_2_4_5(self, qalc_runner):
        """Test: [[1, 2], [4, 5]]"""
        result = qalc_runner.evaluate("[[1, 2], [4, 5]]")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2; 4  5]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_009_1_2_3_4_5_6_4_5(self, qalc_runner):
        """Test: ( 1; 2; 3, 4, 5, 6 ); (4; 5)"""
        result = qalc_runner.evaluate("( 1; 2; 3, 4, 5, 6 ); (4; 5)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "([1  2  3  4  5  6], [4  5])"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_010_0_1_1_23_1_2(self, qalc_runner):
        """Test: [-0.1, 1.23, ], [.1, , -.2], [,,]"""
        result = qalc_runner.evaluate("[-0.1, 1.23, ], [.1, , -.2], [,,]")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[-0.1  1.23  0; 0.1  0  -0.2; 0  0  0]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_011_1_2_3_2_2(self, qalc_runner):
        """Test: (1; 2; 3) * 2 - 2"""
        result = qalc_runner.evaluate("(1; 2; 3) * 2 - 2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[0  2  4]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_012_adj_1_2_4_5(self, qalc_runner):
        """Test: adj([1 2; 4 5])"""
        result = qalc_runner.evaluate("adj([1 2; 4 5])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[5  -2; -4  1]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_013_adj_1_2_3_4_5_6_1_0_9(self, qalc_runner):
        """Test: adj([1, 2, 3; 4, 5, 6; 1, 0, 9])"""
        result = qalc_runner.evaluate("adj([1, 2, 3; 4, 5, 6; 1, 0, 9])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[45  -18  -3; -30  6  6; -5  2  -3]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_014_adj_3_4_7_9_5_4_1_4_8_7_8_5_4_3_0_9(self, qalc_runner):
        """Test: adj([3 4 7 9; 5 4 -1 4; 8 7 8 5; 4 3 0 9])"""
        result = qalc_runner.evaluate("adj([3 4 7 9; 5 4 -1 4; 8 7 8 5; 4 3 0 9])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[240  264  -177  -259; -284  -436  194  370; 16  100  -53  -31; -12  28  14  -54]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_015_cofactor_1_2_4_5_1_1(self, qalc_runner):
        """Test: cofactor([1 2; 4 5], 1, 1)"""
        result = qalc_runner.evaluate("cofactor([1 2; 4 5], 1, 1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "5"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_016_cofactor_1_2_3_4_5_6_1_0_9_1_2(self, qalc_runner):
        """Test: cofactor([1 2 3; 4 5 6; 1 0 9], 1, 2)"""
        result = qalc_runner.evaluate("cofactor([1 2 3; 4 5 6; 1 0 9], 1, 2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-30"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_017_cofactor_3_4_7_9_5_4_1_4_8_7_8_5_4_3_0_9(self, qalc_runner):
        """Test: cofactor([3 4 7 9; 5 4 -1 4; 8 7 8 5; 4 3 0 9], 4, 4)"""
        result = qalc_runner.evaluate("cofactor([3 4 7 9; 5 4 -1 4; 8 7 8 5; 4 3 0 9], 4, 4)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-54"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_018_columns(self, qalc_runner):
        """Test: columns([])"""
        result = qalc_runner.evaluate("columns([])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_019_columns_1(self, qalc_runner):
        """Test: columns([1])"""
        result = qalc_runner.evaluate("columns([1])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_020_columns_1_2_4_5(self, qalc_runner):
        """Test: columns([1 2; 4 5])"""
        result = qalc_runner.evaluate("columns([1 2; 4 5])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_021_columns(self, qalc_runner):
        """Test: columns([[,,,]])"""
        result = qalc_runner.evaluate("columns([[,,,]])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_022_matrix_1_1_2(self, qalc_runner):
        """Test: matrix(1, 1, [2])"""
        result = qalc_runner.evaluate("matrix(1, 1, [2])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_023_matrix_1_3_2(self, qalc_runner):
        """Test: matrix(1, 3, 2)"""
        result = qalc_runner.evaluate("matrix(1, 3, 2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[2  0  0]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_024_matrix_3_1_1_2(self, qalc_runner):
        """Test: matrix(3, 1, [1 2])"""
        result = qalc_runner.evaluate("matrix(3, 1, [1 2])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1; 2; 0]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_025_matrix_3_3(self, qalc_runner):
        """Test: matrix(3, 3, [])"""
        result = qalc_runner.evaluate("matrix(3, 3, [])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[0  0  0; 0  0  0; 0  0  0]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_026_matrix_3_3_1_2_3_4_5_6_7_8_9_10(self, qalc_runner):
        """Test: matrix(3, 3, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10)"""
        result = qalc_runner.evaluate("matrix(3, 3, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2  3; 4  5  6; 7  8  9]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_027_vector(self, qalc_runner):
        """Test: vector()"""
        result = qalc_runner.evaluate("vector()")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_028_vector(self, qalc_runner):
        """Test: vector(,)"""
        result = qalc_runner.evaluate("vector(,)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[0  0]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_029_vector_1_2_3(self, qalc_runner):
        """Test: vector(1, 2, 3)"""
        result = qalc_runner.evaluate("vector(1, 2, 3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2  3]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_030_matrix2vector_0(self, qalc_runner):
        """Test: matrix2vector([[0]])"""
        result = qalc_runner.evaluate("matrix2vector([[0]])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_031_matrix2vector_1_2_4_5(self, qalc_runner):
        """Test: matrix2vector([1 2; 4 5])"""
        result = qalc_runner.evaluate("matrix2vector([1 2; 4 5])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2  4  5]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_032_matrix2vector_1_2_3_4_5_6_7_8_9(self, qalc_runner):
        """Test: matrix2vector([1 2 3; 4 5 6; 7 8 9])"""
        result = qalc_runner.evaluate("matrix2vector([1 2 3; 4 5 6; 7 8 9])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2  3  4  5  6  7  8  9]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_033_horzcat_1_2_3_4_5_6_7(self, qalc_runner):
        """Test: horzcat([1], [2 3], [4 5 6 7])"""
        result = qalc_runner.evaluate("horzcat([1], [2 3], [4 5 6 7])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2  3  4  5  6  7]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_034_horzcat_1_2_3_4_5_6_7_8_9_10_11_12(self, qalc_runner):
        """Test: horzcat([1; 2], [3 4; 5 6], [7 8 9; 10 11 12])"""
        result = qalc_runner.evaluate("horzcat([1; 2], [3 4; 5 6], [7 8 9; 10 11 12])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  3  4  7  8  9; 2  5  6  10  11  12]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_035_vertcat_1_2_3_4_5_6(self, qalc_runner):
        """Test: vertcat([1 2], [3 4], [5 6])"""
        result = qalc_runner.evaluate("vertcat([1 2], [3 4], [5 6])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2; 3  4; 5  6]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_036_1_2_3_4_5_6_7_8_9_10_11_12(self, qalc_runner):
        """Test: ((1; 2; 3); (4; 5; 6)) * ((7; 8); (9; 10); (11; 12))"""
        result = qalc_runner.evaluate("((1; 2; 3); (4; 5; 6)) * ((7; 8); (9; 10); (11; 12))")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[58  64; 139  154]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_037_cross_1_2_3_4_5_6(self, qalc_runner):
        """Test: cross((1; 2; 3); (4; 5; 6))"""
        result = qalc_runner.evaluate("cross((1; 2; 3); (4; 5; 6))")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[-3  6  -3]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_038_det_1(self, qalc_runner):
        """Test: det([[1]])"""
        result = qalc_runner.evaluate("det([[1]])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_039_det_1_2_4_5(self, qalc_runner):
        """Test: det([1 2; 4 5])"""
        result = qalc_runner.evaluate("det([1 2; 4 5])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_040_det_1_2_3_4_5_6_1_0_9(self, qalc_runner):
        """Test: det([1 2 3; 4 5 6; 1 0 9])"""
        result = qalc_runner.evaluate("det([1 2 3; 4 5 6; 1 0 9])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-30"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_041_det_3_4_7_9_5_4_1_4_8_7_8_5_4_3_0_9(self, qalc_runner):
        """Test: det([3 4 7 9; 5 4 -1 4; 8 7 8 5; 4 3 0 9])"""
        result = qalc_runner.evaluate("det([3 4 7 9; 5 4 -1 4; 8 7 8 5; 4 3 0 9])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-412"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_042_dimension(self, qalc_runner):
        """Test: dimension([])"""
        result = qalc_runner.evaluate("dimension([])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_043_dimension_0(self, qalc_runner):
        """Test: dimension([0])"""
        result = qalc_runner.evaluate("dimension([0])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_044_dimension_1_2_3_4(self, qalc_runner):
        """Test: dimension([1 2 3 4])"""
        result = qalc_runner.evaluate("dimension([1 2 3 4])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_045_dot_2_3(self, qalc_runner):
        """Test: dot((2); (3))"""
        result = qalc_runner.evaluate("dot((2); (3))")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "6"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_046_dot_1_2_3_4(self, qalc_runner):
        """Test: dot((1; 2); (3, 4))"""
        result = qalc_runner.evaluate("dot((1; 2); (3, 4))")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "11"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_047_dot_1_2_3_4_5_6(self, qalc_runner):
        """Test: dot((1; 2; 3); (4; 5; 6))"""
        result = qalc_runner.evaluate("dot((1; 2; 3); (4; 5; 6))")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "32"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_048_1_2_3_4_5_6(self, qalc_runner):
        """Test: (1; 2; 3).(4; 5; 6)"""
        result = qalc_runner.evaluate("(1; 2; 3).(4; 5; 6)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "32"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_049_1_2_3_4_5_6_7_8(self, qalc_runner):
        """Test: (1; 2; 3, 4) . (5; 6; 7, 8)"""
        result = qalc_runner.evaluate("(1; 2; 3, 4) . (5; 6; 7, 8)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "70"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_050_element_1_2_3_4_1(self, qalc_runner):
        """Test: element([1 2; 3 4], 1)"""
        result = qalc_runner.evaluate("element([1 2; 3 4], 1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_051_element_1_2_3_4_5_6_1_0_9_1_3(self, qalc_runner):
        """Test: element([1 2 3; 4 5 6; 1 0 9], 1, 3)"""
        result = qalc_runner.evaluate("element([1 2 3; 4 5 6; 1 0 9], 1, 3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_052_element_1_2_3_4_5_6_2_1(self, qalc_runner):
        """Test: element([1 2 3; 4 5 6], 2, 1)"""
        result = qalc_runner.evaluate("element([1 2 3; 4 5 6], 2, 1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_053_multiply_1(self, qalc_runner):
        """Test: multiply(1)"""
        result = qalc_runner.evaluate("multiply(1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_054_multiply_1_2_4_5_2(self, qalc_runner):
        """Test: multiply([1 2; 4 5], 2)"""
        result = qalc_runner.evaluate("multiply([1 2; 4 5], 2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[2  4; 8  10]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_055_1_2_4_5_2(self, qalc_runner):
        """Test: [1 2; 4 5] * 2"""
        result = qalc_runner.evaluate("[1 2; 4 5] * 2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[2  4; 8  10]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_056_multiply_1_2_3_4(self, qalc_runner):
        """Test: multiply([1 2], 3, 4)"""
        result = qalc_runner.evaluate("multiply([1 2], 3, 4)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[12  24]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_057_1_2_times_3_times_4(self, qalc_runner):
        """Test: [1 2] times 3 times 4"""
        result = qalc_runner.evaluate("[1 2] times 3 times 4")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[12  24]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_058_1_2_3_4(self, qalc_runner):
        """Test: [1 2].*[3 4]"""
        result = qalc_runner.evaluate("[1 2].*[3 4]")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[3  8]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_059_1_2_3_4(self, qalc_runner):
        """Test: [1; 2].*[3 4]"""
        result = qalc_runner.evaluate("[1; 2].*[3 4]")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[3  4; 6  8]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_060_1_2_3_4_1_2_3_4(self, qalc_runner):
        """Test: [1 2; 3 4].*[1 2; 3 4]"""
        result = qalc_runner.evaluate("[1 2; 3 4].*[1 2; 3 4]")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  4; 9  16]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_061_pow_1_2_3_4_2(self, qalc_runner):
        """Test: pow([1 2; 3 4], 2)"""
        result = qalc_runner.evaluate("pow([1 2; 3 4], 2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  4; 9  16]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_062_1_2_3_4_2(self, qalc_runner):
        """Test: [1 2; 3 4].^2"""
        result = qalc_runner.evaluate("[1 2; 3 4].^2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  4; 9  16]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_063_2_4_3_4_1_2(self, qalc_runner):
        """Test: [2 4; 3 4].^[-1; 2]"""
        result = qalc_runner.evaluate("[2 4; 3 4].^[-1; 2]")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[0.5  0.25; 9  16]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_064_2_3_3_4(self, qalc_runner):
        """Test: [2; 3].^[3 4]"""
        result = qalc_runner.evaluate("[2; 3].^[3 4]")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[8  16; 27  81]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_065_2_4_12_2(self, qalc_runner):
        """Test: [2 4 12] / 2"""
        result = qalc_runner.evaluate("[2 4 12] / 2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2  6]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_066_divide_2_4_12_2(self, qalc_runner):
        """Test: divide([2 4 12], 2)"""
        result = qalc_runner.evaluate("divide([2 4 12], 2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2  6]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_067_2_4_12_2(self, qalc_runner):
        """Test: [2 4 12]./2"""
        result = qalc_runner.evaluate("[2 4 12]./2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2  6]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_068_2_4_6_12_2(self, qalc_runner):
        """Test: [[2, 4], [6, 12]] / 2"""
        result = qalc_runner.evaluate("[[2, 4], [6, 12]] / 2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2; 3  6]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_069_2_4_6_12_1_2_3_4(self, qalc_runner):
        """Test: [2 4; 6 12]./[1 2; 3 4]"""
        result = qalc_runner.evaluate("[2 4; 6 12]./[1 2; 3 4]")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[2  2; 2  3]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_070_elements(self, qalc_runner):
        """Test: elements([])"""
        result = qalc_runner.evaluate("elements([])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_071_elements_1_2(self, qalc_runner):
        """Test: elements([1 2])"""
        result = qalc_runner.evaluate("elements([1 2])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_072_elements_1_2_3_4(self, qalc_runner):
        """Test: elements([1 2; 3 4])"""
        result = qalc_runner.evaluate("elements([1 2; 3 4])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_073_entrywise_x_4_10_12_x(self, qalc_runner):
        """Test: entrywise(x, [4 10 12], x)"""
        result = qalc_runner.evaluate("entrywise(x, [4 10 12], x)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[4  10  12]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_074_entrywise_x_y_4_10_12_x_2_2_4_y(self, qalc_runner):
        """Test: entrywise(x / y, [4 10 12], x, [2 2 4], y)"""
        result = qalc_runner.evaluate("entrywise(x / y, [4 10 12], x, [2 2 4], y)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[2  5  3]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_075_entrywise_x_y_z_4_10_12_x_2_2_4_y_1_2_3_(self, qalc_runner):
        """Test: entrywise(x / y + z, [4 10 12], x, [2 2 4], y, [1 2 3], z)"""
        result = qalc_runner.evaluate("entrywise(x / y + z, [4 10 12], x, [2 2 4], y, [1 2 3], z)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[3  7  6]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_076_column_1_1(self, qalc_runner):
        """Test: column([1], 1)"""
        result = qalc_runner.evaluate("column([1], 1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_077_column_1_2_1(self, qalc_runner):
        """Test: column([1, 2], 1)"""
        result = qalc_runner.evaluate("column([1, 2], 1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_078_column_1_2_3_4_2(self, qalc_runner):
        """Test: column([1 2; 3 4], 2)"""
        result = qalc_runner.evaluate("column([1 2; 3 4], 2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[2  4]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_079_row_1_1(self, qalc_runner):
        """Test: row([1], 1)"""
        result = qalc_runner.evaluate("row([1], 1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_080_row_1_2_1(self, qalc_runner):
        """Test: row([1 2], 1)"""
        result = qalc_runner.evaluate("row([1 2], 1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_081_row_1_2_3_4_2(self, qalc_runner):
        """Test: row([1 2; 3 4], 2)"""
        result = qalc_runner.evaluate("row([1 2; 3 4], 2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[3  4]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_082_genvector_x_10_1_2_2(self, qalc_runner):
        """Test: genvector(x+10, 1, 2, 2)"""
        result = qalc_runner.evaluate("genvector(x+10, 1, 2, 2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[11  12]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_083_genvector_x_10_1_2_3(self, qalc_runner):
        """Test: genvector(x+10, 1, 2, 3)"""
        result = qalc_runner.evaluate("genvector(x+10, 1, 2, 3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[11  11.5  12]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_084_genvector_x_10_1_2_5(self, qalc_runner):
        """Test: genvector(x+10, -1, 2, 5)"""
        result = qalc_runner.evaluate("genvector(x+10, -1, 2, 5)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[9  9.75  10.5  11.25  12]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_085_genvector_x_10_1_2_7_x_0(self, qalc_runner):
        """Test: genvector(x+10, -1, 2, 7, x, 0)"""
        result = qalc_runner.evaluate("genvector(x+10, -1, 2, 7, x, 0)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[9  9.5  10  10.5  11  11.5  12]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_086_genvector_x_100_3_5_2_x_1(self, qalc_runner):
        """Test: genvector(x+100, -3, 5, 2, x, 1)"""
        result = qalc_runner.evaluate("genvector(x+100, -3, 5, 2, x, 1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[97  99  101  103  105]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_087_genvector_x_100_1_2_1_y_1(self, qalc_runner):
        """Test: genvector(x+100, 1, 2, 1, y, 1)"""
        result = qalc_runner.evaluate("genvector(x+100, 1, 2, 1, y, 1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[(x + 100)  (x + 100)]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_088_hadamard_2_3_4(self, qalc_runner):
        """Test: hadamard([2], [3], [4])"""
        result = qalc_runner.evaluate("hadamard([2], [3], [4])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "24"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_089_hadamard_1_2_3_4_5_6_7_8_9_10_11_12(self, qalc_runner):
        """Test: hadamard([1 2 3; 4 5 6]; [7 8 9; 10 11 12])"""
        result = qalc_runner.evaluate("hadamard([1 2 3; 4 5 6]; [7 8 9; 10 11 12])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[7  16  27; 40  55  72]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_090_identity_1(self, qalc_runner):
        """Test: identity(1)"""
        result = qalc_runner.evaluate("identity(1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_091_identity_3(self, qalc_runner):
        """Test: identity(3)"""
        result = qalc_runner.evaluate("identity(3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  0  0; 0  1  0; 0  0  1]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_092_identity_1_2_4_5(self, qalc_runner):
        """Test: identity([1 2; 4 5])"""
        result = qalc_runner.evaluate("identity([1 2; 4 5])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  0; 0  1]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_093_magnitude_2(self, qalc_runner):
        """Test: magnitude(-2)"""
        result = qalc_runner.evaluate("magnitude(-2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_094_magnitude_2(self, qalc_runner):
        """Test: magnitude([-2])"""
        result = qalc_runner.evaluate("magnitude([-2])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_095_magnitude_2_3_4(self, qalc_runner):
        """Test: magnitude([-2, 3, 4])"""
        result = qalc_runner.evaluate("magnitude([-2, 3, 4])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "5.385164807"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_096_part_1_1_1_1_1(self, qalc_runner):
        """Test: part([1], 1, 1, 1, 1)"""
        result = qalc_runner.evaluate("part([1], 1, 1, 1, 1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_097_part_1_2_3_4_5_6_7_8_9_10_11_12_2_2_2_2(self, qalc_runner):
        """Test: part([1 2 3; 4 5 6; 7 8 9; 10 11 12], 2, 2, 2, 2)"""
        result = qalc_runner.evaluate("part([1 2 3; 4 5 6; 7 8 9; 10 11 12], 2, 2, 2, 2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "5"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_098_part_1_2_3_4_5_6_7_8_9_10_11_12_1_3_2_3(self, qalc_runner):
        """Test: part([1 2 3; 4 5 6; 7 8 9; 10 11 12], 1, 3, 2, 3)"""
        result = qalc_runner.evaluate("part([1 2 3; 4 5 6; 7 8 9; 10 11 12], 1, 3, 2, 3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[3; 6]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_099_part_1_2_3_4_5_6_7_8_9_10_11_12_1_2_4_3(self, qalc_runner):
        """Test: part([1 2 3; 4 5 6; 7 8 9; 10 11 12], 1, 2, 4, 3)"""
        result = qalc_runner.evaluate("part([1 2 3; 4 5 6; 7 8 9; 10 11 12], 1, 2, 4, 3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[2  3; 5  6; 8  9; 11  12]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_100_1_2_3_4_1(self, qalc_runner):
        """Test: ((1; 2); (3; 4))^-1"""
        result = qalc_runner.evaluate("((1; 2); (3; 4))^-1")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[-2  1; 1.5  -0.5]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_101_inverse_1_2_3_5(self, qalc_runner):
        """Test: inverse([1 2; 3 5])"""
        result = qalc_runner.evaluate("inverse([1 2; 3 5])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[-5  2; 3  -1]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_102_inverse_1_2_3_4_5_6_1_0_9(self, qalc_runner):
        """Test: inverse([1  2  3; 4  5  6; 1  0  9])"""
        result = qalc_runner.evaluate("inverse([1  2  3; 4  5  6; 1  0  9])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[-1.5  0.6  0.1; 1  -0.2  -0.2; 0.1666666667  -0.06666666667  0.1]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_103_inverse_1_1_1_1_2_4_1_4_2_4_3_4_4_3_0_2(self, qalc_runner):
        """Test: inverse([1 1 1 1; 2 4 -1 4; 2 4 3 4; 4 3 0 2])"""
        result = qalc_runner.evaluate("inverse([1 1 1 1; 2 4 -1 4; 2 4 3 4; 4 3 0 2])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[2  0.125  -0.625  0; -6  -0.75  1.75  1; 0  -0.25  0.25  0; 5  0.875  -1.375  -1]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_104_rk_1_2_3_3_6_9(self, qalc_runner):
        """Test: rk([1 2 3; 3 6 9])"""
        result = qalc_runner.evaluate("rk([1 2 3; 3 6 9])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_105_rk_1_2_3_0_2_2_1_4_5(self, qalc_runner):
        """Test: rk([1 2 3; 0 2 2; 1 4 5])"""
        result = qalc_runner.evaluate("rk([1 2 3; 0 2 2; 1 4 5])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_106_rk_1_2_3_0_2_2_1_2_1(self, qalc_runner):
        """Test: rk([1 2 3; 0 2 2; 1 -2 -1])"""
        result = qalc_runner.evaluate("rk([1 2 3; 0 2 2; 1 -2 -1])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_107_rk_identity_3(self, qalc_runner):
        """Test: rk(identity(3))"""
        result = qalc_runner.evaluate("rk(identity(3))")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_108_combine_1_2(self, qalc_runner):
        """Test: combine([1, 2])"""
        result = qalc_runner.evaluate("combine([1, 2])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_109_combine_1_2_3_4_5_6(self, qalc_runner):
        """Test: combine([1, 2], [3], [4, 5, 6])"""
        result = qalc_runner.evaluate("combine([1, 2], [3], [4, 5, 6])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2  3  4  5  6]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_110_norm_2(self, qalc_runner):
        """Test: norm([2])"""
        result = qalc_runner.evaluate("norm([2])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_111_norm_3_4(self, qalc_runner):
        """Test: norm([3, 4])"""
        result = qalc_runner.evaluate("norm([3, 4])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "5"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_112_norm_2_3_6(self, qalc_runner):
        """Test: norm([2, 3, 6])"""
        result = qalc_runner.evaluate("norm([2, 3, 6])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "7"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_113_permanent_1(self, qalc_runner):
        """Test: permanent([1])"""
        result = qalc_runner.evaluate("permanent([1])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_114_permanent_1_2_4_5(self, qalc_runner):
        """Test: permanent([1 2; 4 5])"""
        result = qalc_runner.evaluate("permanent([1 2; 4 5])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "13"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_115_permanent_1_2_3_4_5_6_1_0_9(self, qalc_runner):
        """Test: permanent([1 2 3; 4 5 6; 1 0 9])"""
        result = qalc_runner.evaluate("permanent([1 2 3; 4 5 6; 1 0 9])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "144"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_116_permanent_3_4_7_9_5_4_1_4_8_7_8_5_4_3_0_(self, qalc_runner):
        """Test: permanent([3 4 7 9; 5 4 -1 4; 8 7 8 5; 4 3 0 9])"""
        result = qalc_runner.evaluate("permanent([3 4 7 9; 5 4 -1 4; 8 7 8 5; 4 3 0 9])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "11028"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_117_rank_6_7_1_4(self, qalc_runner):
        """Test: rank([6, 7, 1, 4])"""
        result = qalc_runner.evaluate("rank([6, 7, 1, 4])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[3  4  1  2]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_118_rank_1_2_5_10_1(self, qalc_runner):
        """Test: rank([-1, 2, 5, 10], 1)"""
        result = qalc_runner.evaluate("rank([-1, 2, 5, 10], 1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  2  3  4]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_119_rank_1_2_5_10_0(self, qalc_runner):
        """Test: rank([-1, 2, 5, 10], 0)"""
        result = qalc_runner.evaluate("rank([-1, 2, 5, 10], 0)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[4  3  2  1]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_120_rref_1_3_1_9_1_1_1_1_3_11_5_35(self, qalc_runner):
        """Test: rref([1 3 1 9; 1 1 -1 1; 3 11 5 35])"""
        result = qalc_runner.evaluate("rref([1 3 1 9; 1 1 -1 1; 3 11 5 35])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  0  -2  -3; 0  1  1  4; 0  0  0  0]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_121_rows_1(self, qalc_runner):
        """Test: rows([1])"""
        result = qalc_runner.evaluate("rows([1])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_122_rows_1_2_3_4(self, qalc_runner):
        """Test: rows([1 2; 3 4])"""
        result = qalc_runner.evaluate("rows([1 2; 3 4])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_123_sort_5_2_0_1_3_4_0(self, qalc_runner):
        """Test: sort([5, 2, 0, 1, 3, -4, 0])"""
        result = qalc_runner.evaluate("sort([5, 2, 0, 1, 3, -4, 0])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[-4  0  0  1  2  3  5]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_124_sort_5_2_0_1_3_4_0_1(self, qalc_runner):
        """Test: sort([5, 2, 0, 1, 3, -4, 0], 1)"""
        result = qalc_runner.evaluate("sort([5, 2, 0, 1, 3, -4, 0], 1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[-4  0  0  1  2  3  5]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_125_sort_5_2_0_1_3_4_0_0(self, qalc_runner):
        """Test: sort([5, 2, 0, 1, 3, -4, 0], 0)"""
        result = qalc_runner.evaluate("sort([5, 2, 0, 1, 3, -4, 0], 0)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[5  3  2  1  0  0  -4]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_126_transpose_1_2_3_4(self, qalc_runner):
        """Test: transpose([1 2; 3 4])"""
        result = qalc_runner.evaluate("transpose([1 2; 3 4])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  3; 2  4]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_127_1_2_3_4_5_6(self, qalc_runner):
        """Test: [1 2 3; 4 5 6].'"""
        result = qalc_runner.evaluate("[1 2 3; 4 5 6].'")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[1  4; 2  5; 3  6]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_128_slice_5_1_1(self, qalc_runner):
        """Test: slice([5], 1, 1)"""
        result = qalc_runner.evaluate("slice([5], 1, 1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "5"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_matrixvector_129_slice_5_6_7_8_9_2_4(self, qalc_runner):
        """Test: slice([5, 6, 7, 8, 9], 2, 4)"""
        result = qalc_runner.evaluate("slice([5, 6, 7, 8, 9], 2, 4)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "[6  7  8]"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"


class TestNumberbase:
    """Tests from numberbase.batch - 14 tests."""

    def test_numberbase_000_52_to_bin(self, qalc_runner):
        """Test: 52 to bin"""
        result = qalc_runner.evaluate("52 to bin")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0011 0100"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_numberbase_001_52_to_bin16(self, qalc_runner):
        """Test: 52 to bin16"""
        result = qalc_runner.evaluate("52 to bin16")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0000 0000 0011 0100"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_numberbase_002_52_to_oct(self, qalc_runner):
        """Test: 52 to oct"""
        result = qalc_runner.evaluate("52 to oct")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "064"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_numberbase_003_52_to_hex(self, qalc_runner):
        """Test: 52 to hex"""
        result = qalc_runner.evaluate("52 to hex")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0x34"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_numberbase_004_0x34(self, qalc_runner):
        """Test: 0x34"""
        result = qalc_runner.evaluate("0x34")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "52"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_numberbase_005_hex_34(self, qalc_runner):
        """Test: hex(34)"""
        result = qalc_runner.evaluate("hex(34)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "52"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_numberbase_006_523_2_250_to_bin(self, qalc_runner):
        """Test: 523<<2&250 to bin"""
        result = qalc_runner.evaluate("523<<2&250 to bin")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0010 1000"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_numberbase_007_52_345_to_float(self, qalc_runner):
        """Test: 52.345 to float"""
        result = qalc_runner.evaluate("52.345 to float")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0100 0010 0101 0001 0110 0001 0100 1000"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_numberbase_008_float_01000010010100010110000101001000(self, qalc_runner):
        """Test: float(01000010010100010110000101001000)"""
        result = qalc_runner.evaluate("float(01000010010100010110000101001000)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "52.34500122"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_numberbase_009_floatError_52_345(self, qalc_runner):
        """Test: floatError(52.345)"""
        result = qalc_runner.evaluate("floatError(52.345)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.000001220703125"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_numberbase_010_1978_to_roman(self, qalc_runner):
        """Test: 1978 to roman"""
        result = qalc_runner.evaluate("1978 to roman")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "MCMLXXVIII"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_numberbase_011_52_to_base_32(self, qalc_runner):
        """Test: 52 to base 32"""
        result = qalc_runner.evaluate("52 to base 32")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1K"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_numberbase_012_sqrt_32_to_base_sqrt_2(self, qalc_runner):
        """Test: sqrt(32) to base sqrt(2)"""
        result = qalc_runner.evaluate("sqrt(32) to base sqrt(2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "100000"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_numberbase_013_5p10_AEp_2_p23(self, qalc_runner):
        """Test: 5p10+AEp-2*p23"""
        result = qalc_runner.evaluate("5p10+AEp-2*p23", settings=['input base 16'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "364909568"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"


class TestOperators:
    """Tests from operators.batch - 30 tests."""

    def test_operators_000_1_2(self, qalc_runner):
        """Test: 1 + 2"""
        result = qalc_runner.evaluate("1 + 2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_001_1_plus_2(self, qalc_runner):
        """Test: 1 plus 2"""
        result = qalc_runner.evaluate("1 plus 2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_002_5_2(self, qalc_runner):
        """Test: 5−2"""
        result = qalc_runner.evaluate("5−2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_003_5_minus_3(self, qalc_runner):
        """Test: 5 minus 3"""
        result = qalc_runner.evaluate("5 minus 3")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_004_5_2(self, qalc_runner):
        """Test: 5--2"""
        result = qalc_runner.evaluate("5--2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "7"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_005_5_2(self, qalc_runner):
        """Test: 5---2"""
        result = qalc_runner.evaluate("5---2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_006_5_2(self, qalc_runner):
        """Test: -5-2"""
        result = qalc_runner.evaluate("-5-2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-7"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_007_5_minus_minus_3(self, qalc_runner):
        """Test: 5 minus minus 3"""
        result = qalc_runner.evaluate("5 minus minus 3")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "8"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_008_5_minus_3(self, qalc_runner):
        """Test: 5 minus - 3"""
        result = qalc_runner.evaluate("5 minus - 3")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "8"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_009_2_3(self, qalc_runner):
        """Test: 2*3"""
        result = qalc_runner.evaluate("2*3")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "6"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_010_3_4(self, qalc_runner):
        """Test: 3 × 4"""
        result = qalc_runner.evaluate("3 × 4")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "12"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_011_4_times_5(self, qalc_runner):
        """Test: 4 times 5"""
        result = qalc_runner.evaluate("4 times 5")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "20"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_012_5_6(self, qalc_runner):
        """Test: 5 ⋅ 6"""
        result = qalc_runner.evaluate("5 ⋅ 6")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "30"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_013_6_2(self, qalc_runner):
        """Test: 6/2"""
        result = qalc_runner.evaluate("6/2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_014_12_per_3(self, qalc_runner):
        """Test: 12 per 3"""
        result = qalc_runner.evaluate("12 per 3")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_015_1_2(self, qalc_runner):
        """Test: 1/2"""
        result = qalc_runner.evaluate("1/2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.5"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_016_6_2(self, qalc_runner):
        """Test: 6%2"""
        result = qalc_runner.evaluate("6%2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_017_7_rem_2(self, qalc_runner):
        """Test: 7 rem 2"""
        result = qalc_runner.evaluate("7 rem 2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_018_8_3(self, qalc_runner):
        """Test: -8%3"""
        result = qalc_runner.evaluate("-8%3")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_019_3_2(self, qalc_runner):
        """Test: 3 %% 2"""
        result = qalc_runner.evaluate("3 %% 2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_020_3_2(self, qalc_runner):
        """Test: 3 %% -2"""
        result = qalc_runner.evaluate("3 %% -2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_021_3_mod_2(self, qalc_runner):
        """Test: 3 mod -2"""
        result = qalc_runner.evaluate("3 mod -2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_022_5_2(self, qalc_runner):
        """Test: 5//2"""
        result = qalc_runner.evaluate("5//2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_023_5_2(self, qalc_runner):
        """Test: 5\\2"""
        result = qalc_runner.evaluate("5\\2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_024_5_div_2(self, qalc_runner):
        """Test: 5 div 2"""
        result = qalc_runner.evaluate("5 div 2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_025_5_2(self, qalc_runner):
        """Test: 5 ^ 2"""
        result = qalc_runner.evaluate("5 ^ 2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "25"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_026_5_3(self, qalc_runner):
        """Test: 5 ** 3"""
        result = qalc_runner.evaluate("5 ** 3")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "125"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_027_4_3_2(self, qalc_runner):
        """Test: 4 ** 3 ** 2"""
        result = qalc_runner.evaluate("4 ** 3 ** 2")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "262144"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_028_1(self, qalc_runner):
        """Test: 1!"""
        result = qalc_runner.evaluate("1!")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_operators_029_5(self, qalc_runner):
        """Test: 5!"""
        result = qalc_runner.evaluate("5!")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "120"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"


class TestParser:
    """Tests from parser.batch - 27 tests."""

    def test_parser_000_0(self, qalc_runner):
        """Test: 0"""
        result = qalc_runner.evaluate("0")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_001_0(self, qalc_runner):
        """Test: -0"""
        result = qalc_runner.evaluate("-0")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_002_123456789(self, qalc_runner):
        """Test: 123456789"""
        result = qalc_runner.evaluate("123456789")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "123456789"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_003_123(self, qalc_runner):
        """Test: -123"""
        result = qalc_runner.evaluate("-123")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-123"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_004_123456789(self, qalc_runner):
        """Test: -123456789"""
        result = qalc_runner.evaluate("-123456789")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-123456789"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_005_123_456_789(self, qalc_runner):
        """Test: 123 456 789"""
        result = qalc_runner.evaluate("123 456 789")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "123456789"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_006_1_23_4_56_7_89(self, qalc_runner):
        """Test: 1 23  4 56  7  89"""
        result = qalc_runner.evaluate("1 23  4 56  7  89")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "123456789"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_007_1_23_4_56_7_89(self, qalc_runner):
        """Test: -   1 23  4 56  7  89"""
        result = qalc_runner.evaluate("-   1 23  4 56  7  89")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-123456789"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_008_0(self, qalc_runner):
        """Test: -0."""
        result = qalc_runner.evaluate("-0.")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_009_0(self, qalc_runner):
        """Test: 0."""
        result = qalc_runner.evaluate("0.")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_010_0_0(self, qalc_runner):
        """Test: 0.0"""
        result = qalc_runner.evaluate("0.0")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_011_0_01(self, qalc_runner):
        """Test: 0.01"""
        result = qalc_runner.evaluate("0.01")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.01"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_012_0_0_01(self, qalc_runner):
        """Test: -  0  .  0   01"""
        result = qalc_runner.evaluate("-  0  .  0   01")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-0.001"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_013_123(self, qalc_runner):
        """Test: .123"""
        result = qalc_runner.evaluate(".123")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.123"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_014_1_2_3(self, qalc_runner):
        """Test: - .1 2 3"""
        result = qalc_runner.evaluate("- .1 2 3")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-0.123"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_015_expr(self, qalc_runner):
        """Test: -."""
        result = qalc_runner.evaluate("-.")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_016_expr(self, qalc_runner):
        """Test: ."""
        result = qalc_runner.evaluate(".")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_017_12345_67890(self, qalc_runner):
        """Test: 12345.67890"""
        result = qalc_runner.evaluate("12345.67890")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "12345.6789"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_018_1_000_000(self, qalc_runner):
        """Test: -1.000 000"""
        result = qalc_runner.evaluate("-1.000 000")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_019_1e0(self, qalc_runner):
        """Test: 1e0"""
        result = qalc_runner.evaluate("1e0")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_020_1e0(self, qalc_runner):
        """Test: -1e0"""
        result = qalc_runner.evaluate("-1e0")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_021_1e3(self, qalc_runner):
        """Test: 1e3"""
        result = qalc_runner.evaluate("1e3")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1000"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_022_1E3(self, qalc_runner):
        """Test: 1E3"""
        result = qalc_runner.evaluate("1E3")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1000"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_023_1e_3(self, qalc_runner):
        """Test: 1e-3"""
        result = qalc_runner.evaluate("1e-3")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.001"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_024_12_3_2_3e3(self, qalc_runner):
        """Test: -12 3.2 3e3"""
        result = qalc_runner.evaluate("-12 3.2 3e3")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-123230"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_025_1e303(self, qalc_runner):
        """Test: 1e303"""
        result = qalc_runner.evaluate("1e303")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1E303"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_parser_026_11k(self, qalc_runner):
        """Test: 11k"""
        result = qalc_runner.evaluate("11k")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "11000"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"


class TestPercentages:
    """Tests from percentages.batch - 26 tests."""

    def test_percentages_000_0(self, qalc_runner):
        """Test: 0%"""
        result = qalc_runner.evaluate("0%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_001_1(self, qalc_runner):
        """Test: 1%"""
        result = qalc_runner.evaluate("1%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.01"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_002_000123(self, qalc_runner):
        """Test: .000123 %"""
        result = qalc_runner.evaluate(".000123 %")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.00000123"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_003_15(self, qalc_runner):
        """Test: -15%"""
        result = qalc_runner.evaluate("-15%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-0.15"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_004_1234(self, qalc_runner):
        """Test: 1234%"""
        result = qalc_runner.evaluate("1234%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "12.34"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_005_1e_3(self, qalc_runner):
        """Test: 1e-3%"""
        result = qalc_runner.evaluate("1e-3%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.00001"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_006_10_5(self, qalc_runner):
        """Test: 10% + 5%"""
        result = qalc_runner.evaluate("10% + 5%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.15"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_007_10_6(self, qalc_runner):
        """Test: 10%-6%"""
        result = qalc_runner.evaluate("10%-6%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.04"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_008_123_3_10(self, qalc_runner):
        """Test: 123% - 3% + 10%"""
        result = qalc_runner.evaluate("123% - 3% + 10%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1.3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_009_10_10(self, qalc_runner):
        """Test: 10% - 10%"""
        result = qalc_runner.evaluate("10% - 10%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_010_10_20(self, qalc_runner):
        """Test: 10% - 20%"""
        result = qalc_runner.evaluate("10% - 20%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-0.1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_011_10_2(self, qalc_runner):
        """Test: 10% * 2%"""
        result = qalc_runner.evaluate("10% * 2%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.002"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_012_10_2(self, qalc_runner):
        """Test: 10% / 2%"""
        result = qalc_runner.evaluate("10% / 2%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "5"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_013_10_20_30_15(self, qalc_runner):
        """Test: 10%*20%-30%/15%"""
        result = qalc_runner.evaluate("10%*20%-30%/15%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1.98"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_014_100_10(self, qalc_runner):
        """Test: 100 + 10%"""
        result = qalc_runner.evaluate("100 + 10%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "110"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_015_100_10_10(self, qalc_runner):
        """Test: 100 + 10% + 10%"""
        result = qalc_runner.evaluate("100 + 10% + 10%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "121"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_016_100_10_10(self, qalc_runner):
        """Test: 100 + (10 + 10)%"""
        result = qalc_runner.evaluate("100 + (10 + 10)%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "120"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_017_100_10(self, qalc_runner):
        """Test: 100	-	10%"""
        result = qalc_runner.evaluate("100	-	10%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "90"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_018_100_10_10(self, qalc_runner):
        """Test: 100 - 10% - 10%"""
        result = qalc_runner.evaluate("100 - 10% - 10%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "81"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_019_100_10_5(self, qalc_runner):
        """Test: 100 - (10-5) %"""
        result = qalc_runner.evaluate("100 - (10-5) %")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "95"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_020_10_100(self, qalc_runner):
        """Test: 10% + 100"""
        result = qalc_runner.evaluate("10% + 100")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "100.1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_021_10_100(self, qalc_runner):
        """Test: 10% - 100"""
        result = qalc_runner.evaluate("10% - 100")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-99.9"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_022_100_10(self, qalc_runner):
        """Test: 100 * 10%"""
        result = qalc_runner.evaluate("100 * 10%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "10"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_023_100_10(self, qalc_runner):
        """Test: 100 / 10%"""
        result = qalc_runner.evaluate("100 / 10%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1000"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_024_10_meters_20(self, qalc_runner):
        """Test: 10 meters + 20%"""
        result = qalc_runner.evaluate("10 meters + 20%")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "12 m"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_percentages_025_10_x_8(self, qalc_runner):
        """Test: 10 - x% = 8"""
        result = qalc_runner.evaluate("10 - x% = 8")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = 20"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"


class TestPolynomial:
    """Tests from polynomial.batch - 40 tests."""

    def test_polynomial_000_x_3_0(self, qalc_runner):
        """Test: x + 3 = 0"""
        result = qalc_runner.evaluate("x + 3 = 0", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = -3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_001_x_2_3x_1(self, qalc_runner):
        """Test: -x^2 + 3x = 1"""
        result = qalc_runner.evaluate("-x^2 + 3x = 1", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = (sqrt(5) + 3) / 2 or x = 3/2 - sqrt(5) / 2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_002_x_3_5x_2_4x_20_0(self, qalc_runner):
        """Test: x^3-5x^2-4x+20=0"""
        result = qalc_runner.evaluate("x^3-5x^2-4x+20=0", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = 5 or x = 2 or x = -2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_003_2x_3_5x_5x_2_21_9x_x_3_1(self, qalc_runner):
        """Test: 2x^3 + 5x -5x^2 + 21 = 9x + x^3 + 1"""
        result = qalc_runner.evaluate("2x^3 + 5x -5x^2 + 21 = 9x + x^3 + 1", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = 5 or x = 2 or x = -2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_004_x_2x_2_5_5x_21_9x_x_3_1(self, qalc_runner):
        """Test: x*(2x^2 + 5 -5x) + 21 = 9x + x^3 +1"""
        result = qalc_runner.evaluate("x*(2x^2 + 5 -5x) + 21 = 9x + x^3 +1", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = 5 or x = 2 or x = -2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_005_coeff_3x_4_0(self, qalc_runner):
        """Test: coeff(3x + 4, 0)"""
        result = qalc_runner.evaluate("coeff(3x + 4, 0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_006_coeff_3y_4_1(self, qalc_runner):
        """Test: coeff(3y + 4, 1)"""
        result = qalc_runner.evaluate("coeff(3y + 4, 1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_007_coeff_3a_4_2(self, qalc_runner):
        """Test: coeff(3a + 4, 2)"""
        result = qalc_runner.evaluate("coeff(3a + 4, 2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_008_coeff_4x_2x_2_5_5x_3(self, qalc_runner):
        """Test: coeff(4x*(2x^2 + 5 -5x), 3)"""
        result = qalc_runner.evaluate("coeff(4x*(2x^2 + 5 -5x), 3)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "8"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_009_coeff_x_3_7x_2_4x_5x_2_2(self, qalc_runner):
        """Test: coeff(x^3-7x^2-4x-5x^2, 2)"""
        result = qalc_runner.evaluate("coeff(x^3-7x^2-4x-5x^2, 2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-12"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_010_coeff_1_x_3_4x_5x_2_1_0(self, qalc_runner):
        """Test: coeff(1+x^3-4x-5x^2-1, 0)"""
        result = qalc_runner.evaluate("coeff(1+x^3-4x-5x^2-1, 0)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_011_coeff_3x_4_1_x(self, qalc_runner):
        """Test: coeff(3x + 4, 1, x)"""
        result = qalc_runner.evaluate("coeff(3x + 4, 1, x)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_012_coeff_3x_4_1_y(self, qalc_runner):
        """Test: coeff(3x + 4, 1, y)"""
        result = qalc_runner.evaluate("coeff(3x + 4, 1, y)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_013_coeff_3x_2y_4_1_y(self, qalc_runner):
        """Test: coeff(3x + 2y + 4, 1, y)"""
        result = qalc_runner.evaluate("coeff(3x + 2y + 4, 1, y)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_014_pcontent_3x_6(self, qalc_runner):
        """Test: pcontent(3x + 6)"""
        result = qalc_runner.evaluate("pcontent(3x + 6)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_015_pcontent_2x_3_4x_2_6x_8x_2(self, qalc_runner):
        """Test: pcontent(2x^3-4x^2-6x-8x^2)"""
        result = qalc_runner.evaluate("pcontent(2x^3-4x^2-6x-8x^2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_016_pcontent_2y_3_3y_2_6y_8y_2(self, qalc_runner):
        """Test: pcontent(2y^3-3y^2-6y-8y^2)"""
        result = qalc_runner.evaluate("pcontent(2y^3-3y^2-6y-8y^2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_017_pcontent_2x_3_3x_2_6x_8x_2_y(self, qalc_runner):
        """Test: pcontent(2x^3-3x^2-6x-8x^2, y)"""
        result = qalc_runner.evaluate("pcontent(2x^3-3x^2-6x-8x^2, y)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2x^3 - 11x^2 - 6x"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_018_lcoeff_6_3x(self, qalc_runner):
        """Test: lcoeff(6+ 3x)"""
        result = qalc_runner.evaluate("lcoeff(6+ 3x)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_019_lcoeff_6_5x_2_3x_2(self, qalc_runner):
        """Test: lcoeff(6 -5x^2 + 3x^2)"""
        result = qalc_runner.evaluate("lcoeff(6 -5x^2 + 3x^2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_020_lcoeff_6_5x_2_3x_2_y(self, qalc_runner):
        """Test: lcoeff(6 -5x^2 + 3x^2, y)"""
        result = qalc_runner.evaluate("lcoeff(6 -5x^2 + 3x^2, y)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "6 - 2x^2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_021_lcoeff_6_5x_2_3x_2_2y_y(self, qalc_runner):
        """Test: lcoeff(6 -5x^2 + 3x^2 + 2y, y)"""
        result = qalc_runner.evaluate("lcoeff(6 -5x^2 + 3x^2 + 2y, y)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_022_ldegree_3x(self, qalc_runner):
        """Test: ldegree(3x)"""
        result = qalc_runner.evaluate("ldegree(3x)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_023_ldegree_6_5x_2_6(self, qalc_runner):
        """Test: ldegree(6 -5x^2 - 6)"""
        result = qalc_runner.evaluate("ldegree(6 -5x^2 - 6)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_024_ldegree_5x_2_y(self, qalc_runner):
        """Test: ldegree(-5x^2, y)"""
        result = qalc_runner.evaluate("ldegree(-5x^2, y)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_025_ldegree_3yx_2_2y_y(self, qalc_runner):
        """Test: ldegree(3yx^2 + 2y, y)"""
        result = qalc_runner.evaluate("ldegree(3yx^2 + 2y, y)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_026_degree_3x_6(self, qalc_runner):
        """Test: degree(3x + 6)"""
        result = qalc_runner.evaluate("degree(3x + 6)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_027_degree_2x_3_4x_2_6x_8x_2(self, qalc_runner):
        """Test: degree(2x^3-4x^2-6x-8x^2)"""
        result = qalc_runner.evaluate("degree(2x^3-4x^2-6x-8x^2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_028_degree_2x_3_3x_2_6x_2x_3(self, qalc_runner):
        """Test: degree(2x^3-3x^2-6x-2x^3)"""
        result = qalc_runner.evaluate("degree(2x^3-3x^2-6x-2x^3)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_029_degree_2x_3_3x_2_6x_2x_3_y(self, qalc_runner):
        """Test: degree(2x^3-3x^2-6x-2x^3, y)"""
        result = qalc_runner.evaluate("degree(2x^3-3x^2-6x-2x^3, y)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_030_primpart_3x_6(self, qalc_runner):
        """Test: primpart(3x + 6)"""
        result = qalc_runner.evaluate("primpart(3x + 6)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x + 2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_031_primpart_12x_3_30x_20(self, qalc_runner):
        """Test: primpart(-12x^3 + 30x - 20)"""
        result = qalc_runner.evaluate("primpart(-12x^3 + 30x - 20)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "6x^3 - 15x + 10"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_032_primpart_2xy_8y_16_y(self, qalc_runner):
        """Test: primpart(2xy + 8y + 16, y)"""
        result = qalc_runner.evaluate("primpart(2xy + 8y + 16, y)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "(xy) / 2 + 2y + 4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_033_tcoeff_6_3x(self, qalc_runner):
        """Test: tcoeff(6+ 3x)"""
        result = qalc_runner.evaluate("tcoeff(6+ 3x)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "6"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_034_tcoeff_5x_2_3x_x(self, qalc_runner):
        """Test: tcoeff(-5x^2 + 3x - x)"""
        result = qalc_runner.evaluate("tcoeff(-5x^2 + 3x - x)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_035_tcoeff_6x_5x_2_3x_2_y(self, qalc_runner):
        """Test: tcoeff(6x -5x^2 + 3x^2, y)"""
        result = qalc_runner.evaluate("tcoeff(6x -5x^2 + 3x^2, y)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "6x - 2x^2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_036_tcoeff_6_5x_2_3x_2_2y_y(self, qalc_runner):
        """Test: tcoeff(6 -5x^2 + 3x^2 + 2y, y)"""
        result = qalc_runner.evaluate("tcoeff(6 -5x^2 + 3x^2 + 2y, y)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "6 - 2x^2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_037_punit_3x(self, qalc_runner):
        """Test: punit(-3x)"""
        result = qalc_runner.evaluate("punit(-3x)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_038_punit_1_3x(self, qalc_runner):
        """Test: punit(1-3x)"""
        result = qalc_runner.evaluate("punit(1-3x)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_polynomial_039_punit_3x_1(self, qalc_runner):
        """Test: punit(3x-1)"""
        result = qalc_runner.evaluate("punit(3x-1)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"


class TestSolver:
    """Tests from solver.batch - 21 tests."""

    def test_solver_000_5_x_3(self, qalc_runner):
        """Test: 5^x = 3"""
        result = qalc_runner.evaluate("5^x = 3", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = ln(3) / ln(5)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_001_x_3_x_2_x_5(self, qalc_runner):
        """Test: x^3 + x^2 + x = 5"""
        result = qalc_runner.evaluate("x^3 + x^2 + x = 5", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = 2 / (3 * cbrt(3 * sqrt(561) - 71)) - 1/3 - cbrt(3 * sqrt(561) - 71) / 3"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_002_x_4_20x_3_150x_2_500x_625_0(self, qalc_runner):
        """Test: x^4 + 20x^3 + 150x^2 + 500x + 625 = 0"""
        result = qalc_runner.evaluate("x^4 + 20x^3 + 150x^2 + 500x + 625 = 0", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = -5"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_003_x_1_3_x_2_3_3(self, qalc_runner):
        """Test: x^(1/3) + x^(2/3) = 3"""
        result = qalc_runner.evaluate("x^(1/3) + x^(2/3) = 3", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = 2 * sqrt(13) - 5"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_004_ln_x_x_3(self, qalc_runner):
        """Test: ln(x) + x = 3"""
        result = qalc_runner.evaluate("ln(x) + x = 3", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = lambertw(e^3)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_005_2_3x_4x_5(self, qalc_runner):
        """Test: 2^(3x) + 4x = 5"""
        result = qalc_runner.evaluate("2^(3x) + 4x = 5", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = 5/4 - lambertw(6 * 8^(1/4) * ln(2)) / (3 * ln(2))"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_006_x_3x_2(self, qalc_runner):
        """Test: x^(-3x) = 2"""
        result = qalc_runner.evaluate("x^(-3x) = 2", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = e^lambertw(-ln(2) / 3) or x = e^lambertw(-ln(2) / 3, -1)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_007_1_3_sin_3x_1_3_0(self, qalc_runner):
        """Test: 1/3 * sin(3x) - 1/3 = 0"""
        result = qalc_runner.evaluate("1/3 * sin(3x) - 1/3 = 0", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = (2/3) * pi * n + pi / 6"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_008_2_3_sin_3x_1_3_0(self, qalc_runner):
        """Test: 2/3 * sin(3x) - 1/3 = 0"""
        result = qalc_runner.evaluate("2/3 * sin(3x) - 1/3 = 0", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = (2/3) * pi * n + (5/18) * pi or x = (2/3) * pi * n + pi / 18"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_009_sin_x_cos_x_1(self, qalc_runner):
        """Test: sin(x) + cos(x) = 1"""
        result = qalc_runner.evaluate("sin(x) + cos(x) = 1", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = 2 pi * n or x = 2 pi * n + pi / 2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_010_sin_x_1_cos_x(self, qalc_runner):
        """Test: sin(x) = 1 + cos(x)"""
        result = qalc_runner.evaluate("sin(x) = 1 + cos(x)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = 2 pi * n + pi or x = 2 pi * n + pi / 2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_011_sqrt_2_cos_3x_pi_6_1(self, qalc_runner):
        """Test: sqrt(2) * cos(3x + pi/6) = 1"""
        result = qalc_runner.evaluate("sqrt(2) * cos(3x + pi/6) = 1", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = (2/3) * pi * n + pi / 36 or x = (2/3) * pi * n - (5/36) * pi"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_012_2_sin_3x_4_1(self, qalc_runner):
        """Test: 2 * sin(3x/4) = 1"""
        result = qalc_runner.evaluate("2 * sin(3x/4) = 1", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = (8/3) * pi * n + (10/9) * pi or x = (8/3) * pi * n + (2/9) * pi"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_013_tan_x_4_pi_3_sqrt_3(self, qalc_runner):
        """Test: tan(x/4 + pi/3) = sqrt(3)"""
        result = qalc_runner.evaluate("tan(x/4 + pi/3) = sqrt(3)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = 4 pi * n"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_014_sqrt_3_sin_x_cos_x_sqrt_3(self, qalc_runner):
        """Test: sqrt(3) * sin(x) + cos(x) = sqrt(3)"""
        result = qalc_runner.evaluate("sqrt(3) * sin(x) + cos(x) = sqrt(3)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = 2 pi * n + pi / 2 or x = 2 pi * n + pi / 6"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_015_sin_x_2_sin_x_3(self, qalc_runner):
        """Test: sin(x)^2 = sin(x)^3"""
        result = qalc_runner.evaluate("sin(x)^2 = sin(x)^3", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = pi * n or x = 2 pi * n + pi / 2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_016_sin_x_sin_x_2(self, qalc_runner):
        """Test: sin(x) = sin(x/2)"""
        result = qalc_runner.evaluate("sin(x) = sin(x/2)", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = 2 pi * n or x = 4 pi * n + (2/3) * pi or x = 4 pi * n - (2/3) * pi"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_017_sin_4x_cos_2x_0(self, qalc_runner):
        """Test: sin(4x) + cos(2x) = 0"""
        result = qalc_runner.evaluate("sin(4x) + cos(2x) = 0", settings=['approximation exact', 'fr 2'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "x = pi * n + (7/12) * pi or x = pi * n - pi / 12 or x = (pi * n) / 2 - pi / 4"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_018_newtonsolve_Ei_x_3_1(self, qalc_runner):
        """Test: newtonsolve(Ei(x) = 3, 1)"""
        result = qalc_runner.evaluate("newtonsolve(Ei(x) = 3, 1)", settings=['approximation exact', 'fr 2', 'approximation try exact'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1.397510842"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_019_secantsolve_Ei_x_3_1_4(self, qalc_runner):
        """Test: secantsolve(Ei(x) = 3, 1, 4)"""
        result = qalc_runner.evaluate("secantsolve(Ei(x) = 3, 1, 4)", settings=['approximation exact', 'fr 2', 'approximation try exact'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1.397510842"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_solver_020_newtonsolve_Ei_x_3i_1(self, qalc_runner):
        """Test: newtonsolve(Ei(x) = 3i, 1)"""
        result = qalc_runner.evaluate("newtonsolve(Ei(x) = 3i, 1)", settings=['approximation exact', 'fr 2', 'approximation try exact'])
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "-1.160849461 + 1.034283360i"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"


class TestStats:
    """Tests from stats.batch - 13 tests."""

    def test_stats_000_mean_5_6_4_2_3_7(self, qalc_runner):
        """Test: mean(5; 6; 4; 2; 3; 7)"""
        result = qalc_runner.evaluate("mean(5; 6; 4; 2; 3; 7)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "4.5"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_stats_001_stdev_5_6_4_2_3_7(self, qalc_runner):
        """Test: stdev(5; 6; 4; 2; 3; 7)"""
        result = qalc_runner.evaluate("stdev(5; 6; 4; 2; 3; 7)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1.870828693"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_stats_002_quartile_5_6_4_2_3_7_1_8(self, qalc_runner):
        """Test: quartile((5; 6; 4; 2; 3; 7); 1; 8)"""
        result = qalc_runner.evaluate("quartile((5; 6; 4; 2; 3; 7); 1; 8)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2.916666667"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_stats_003_percentile_5_6_4_2_3_7_25_8(self, qalc_runner):
        """Test: percentile([5 6 4 2 3 7]; 25; 8)"""
        result = qalc_runner.evaluate("percentile([5 6 4 2 3 7]; 25; 8)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2.916666667"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_stats_004_normdist_7_5(self, qalc_runner):
        """Test: normdist(7; 5)"""
        result = qalc_runner.evaluate("normdist(7; 5)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.05399096651"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_stats_005_quadraticfit_5_3_4_5_6_7_13_24(self, qalc_runner):
        """Test: quadraticfit([5 3 4 5 6 7 13 24])"""
        result = qalc_runner.evaluate("quadraticfit([5 3 4 5 6 7 13 24])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.7797619048x^2 - 4.720238095x + 9.732142857"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_stats_006_cubicfit_5_3_4_5_6_7_13_24(self, qalc_runner):
        """Test: cubicfit([5 3 4 5 6 7 13 24])"""
        result = qalc_runner.evaluate("cubicfit([5 3 4 5 6 7 13 24])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.1489898990x^3 - 1.231601732x^2 + 2.952741703x + 2.357142857"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_stats_007_fdist_5_2_3_0(self, qalc_runner):
        """Test: fdist(5, 2, 3, 0)"""
        result = qalc_runner.evaluate("fdist(5, 2, 3, 0)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.02558260445"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_stats_008_fdist_5_2_3_1(self, qalc_runner):
        """Test: fdist(5, 2, 3, 1)"""
        result = qalc_runner.evaluate("fdist(5, 2, 3, 1)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.8891420474"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_stats_009_normdistinv_0_2_5_2(self, qalc_runner):
        """Test: normdistinv(0.2, 5, 2)"""
        result = qalc_runner.evaluate("normdistinv(0.2, 5, 2)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "3.316757533"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_stats_010_chisqdistinv_0_9_3(self, qalc_runner):
        """Test: chisqdistinv(0.9, 3)"""
        result = qalc_runner.evaluate("chisqdistinv(0.9, 3)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "6.251388631"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_stats_011_mode_1_3_7_5_1_1_1_3(self, qalc_runner):
        """Test: mode([1 3 7 5 1 1 1 3])"""
        result = qalc_runner.evaluate("mode([1 3 7 5 1 1 1 3])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "1"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_stats_012_median_1_3_7_5_1_1_1_3(self, qalc_runner):
        """Test: median([1 3 7 5 1 1 1 3])"""
        result = qalc_runner.evaluate("median([1 3 7 5 1 1 1 3])")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"


class TestUnits:
    """Tests from units.batch - 13 tests."""

    def test_units_000_5_dm3_to_L(self, qalc_runner):
        """Test: 5 dm3 to L"""
        result = qalc_runner.evaluate("5 dm3 to L")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "5 L"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_units_001_25_dm_3_to_L(self, qalc_runner):
        """Test: 25 dm^3 to L"""
        result = qalc_runner.evaluate("25 dm^3 to L")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "25 L"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_units_002_20_miles_2h_to_km_h(self, qalc_runner):
        """Test: 20 miles / 2h to km/h"""
        result = qalc_runner.evaluate("20 miles / 2h to km/h")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "16.09344 km/h"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_units_003_1_74_to_ft(self, qalc_runner):
        """Test: 1.74 to ft"""
        result = qalc_runner.evaluate("1.74 to ft")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "5 ft + 8.503937008 in"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_units_004_1_74_m_to_ft(self, qalc_runner):
        """Test: 1.74 m to ft"""
        result = qalc_runner.evaluate("1.74 m to ft")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "5 ft + 8.503937008 in"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_units_005_1_74_m_to_ft(self, qalc_runner):
        """Test: 1.74 m to -ft"""
        result = qalc_runner.evaluate("1.74 m to -ft")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "5.708661417 ft"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_units_006_100_lbf_60_mph_to_hp(self, qalc_runner):
        """Test: 100 lbf * 60 mph to hp"""
        result = qalc_runner.evaluate("100 lbf * 60 mph to hp")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "15.99999752 hp"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_units_007_50_2_A(self, qalc_runner):
        """Test: 50 Ω * 2 A"""
        result = qalc_runner.evaluate("50 Ω * 2 A")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "100 V"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_units_008_50_2_A_to_base(self, qalc_runner):
        """Test: 50 Ω * 2 A to base"""
        result = qalc_runner.evaluate("50 Ω * 2 A to base")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "100 kg*m^2/(A*s^3)"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_units_009_10_N_5_Pa(self, qalc_runner):
        """Test: 10 N / 5 Pa"""
        result = qalc_runner.evaluate("10 N / 5 Pa")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2 m^2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_units_010_10_N_5_Pa(self, qalc_runner):
        """Test: (10 N)/(5 Pa)"""
        result = qalc_runner.evaluate("(10 N)/(5 Pa)")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "2 m^2"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_units_011_5_m_s_to_s_m(self, qalc_runner):
        """Test: 5 m/s to s/m"""
        result = qalc_runner.evaluate("5 m/s to s/m")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "0.2 s/m"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"

    def test_units_012_500_megabit_s_2_h_to_b_byte(self, qalc_runner):
        """Test: 500 megabit/s * 2 h to b?byte"""
        result = qalc_runner.evaluate("500 megabit/s * 2 h to b?byte")
        assert result.returncode == 0, f"qalc failed: {result.stderr}"
        actual = result.stdout.strip()
        expected = "419.0951586 GiB"
        assert actual == expected, f"Expected {expected!r}, got {actual!r}"



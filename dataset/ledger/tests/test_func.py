"""
Auto-generated merged tests from ledger test suite.
Category: Expression function tests (abs, ceiling, format, etc.)
Test count: 89
"""


def test_baseline_func_abs_0_f2f6e1(ledger_runner):
    """
    Source: func-abs.test
    Command: eval "abs(100.75)"
    """
    journal = """2012-01-01 Test abs function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"abs(100.75)\"",
        journal=journal,
    )

    expected_stdout = """100.75"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_abs_1_7ade98(ledger_runner):
    """
    Source: func-abs.test
    Command: eval "abs(-25.3)"
    """
    journal = """2012-01-01 Test abs function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"abs(-25.3)\"",
        journal=journal,
    )

    expected_stdout = """25.3"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_abs_2_8f18ad(ledger_runner):
    """
    Source: func-abs.test
    Command: reg --display-amount "abs()"
    """
    journal = """2012-01-01 Test abs function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="reg --display-amount \"abs()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_account_0_933fbb(ledger_runner):
    """
    Source: func-account.test
    Command: reg --total "account"
    """
    journal = """; Tests for the account variable
; Returns the account associated with a posting

2012-01-01 Test account
    Assets:Bank:Checking              $100.00
    Equity:Opening

; Positive test: display account in total column"""

    result = ledger_runner(
        command="reg --total \"account\"",
        journal=journal,
    )

    expected_stdout = """12-Jan-01 Test account          Assets:Bank:Checking        $100.00 Assets:Bank:Checking
                                Equity:Opening             $-100.00 Equity:Opening"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_ceiling_0_2fa543(ledger_runner):
    """
    Source: func-ceiling.test
    Command: eval "ceiling(100.75)"
    """
    journal = """2012-01-01 Test ceiling function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"ceiling(100.75)\"",
        journal=journal,
    )

    expected_stdout = """101"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_ceiling_1_b9b1ff(ledger_runner):
    """
    Source: func-ceiling.test
    Command: eval "ceiling(-25.3)"
    """
    journal = """2012-01-01 Test ceiling function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"ceiling(-25.3)\"",
        journal=journal,
    )

    expected_stdout = """-25"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_ceiling_2_271302(ledger_runner):
    """
    Source: func-ceiling.test
    Command: reg --display-amount "ceiling()"
    """
    journal = """2012-01-01 Test ceiling function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="reg --display-amount \"ceiling()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_clear_commodity_0_0d96f6(ledger_runner):
    """
    Source: func-clear_commodity.test
    Command: eval 'clear_commodity($100)'
    """
    journal = """; Tests for the clear_commodity() function
; Removes the commodity from an amount, returning just the numeric quantity

2012-01-01 Test clear_commodity function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: remove commodity from dollar amount"""

    result = ledger_runner(
        command="eval 'clear_commodity($100)'",
        journal=journal,
    )

    expected_stdout = """100"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_clear_commodity_1_20f4e1(ledger_runner):
    """
    Source: func-clear_commodity.test
    Command: eval 'clear_commodity(50 EUR)'
    """
    journal = """; Tests for the clear_commodity() function
; Removes the commodity from an amount, returning just the numeric quantity

2012-01-01 Test clear_commodity function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: remove commodity from dollar amount"""

    result = ledger_runner(
        command="eval 'clear_commodity(50 EUR)'",
        journal=journal,
    )

    expected_stdout = """50"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_clear_commodity_2_8db060(ledger_runner):
    """
    Source: func-clear_commodity.test
    Command: eval 'clear_commodity($123.45)'
    """
    journal = """; Tests for the clear_commodity() function
; Removes the commodity from an amount, returning just the numeric quantity

2012-01-01 Test clear_commodity function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: remove commodity from dollar amount"""

    result = ledger_runner(
        command="eval 'clear_commodity($123.45)'",
        journal=journal,
    )

    expected_stdout = """123.45"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_commodity_0_b38ac4(ledger_runner):
    """
    Source: func-commodity.test
    Command: eval 'commodity($100)'
    """
    journal = """; Tests for the commodity() function
; Extracts the commodity symbol from an amount

2012-01-01 Test commodity function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: extract dollar commodity"""

    result = ledger_runner(
        command="eval 'commodity($100)'",
        journal=journal,
    )

    expected_stdout = """$"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_commodity_1_c2faa5(ledger_runner):
    """
    Source: func-commodity.test
    Command: eval 'commodity(50 EUR)'
    """
    journal = """; Tests for the commodity() function
; Extracts the commodity symbol from an amount

2012-01-01 Test commodity function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: extract dollar commodity"""

    result = ledger_runner(
        command="eval 'commodity(50 EUR)'",
        journal=journal,
    )

    expected_stdout = """EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_d_0_7e6a0d(ledger_runner):
    """
    Source: func-d.test
    Command: eval --now=2025/08/22 "d()"
    """
    journal = """2012-01-01 Test d function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval --now=2025/08/22 \"d()\"",
        journal=journal,
    )

    expected_stdout = """2025/08/22 00:00:00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_date_0_ca54f3(ledger_runner):
    """
    Source: func-date.test
    Command: eval --now=2025/08/22 "date()"
    """
    journal = """2012-01-01 Test date function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval --now=2025/08/22 \"date()\"",
        journal=journal,
    )

    expected_stdout = """2025/08/22"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_false_0_d4d0bb(ledger_runner):
    """
    Source: func-false.test
    Command: eval "false"
    """
    journal = """2012-01-01 Test func-false function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"false\"",
        journal=journal,
    )

    expected_stdout = """0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_false_1_cf9388(ledger_runner):
    """
    Source: func-false.test
    Command: reg --display-amount "false()"
    """
    journal = """2012-01-01 Test func-false function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="reg --display-amount \"false()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_floor_0_34f6ea(ledger_runner):
    """
    Source: func-floor.test
    Command: eval "floor(100.75)"
    """
    journal = """2012-01-01 Test floor function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"floor(100.75)\"",
        journal=journal,
    )

    expected_stdout = """100"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_floor_1_d75655(ledger_runner):
    """
    Source: func-floor.test
    Command: eval "floor(-25.3)"
    """
    journal = """2012-01-01 Test floor function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"floor(-25.3)\"",
        journal=journal,
    )

    expected_stdout = """-26"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_floor_2_fe668b(ledger_runner):
    """
    Source: func-floor.test
    Command: reg --display-amount "floor()"
    """
    journal = """2012-01-01 Test floor function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="reg --display-amount \"floor()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_format_0_cace1a(ledger_runner):
    """
    Source: func-format.test
    Command: eval --now=2025/08/22 "format('Date: %(date)')"
    """
    journal = """2012-01-01 Test format function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval --now=2025/08/22 \"format('Date: %(date)')\"",
        journal=journal,
    )

    expected_stdout = """Date: 2025/08/22"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_format_1_854509(ledger_runner):
    """
    Source: func-format.test
    Command: reg --display-amount "format()"
    """
    journal = """2012-01-01 Test format function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="reg --display-amount \"format()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_format_date_0_12b51b(ledger_runner):
    """
    Source: func-format_date.test
    Command: eval --now=2024/06/15 "format_date(today, \"%Y/%m/%d\")"
    """
    journal = """; Tests for the format_date() function
; Formats a date using optional format string

2012-01-01 Test format_date function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: format date with custom format"""

    result = ledger_runner(
        command="eval --now=2024/06/15 \"format_date(today, \\\"%Y/%m/%d\\\")\"",
        journal=journal,
    )

    expected_stdout = """2024/06/15"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_format_date_1_607ddd(ledger_runner):
    """
    Source: func-format_date.test
    Command: eval --now=2024/06/15 "format_date(today, \"%Y-%m-%d\")"
    """
    journal = """; Tests for the format_date() function
; Formats a date using optional format string

2012-01-01 Test format_date function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: format date with custom format"""

    result = ledger_runner(
        command="eval --now=2024/06/15 \"format_date(today, \\\"%Y-%m-%d\\\")\"",
        journal=journal,
    )

    expected_stdout = """2024-06-15"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_format_date_2_31b17b(ledger_runner):
    """
    Source: func-format_date.test
    Command: eval "format_date()"
    """
    journal = """; Tests for the format_date() function
; Formats a date using optional format string

2012-01-01 Test format_date function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: format date with custom format"""

    result = ledger_runner(
        command="eval \"format_date()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_format_datetime_0_6bd312(ledger_runner):
    """
    Source: func-format_datetime.test
    Command: --now 2024/06/15 eval 'format_datetime(now, "%Y-%m-%d")'
    """
    journal = """; Tests for the format_datetime() function
; Formats a datetime value using a strftime format string

2012-01-01 Test format_datetime function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: format current time with ISO date format"""

    result = ledger_runner(
        command="--now 2024/06/15 eval 'format_datetime(now, \"%Y-%m-%d\")'",
        journal=journal,
    )

    expected_stdout = """2024-06-15"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_format_datetime_1_cc77bb(ledger_runner):
    """
    Source: func-format_datetime.test
    Command: --now 2024/06/15 eval 'format_datetime(now, "%d/%m/%Y")'
    """
    journal = """; Tests for the format_datetime() function
; Formats a datetime value using a strftime format string

2012-01-01 Test format_datetime function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: format current time with ISO date format"""

    result = ledger_runner(
        command="--now 2024/06/15 eval 'format_datetime(now, \"%d/%m/%Y\")'",
        journal=journal,
    )

    expected_stdout = """15/06/2024"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_has_meta_0_afc0ec(ledger_runner):
    """
    Source: func-has_meta.test
    Command: reg --limit "has_meta(/Category/)"
    """
    journal = """; Tests for the has_meta() function
; Returns true if a posting has metadata matching the given pattern

2012-01-01 Test has_meta
    ; Category: Food
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: find posting with Category metadata"""

    result = ledger_runner(
        command="reg --limit \"has_meta(/Category/)\"",
        journal=journal,
    )

    expected_stdout = """12-Jan-01 Test has_meta         Assets:Test                 $100.00      $100.00
                                Equity:Opening             $-100.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_has_tag_0_52f433(ledger_runner):
    """
    Source: func-has_tag.test
    Command: reg --limit "has_tag(/Note/)"
    """
    journal = """; Tests for the has_tag() function
; Returns true if a posting has a tag matching the given pattern

2012-01-01 Test has_tag
    ; Note: this is a note
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: find posting with Note tag"""

    result = ledger_runner(
        command="reg --limit \"has_tag(/Note/)\"",
        journal=journal,
    )

    expected_stdout = """12-Jan-01 Test has_tag          Assets:Test                 $100.00      $100.00
                                Equity:Opening             $-100.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_int_0_41ccb6(ledger_runner):
    """
    Source: func-int.test
    Command: eval "int(100)"
    """
    journal = """2012-01-01 Test int function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"int(100)\"",
        journal=journal,
    )

    expected_stdout = """100"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_int_1_fc6231(ledger_runner):
    """
    Source: func-int.test
    Command: eval "int(-50.75)"
    """
    journal = """2012-01-01 Test int function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"int(-50.75)\"",
        journal=journal,
    )

    expected_stdout = """-51"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_int_2_df72df(ledger_runner):
    """
    Source: func-int.test
    Command: reg --display-amount "int()"
    """
    journal = """2012-01-01 Test int function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="reg --display-amount \"int()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_join_0_ddde6a(ledger_runner):
    """
    Source: func-join.test
    Command: eval "join('foo\nbar')"
    """
    journal = """2012-01-01 Test join function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"join('foo\\nbar')\"",
        journal=journal,
    )

    expected_stdout = """foo\\nbar"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_join_1_78dc93(ledger_runner):
    """
    Source: func-join.test
    Command: eval "'foo\nbar'"
    """
    journal = """2012-01-01 Test join function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"'foo\\nbar'\"",
        journal=journal,
    )

    expected_stdout = """foo
bar"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_join_2_bc79a9(ledger_runner):
    """
    Source: func-join.test
    Command: reg --display-amount "join()"
    """
    journal = """2012-01-01 Test join function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="reg --display-amount \"join()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_max_0_9fcbf7(ledger_runner):
    """
    Source: func-max.test
    Command: eval "max(100, 200)"
    """
    journal = """2012-01-01 Test max function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"max(100, 200)\"",
        journal=journal,
    )

    expected_stdout = """200"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_max_1_1b1db0(ledger_runner):
    """
    Source: func-max.test
    Command: eval "max(-50, 75)"
    """
    journal = """2012-01-01 Test max function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"max(-50, 75)\"",
        journal=journal,
    )

    expected_stdout = """75"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_max_2_46ef51(ledger_runner):
    """
    Source: func-max.test
    Command: reg --display-amount "max()"
    """
    journal = """2012-01-01 Test max function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="reg --display-amount \"max()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_min_0_14634b(ledger_runner):
    """
    Source: func-min.test
    Command: eval "min(100, 200)"
    """
    journal = """2012-01-01 Test min function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"min(100, 200)\"",
        journal=journal,
    )

    expected_stdout = """100"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_min_1_d3b7cb(ledger_runner):
    """
    Source: func-min.test
    Command: eval "min(-50, 75)"
    """
    journal = """2012-01-01 Test min function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"min(-50, 75)\"",
        journal=journal,
    )

    expected_stdout = """-50"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_min_2_5b4efc(ledger_runner):
    """
    Source: func-min.test
    Command: reg --display-amount "min()"
    """
    journal = """2012-01-01 Test min function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="reg --display-amount \"min()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_now_0_e2b74a(ledger_runner):
    """
    Source: func-now.test
    Command: eval --now=2025/08/22 "now()"
    """
    journal = """2012-01-01 Test now function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval --now=2025/08/22 \"now()\"",
        journal=journal,
    )

    expected_stdout = """2025/08/22 00:00:00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_options_0_110629(ledger_runner):
    """
    Source: func-options.test
    Command: eval "options()"
    """
    journal = """2012-01-01 Test options function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"options()\"",
        journal=journal,
    )

    expected_stdout = """<#SCOPE>"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_percent_0_476e32(ledger_runner):
    """
    Source: func-percent.test
    Command: eval "percent(50, 100)"
    """
    journal = """; Tests for the percent() function
; Calculates percentage: percent(amount, total) = (amount/total) * 100%

2012-01-01 Test percent function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: 50 out of 100 = 50%"""

    result = ledger_runner(
        command="eval \"percent(50, 100)\"",
        journal=journal,
    )

    expected_stdout = """50.00%"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_percent_1_f34219(ledger_runner):
    """
    Source: func-percent.test
    Command: eval "percent(25, 100)"
    """
    journal = """; Tests for the percent() function
; Calculates percentage: percent(amount, total) = (amount/total) * 100%

2012-01-01 Test percent function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: 50 out of 100 = 50%"""

    result = ledger_runner(
        command="eval \"percent(25, 100)\"",
        journal=journal,
    )

    expected_stdout = """25.00%"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_percent_2_f1c9f8(ledger_runner):
    """
    Source: func-percent.test
    Command: eval "percent(1, 4)"
    """
    journal = """; Tests for the percent() function
; Calculates percentage: percent(amount, total) = (amount/total) * 100%

2012-01-01 Test percent function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: 50 out of 100 = 50%"""

    result = ledger_runner(
        command="eval \"percent(1, 4)\"",
        journal=journal,
    )

    expected_stdout = """25.00%"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_print_0_ed149e(ledger_runner):
    """
    Source: func-print.test
    Command: eval "print(\"Hello\")"
    """
    journal = """2012-01-01 Test print function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"print(\\\"Hello\\\")\"",
        journal=journal,
    )

    expected_stdout = """Hello
1"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_quantity_0_69416a(ledger_runner):
    """
    Source: func-quantity.test
    Command: eval 'quantity($100)'
    """
    journal = """; Tests for the quantity() function
; Extracts the numeric portion from an amount, stripping the commodity

2012-01-01 Test quantity function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: extract quantity from dollar amount"""

    result = ledger_runner(
        command="eval 'quantity($100)'",
        journal=journal,
    )

    expected_stdout = """100"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_quantity_1_3b4eab(ledger_runner):
    """
    Source: func-quantity.test
    Command: eval 'quantity(50 EUR)'
    """
    journal = """; Tests for the quantity() function
; Extracts the numeric portion from an amount, stripping the commodity

2012-01-01 Test quantity function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: extract quantity from dollar amount"""

    result = ledger_runner(
        command="eval 'quantity(50 EUR)'",
        journal=journal,
    )

    expected_stdout = """50"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_quantity_2_f06b0d(ledger_runner):
    """
    Source: func-quantity.test
    Command: eval 'quantity($123.45)'
    """
    journal = """; Tests for the quantity() function
; Extracts the numeric portion from an amount, stripping the commodity

2012-01-01 Test quantity function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: extract quantity from dollar amount"""

    result = ledger_runner(
        command="eval 'quantity($123.45)'",
        journal=journal,
    )

    expected_stdout = """123.45"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_quoted_0_da1571(ledger_runner):
    """
    Source: func-quoted.test
    Command: eval "quoted('hello')"
    """
    journal = """2012-01-01 Test quoted function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"quoted('hello')\"",
        journal=journal,
    )

    expected_stdout = """\"hello\""""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_quoted_1_a20e1a(ledger_runner):
    """
    Source: func-quoted.test
    Command: eval "quoted('test')"
    """
    journal = """2012-01-01 Test quoted function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"quoted('test')\"",
        journal=journal,
    )

    expected_stdout = """\"test\""""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_quoted_2_c499e5(ledger_runner):
    """
    Source: func-quoted.test
    Command: reg --display-amount "quoted()"
    """
    journal = """2012-01-01 Test quoted function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="reg --display-amount \"quoted()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_quoted_rfc_0_c4c944(ledger_runner):
    """
    Source: func-quoted_rfc.test
    Command: eval "quoted_rfc('hello')"
    """
    journal = """2012-01-01 Test quoted_rfc function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"quoted_rfc('hello')\"",
        journal=journal,
    )

    expected_stdout = """\"hello\""""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_quoted_rfc_1_c31364(ledger_runner):
    """
    Source: func-quoted_rfc.test
    Command: eval "quoted_rfc('test')"
    """
    journal = """2012-01-01 Test quoted_rfc function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"quoted_rfc('test')\"",
        journal=journal,
    )

    expected_stdout = """\"test\""""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_quoted_rfc_2_61896f(ledger_runner):
    """
    Source: func-quoted_rfc.test
    Command: reg --display-amount "quoted_rfc()"
    """
    journal = """2012-01-01 Test quoted_rfc function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="reg --display-amount \"quoted_rfc()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_roundto_0_47037f(ledger_runner):
    """
    Source: func-roundto.test
    Command: eval "roundto(123.456, 2)"
    """
    journal = """2012-01-01 Test roundto function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"roundto(123.456, 2)\"",
        journal=journal,
    )

    expected_stdout = """123.46"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_roundto_1_c11f97(ledger_runner):
    """
    Source: func-roundto.test
    Command: eval "roundto(100.99, 0)"
    """
    journal = """2012-01-01 Test roundto function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"roundto(100.99, 0)\"",
        journal=journal,
    )

    expected_stdout = """101"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_roundto_2_219960(ledger_runner):
    """
    Source: func-roundto.test
    Command: reg --display-amount "roundto()"
    """
    journal = """2012-01-01 Test roundto function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="reg --display-amount \"roundto()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_boolean_0_9b443e(ledger_runner):
    """
    Source: func-to_boolean.test
    Command: eval "to_boolean(1)"
    """
    journal = """2012-01-01 Test to_boolean function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"to_boolean(1)\"",
        journal=journal,
    )

    expected_stdout = """1"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_boolean_1_913abf(ledger_runner):
    """
    Source: func-to_boolean.test
    Command: eval "to_boolean(0)"
    """
    journal = """2012-01-01 Test to_boolean function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"to_boolean(0)\"",
        journal=journal,
    )

    expected_stdout = """0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_boolean_2_1692fc(ledger_runner):
    """
    Source: func-to_boolean.test
    Command: eval "to_boolean(100)"
    """
    journal = """2012-01-01 Test to_boolean function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"to_boolean(100)\"",
        journal=journal,
    )

    expected_stdout = """1"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_boolean_3_f29c54(ledger_runner):
    """
    Source: func-to_boolean.test
    Command: reg --display-amount "to_boolean()"
    """
    journal = """2012-01-01 Test to_boolean function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="reg --display-amount \"to_boolean()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_date_0_f3174d(ledger_runner):
    """
    Source: func-to_date.test
    Command: eval "to_date('2023-01-01')"
    """
    journal = """2012-01-01 Test to_date function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"to_date('2023-01-01')\"",
        journal=journal,
    )

    expected_stdout = """2023/01/01"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_date_1_463d27(ledger_runner):
    """
    Source: func-to_date.test
    Command: eval "to_date('2023/12/31')"
    """
    journal = """2012-01-01 Test to_date function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"to_date('2023/12/31')\"",
        journal=journal,
    )

    expected_stdout = """2023/12/31"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_date_2_c52b85(ledger_runner):
    """
    Source: func-to_date.test
    Command: reg --display-amount "to_date()"
    """
    journal = """2012-01-01 Test to_date function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="reg --display-amount \"to_date()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_datetime_0_09435a(ledger_runner):
    """
    Source: func-to_datetime.test
    Command: eval --now=2024/06/15 "to_datetime(now)"
    """
    journal = """; Tests for the to_datetime() function
; Converts a value to a datetime type

2012-01-01 Test to_datetime function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: convert from now"""

    result = ledger_runner(
        command="eval --now=2024/06/15 \"to_datetime(now)\"",
        journal=journal,
    )

    expected_stdout = """2024/06/15 00:00:00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_datetime_1_10c3ee(ledger_runner):
    """
    Source: func-to_datetime.test
    Command: eval "to_datetime()"
    """
    journal = """; Tests for the to_datetime() function
; Converts a value to a datetime type

2012-01-01 Test to_datetime function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: convert from now"""

    result = ledger_runner(
        command="eval \"to_datetime()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_int_0_693b0e(ledger_runner):
    """
    Source: func-to_int.test
    Command: eval "to_int(42)"
    """
    journal = """; Tests for the to_int() function
; Converts a value to an integer (rounds to nearest)

2012-01-01 Test to_int function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: convert number to int"""

    result = ledger_runner(
        command="eval \"to_int(42)\"",
        journal=journal,
    )

    expected_stdout = """42"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_int_1_60ee26(ledger_runner):
    """
    Source: func-to_int.test
    Command: eval "to_int(42.7)"
    """
    journal = """; Tests for the to_int() function
; Converts a value to an integer (rounds to nearest)

2012-01-01 Test to_int function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: convert number to int"""

    result = ledger_runner(
        command="eval \"to_int(42.7)\"",
        journal=journal,
    )

    expected_stdout = """43"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_int_2_e6f881(ledger_runner):
    """
    Source: func-to_int.test
    Command: eval "to_int(42.3)"
    """
    journal = """; Tests for the to_int() function
; Converts a value to an integer (rounds to nearest)

2012-01-01 Test to_int function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: convert number to int"""

    result = ledger_runner(
        command="eval \"to_int(42.3)\"",
        journal=journal,
    )

    expected_stdout = """42"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_int_3_97026e(ledger_runner):
    """
    Source: func-to_int.test
    Command: eval "to_int(-42.7)"
    """
    journal = """; Tests for the to_int() function
; Converts a value to an integer (rounds to nearest)

2012-01-01 Test to_int function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: convert number to int"""

    result = ledger_runner(
        command="eval \"to_int(-42.7)\"",
        journal=journal,
    )

    expected_stdout = """-43"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_int_4_dbf54c(ledger_runner):
    """
    Source: func-to_int.test
    Command: eval "to_int()"
    """
    journal = """; Tests for the to_int() function
; Converts a value to an integer (rounds to nearest)

2012-01-01 Test to_int function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: convert number to int"""

    result = ledger_runner(
        command="eval \"to_int()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_mask_0_c807ec(ledger_runner):
    """
    Source: func-to_mask.test
    Command: eval "to_mask(\"Assets\")"
    """
    journal = """; Tests for the to_mask() function
; Converts a string to a regex mask for pattern matching

2012-01-01 Test to_mask function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: create mask from string"""

    result = ledger_runner(
        command="eval \"to_mask(\\\"Assets\\\")\"",
        journal=journal,
    )

    expected_stdout = """/Assets/"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_mask_1_155287(ledger_runner):
    """
    Source: func-to_mask.test
    Command: eval "to_mask()"
    """
    journal = """; Tests for the to_mask() function
; Converts a string to a regex mask for pattern matching

2012-01-01 Test to_mask function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: create mask from string"""

    result = ledger_runner(
        command="eval \"to_mask()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_sequence_0_b17144(ledger_runner):
    """
    Source: func-to_sequence.test
    Command: eval "to_sequence(100)"
    """
    journal = """2012-01-01 Test to_sequence function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"to_sequence(100)\"",
        journal=journal,
    )

    expected_stdout = """(100)"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_sequence_1_a9d4f6(ledger_runner):
    """
    Source: func-to_sequence.test
    Command: eval "to_sequence(42)"
    """
    journal = """2012-01-01 Test to_sequence function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"to_sequence(42)\"",
        journal=journal,
    )

    expected_stdout = """(42)"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_sequence_2_b17144(ledger_runner):
    """
    Source: func-to_sequence.test
    Command: eval "to_sequence(100)"
    """
    journal = """2012-01-01 Test to_sequence function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"to_sequence(100)\"",
        journal=journal,
    )

    expected_stdout = """(100)"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_sequence_3_485b72(ledger_runner):
    """
    Source: func-to_sequence.test
    Command: reg --display-amount "to_sequence()"
    """
    journal = """2012-01-01 Test to_sequence function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="reg --display-amount \"to_sequence()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_string_0_ff8a42(ledger_runner):
    """
    Source: func-to_string.test
    Command: eval "to_string(\"hello\")"
    """
    journal = """; Tests for the to_string() function
; Converts a value to its string representation

2012-01-01 Test to_string function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: convert string (identity)"""

    result = ledger_runner(
        command="eval \"to_string(\\\"hello\\\")\"",
        journal=journal,
    )

    expected_stdout = """hello"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_string_1_ad028c(ledger_runner):
    """
    Source: func-to_string.test
    Command: eval "to_string(42)"
    """
    journal = """; Tests for the to_string() function
; Converts a value to its string representation

2012-01-01 Test to_string function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: convert string (identity)"""

    result = ledger_runner(
        command="eval \"to_string(42)\"",
        journal=journal,
    )

    expected_stdout = """42"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_to_string_2_648feb(ledger_runner):
    """
    Source: func-to_string.test
    Command: eval "to_string()"
    """
    journal = """; Tests for the to_string() function
; Converts a value to its string representation

2012-01-01 Test to_string function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: convert string (identity)"""

    result = ledger_runner(
        command="eval \"to_string()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_today_0_8c074f(ledger_runner):
    """
    Source: func-today.test
    Command: eval --now=2025/08/22 "today()"
    """
    journal = """2012-01-01 Test today function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval --now=2025/08/22 \"today()\"",
        journal=journal,
    )

    expected_stdout = """2025/08/22"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_trim_0_5ae421(ledger_runner):
    """
    Source: func-trim.test
    Command: eval "trim(\"  hello  \")"
    """
    journal = """; Tests for the trim() function
; Removes leading and trailing whitespace from a string

2012-01-01 Test trim function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: trim leading and trailing whitespace"""

    result = ledger_runner(
        command="eval \"trim(\\\"  hello  \\\")\"",
        journal=journal,
    )

    expected_stdout = """hello"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_trim_1_f41d3c(ledger_runner):
    """
    Source: func-trim.test
    Command: eval "trim(\"hello\")"
    """
    journal = """; Tests for the trim() function
; Removes leading and trailing whitespace from a string

2012-01-01 Test trim function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: trim leading and trailing whitespace"""

    result = ledger_runner(
        command="eval \"trim(\\\"hello\\\")\"",
        journal=journal,
    )

    expected_stdout = """hello"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_true_0_978b1a(ledger_runner):
    """
    Source: func-true.test
    Command: eval "true"
    """
    journal = """2012-01-01 Test func-true function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval \"true\"",
        journal=journal,
    )

    expected_stdout = """1"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_true_1_aadd94(ledger_runner):
    """
    Source: func-true.test
    Command: reg --display-amount "true()"
    """
    journal = """2012-01-01 Test func-true function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="reg --display-amount \"true()\"",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 1

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_truncated_0_d2055c(ledger_runner):
    """
    Source: func-truncated.test
    Command: eval 'truncated("hello world", 5)'
    """
    journal = """; Tests for the truncated() function
; Truncates a string to a specified width with ellipsis

2012-01-01 Test truncated function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: truncate long string"""

    result = ledger_runner(
        command="eval 'truncated(\"hello world\", 5)'",
        journal=journal,
    )

    expected_stdout = """hel.."""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_truncated_1_4a63be(ledger_runner):
    """
    Source: func-truncated.test
    Command: eval 'truncated("hi", 10)'
    """
    journal = """; Tests for the truncated() function
; Truncates a string to a specified width with ellipsis

2012-01-01 Test truncated function
    Assets:Test                       $100.00
    Equity:Opening

; Positive test: truncate long string"""

    result = ledger_runner(
        command="eval 'truncated(\"hi\", 10)'",
        journal=journal,
    )

    expected_stdout = """hi"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_func_value_date_0_e37600(ledger_runner):
    """
    Source: func-value_date.test
    Command: eval --now=2025/08/22 "value_date()"
    """
    journal = """2012-01-01 Test value_date function
    Assets:Test                       $100.00
    Equity:Opening"""

    result = ledger_runner(
        command="eval --now=2025/08/22 \"value_date()\"",
        journal=journal,
    )

    expected_stdout = """2025/08/22 00:00:00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"



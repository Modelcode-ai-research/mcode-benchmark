"""
Auto-generated merged tests from ledger test suite.
Category: Directive tests (account, alias, commodity, etc.)
Test count: 11
"""


def test_baseline_dir_account_0_33c0ee(ledger_runner):
    """
    Source: dir-account.test
    Command: reg
    """
    journal = """commodity $
    format $1,000.00

account Assets:Cash
    check abs(amount) <= 20
    check commodity == '$'
    default

account Expenses:Food
    alias food
    payee KFC

2012-02-27 KFC
    Expenses:Unknown                          $20.00
    Assets:Cash

2012-02-28 KFC
    food                                      $20.00
    Assets:Cash

2012-02-29 KFC
    food                                      $25.00
    Assets:Cash

2012-02-29 KFC
    food                                      $25.00
    Assets:Cash"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """12-Feb-27 KFC                   Expenses:Food                $20.00       $20.00
                                Assets:Cash                 $-20.00            0
12-Feb-28 KFC                   Expenses:Food                $20.00       $20.00
                                Assets:Cash                 $-20.00            0
12-Feb-29 KFC                   Expenses:Food                $25.00       $25.00
                                Assets:Cash                 $-25.00            0
12-Feb-29 KFC                   Expenses:Food                $25.00       $25.00
                                Assets:Cash                 $-25.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_dir_alias_0_33c0ee(ledger_runner):
    """
    Source: dir-alias.test
    Command: reg
    """
    journal = """alias A=B:A
alias B=C:B
alias C=D:C

account Delta
    alias D

2001-01-01 Test
  A  10 EUR
  Foo

2001-01-01 Test
  D  20 EUR
  Foo"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """01-Jan-01 Test                  B:A                          10 EUR       10 EUR
                                Foo                         -10 EUR            0
01-Jan-01 Test                  Delta                        20 EUR       20 EUR
                                Foo                         -20 EUR            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_dir_alias_fail_0_36cd38(ledger_runner):
    """
    Source: dir-alias-fail.test
    Command: source
    """
    journal = """alias Foo=Foo

2011-01-01 Test
   Foo  10 EUR
   Bar"""

    result = ledger_runner(
        command="source",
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


def test_baseline_dir_commodity_0_0aeed2(ledger_runner):
    """
    Source: dir-commodity.test
    Command: bal --pedantic
    """
    journal = """account A
account B
commodity GBP

2012-03-25 GBP
    A            10.00 GBP
    B

2012-03-26 EUR
    A            20.00 EUR
    B"""

    result = ledger_runner(
        command="bal --pedantic",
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


def test_baseline_dir_commodity_alias_0_ff9c63(ledger_runner):
    """
    Source: dir-commodity-alias.test
    Command: bal
    """
    journal = """commodity $
    alias USD

2012-03-12 * $
    A    $10.00
    B

2012-03-12 * USD
    A     15.00 USD
    B"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """             25.00 $  A
            -25.00 $  B
--------------------
                   0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_dir_commodity_alias_1_08541f(ledger_runner):
    """
    Source: dir-commodity-alias.test
    Command: reg a
    """
    journal = """commodity $
    alias USD

2012-03-12 * $
    A    $10.00
    B

2012-03-12 * USD
    A     15.00 USD
    B"""

    result = ledger_runner(
        command="reg a",
        journal=journal,
    )

    expected_stdout = """12-Mar-12 $                     A                           10.00 $      10.00 $
12-Mar-12 USD                   A                           15.00 $      25.00 $"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_dir_commodity_value_0_8618cb(ledger_runner):
    """
    Source: dir-commodity-value.test
    Command: reg food -X EUR --now=2012-03-15
    """
    journal = """commodity $
    value 10 EUR

commodity USD
    alias FOO
    value 25 EUR

2012-03-06 KFC
    Expenses:Food                $20.00
    Assets:Cash

2012-03-08 KFC
    Expenses:Food            USD 750,00
    Assets:Cash

2012-03-10 KFC
    Expenses:Food            USD 750,00
    Assets:Cash"""

    result = ledger_runner(
        command="reg food -X EUR --now=2012-03-15",
        journal=journal,
    )

    expected_stdout = """12-Mar-06 KFC                   Expenses:Food               200 EUR      200 EUR
12-Mar-08 KFC                   Expenses:Food             18750 EUR    18950 EUR
12-Mar-10 KFC                   Expenses:Food             18750 EUR    37700 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_dir_fixed_0_33c0ee(ledger_runner):
    """
    Source: dir-fixed.test
    Command: reg
    """
    journal = """apply fixed XCD $0.374531835206

2008/04/08 KFC
    Expenses:Food                          XCD 43.00
    Assets:Cash

end apply fixed"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """08-Apr-08 KFC                   Expenses:Food             XCD 43.00    XCD 43.00
                                Assets:Cash              XCD -43.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_dir_import_py_0_33c0ee(ledger_runner):
    """
    Source: dir-import_py.test
    Command: reg
    """
    journal = """import os

tag PATH
    check os.path.isfile(value)

2012-02-29 KFC
    ; PATH: test/baseline/dir-import_py.test
    Expenses:Food                $20
    Assets:Cash

2012-02-29 KFC
    ; PATH: test/baseline/dir-import_noexist.test
    Expenses:Food                $20
    Assets:Cash"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """12-Feb-29 KFC                   Expenses:Food                   $20          $20
                                Assets:Cash                    $-20            0
12-Feb-29 KFC                   Expenses:Food                   $20          $20
                                Assets:Cash                    $-20            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_dir_payee_0_33c0ee(ledger_runner):
    """
    Source: dir-payee.test
    Command: reg
    """
    journal = """payee KFC
    alias Kentucky Fried Chicken

payee Foo Bar Inc
    uuid 2a2e21d434356f886c84371eebac6e44f1337fda

2012-03-25 * Kentucky Fried Chicken
    A            10
    B

2012-03-26 * KFC
    A            10 ; Payee: Kentucky Fried Chicken
    B

2014-05-13 * UNHELPFUL PAYEE  ; will be read as being 'Foo Bar Inc'
    ; UUID: 2a2e21d434356f886c84371eebac6e44f1337fda
    A            20
    B"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """12-Mar-25 KFC                   A                                10           10
                                B                               -10            0
12-Mar-26 KFC                   A                                10           10
                                B                               -10            0
14-May-13 Foo Bar Inc           A                                20           20
                                B                               -20            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_dir_tag_0_33c0ee(ledger_runner):
    """
    Source: dir-tag.test
    Command: reg
    """
    journal = """tag Happy
    check value == 'Valley'

2012-02-27 * KFC
    ; Happy: Valley
    Expenses:Unknown                          $20.00
    ; Happy: Summer
    Assets:Cash

2012-02-28 * KFC
    food                                      $20.00
    Assets:Cash"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """12-Feb-27 KFC                   Expenses:Unknown             $20.00       $20.00
                                Assets:Cash                 $-20.00            0
12-Feb-28 KFC                   food                         $20.00       $20.00
                                Assets:Cash                 $-20.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"



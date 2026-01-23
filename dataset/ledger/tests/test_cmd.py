"""
Auto-generated merged tests from ledger test suite.
Category: Command tests (accounts, balance, register, etc.)
Test count: 89
"""


def test_baseline_cmd_accounts_0_7a90e3(ledger_runner):
    """
    Source: cmd-accounts.test
    Command: accounts
    """
    journal = """2011-01-01 * Opening balance
    Assets:Bank                    10.00 GBP
    Equity:Opening balance

2012-01-02 * List XXX before AAA to test sorting
    Assets:XXX                      5.00 GBP
    Assets:Bank

2012-01-03 * List AAA after XXX to test sorting
    Assets:AAA                      3.00 GBP
    Assets:Bank

2012-01-03 * Account name with UTF-8
    Assets:♚                        3.00 GBP
    Assets:Testing123ÕßDone"""

    result = ledger_runner(
        command="accounts",
        journal=journal,
    )

    expected_stdout = """Assets:AAA
Assets:Bank
Assets:Testing123ÕßDone
Assets:XXX
Assets:♚
Equity:Opening balance"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_accounts_1_52f046(ledger_runner):
    """
    Source: cmd-accounts.test
    Command: accounts assets:a
    """
    journal = """2011-01-01 * Opening balance
    Assets:Bank                    10.00 GBP
    Equity:Opening balance

2012-01-02 * List XXX before AAA to test sorting
    Assets:XXX                      5.00 GBP
    Assets:Bank

2012-01-03 * List AAA after XXX to test sorting
    Assets:AAA                      3.00 GBP
    Assets:Bank

2012-01-03 * Account name with UTF-8
    Assets:♚                        3.00 GBP
    Assets:Testing123ÕßDone"""

    result = ledger_runner(
        command="accounts assets:a",
        journal=journal,
    )

    expected_stdout = """Assets:AAA"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_accounts_2_317185(ledger_runner):
    """
    Source: cmd-accounts.test
    Command: accounts b
    """
    journal = """2011-01-01 * Opening balance
    Assets:Bank                    10.00 GBP
    Equity:Opening balance

2012-01-02 * List XXX before AAA to test sorting
    Assets:XXX                      5.00 GBP
    Assets:Bank

2012-01-03 * List AAA after XXX to test sorting
    Assets:AAA                      3.00 GBP
    Assets:Bank

2012-01-03 * Account name with UTF-8
    Assets:♚                        3.00 GBP
    Assets:Testing123ÕßDone"""

    result = ledger_runner(
        command="accounts b",
        journal=journal,
    )

    expected_stdout = """Assets:Bank
Equity:Opening balance"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_accounts_3_4243cd(ledger_runner):
    """
    Source: cmd-accounts.test
    Command: accounts ß
    """
    journal = """2011-01-01 * Opening balance
    Assets:Bank                    10.00 GBP
    Equity:Opening balance

2012-01-02 * List XXX before AAA to test sorting
    Assets:XXX                      5.00 GBP
    Assets:Bank

2012-01-03 * List AAA after XXX to test sorting
    Assets:AAA                      3.00 GBP
    Assets:Bank

2012-01-03 * Account name with UTF-8
    Assets:♚                        3.00 GBP
    Assets:Testing123ÕßDone"""

    result = ledger_runner(
        command="accounts ß",
        journal=journal,
    )

    expected_stdout = """Assets:Testing123ÕßDone"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_balance_0_ff9c63(ledger_runner):
    """
    Source: cmd-balance.test
    Command: bal
    """
    journal = """2012-01-01 * Opening balances
    Assets:A                      10.00
    Equity:Opening balances      -10.00

2012-01-02 * A to B
    Assets:A                     -10.00
    Assets:B                      10.00

2012-01-03 * B partly to C
    Assets:B                      -5.00
    Assets:C                       5.00

2012-01-04 * Borrow
    Assets:A                      10.00
    Liabilities:A                -10.00

2012-01-05 * Return A
    Assets:A                     -10.00
    Liabilities:A                 10.00"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """                  10  Assets
                   5    B
                   5    C
                 -10  Equity:Opening balances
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


def test_baseline_cmd_balance_1_9f34cc(ledger_runner):
    """
    Source: cmd-balance.test
    Command: bal -n
    """
    journal = """2012-01-01 * Opening balances
    Assets:A                      10.00
    Equity:Opening balances      -10.00

2012-01-02 * A to B
    Assets:A                     -10.00
    Assets:B                      10.00

2012-01-03 * B partly to C
    Assets:B                      -5.00
    Assets:C                       5.00

2012-01-04 * Borrow
    Assets:A                      10.00
    Liabilities:A                -10.00

2012-01-05 * Return A
    Assets:A                     -10.00
    Liabilities:A                 10.00"""

    result = ledger_runner(
        command="bal -n",
        journal=journal,
    )

    expected_stdout = """                  10  Assets
                 -10  Equity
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


def test_baseline_cmd_balance_2_449b24(ledger_runner):
    """
    Source: cmd-balance.test
    Command: bal -n -E
    """
    journal = """2012-01-01 * Opening balances
    Assets:A                      10.00
    Equity:Opening balances      -10.00

2012-01-02 * A to B
    Assets:A                     -10.00
    Assets:B                      10.00

2012-01-03 * B partly to C
    Assets:B                      -5.00
    Assets:C                       5.00

2012-01-04 * Borrow
    Assets:A                      10.00
    Liabilities:A                -10.00

2012-01-05 * Return A
    Assets:A                     -10.00
    Liabilities:A                 10.00"""

    result = ledger_runner(
        command="bal -n -E",
        journal=journal,
    )

    expected_stdout = """                  10  Assets
                 -10  Equity
                   0  Liabilities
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


def test_baseline_cmd_balance_3_1016e5(ledger_runner):
    """
    Source: cmd-balance.test
    Command: bal -E
    """
    journal = """2012-01-01 * Opening balances
    Assets:A                      10.00
    Equity:Opening balances      -10.00

2012-01-02 * A to B
    Assets:A                     -10.00
    Assets:B                      10.00

2012-01-03 * B partly to C
    Assets:B                      -5.00
    Assets:C                       5.00

2012-01-04 * Borrow
    Assets:A                      10.00
    Liabilities:A                -10.00

2012-01-05 * Return A
    Assets:A                     -10.00
    Liabilities:A                 10.00"""

    result = ledger_runner(
        command="bal -E",
        journal=journal,
    )

    expected_stdout = """                  10  Assets
                   0    A
                   5    B
                   5    C
                 -10  Equity:Opening balances
                   0  Liabilities:A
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


def test_baseline_cmd_balance_4_bed72c(ledger_runner):
    """
    Source: cmd-balance.test
    Command: bal --flat
    """
    journal = """2012-01-01 * Opening balances
    Assets:A                      10.00
    Equity:Opening balances      -10.00

2012-01-02 * A to B
    Assets:A                     -10.00
    Assets:B                      10.00

2012-01-03 * B partly to C
    Assets:B                      -5.00
    Assets:C                       5.00

2012-01-04 * Borrow
    Assets:A                      10.00
    Liabilities:A                -10.00

2012-01-05 * Return A
    Assets:A                     -10.00
    Liabilities:A                 10.00"""

    result = ledger_runner(
        command="bal --flat",
        journal=journal,
    )

    expected_stdout = """                   5  Assets:B
                   5  Assets:C
                 -10  Equity:Opening balances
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


def test_baseline_cmd_balance_5_86a992(ledger_runner):
    """
    Source: cmd-balance.test
    Command: bal --flat -E
    """
    journal = """2012-01-01 * Opening balances
    Assets:A                      10.00
    Equity:Opening balances      -10.00

2012-01-02 * A to B
    Assets:A                     -10.00
    Assets:B                      10.00

2012-01-03 * B partly to C
    Assets:B                      -5.00
    Assets:C                       5.00

2012-01-04 * Borrow
    Assets:A                      10.00
    Liabilities:A                -10.00

2012-01-05 * Return A
    Assets:A                     -10.00
    Liabilities:A                 10.00"""

    result = ledger_runner(
        command="bal --flat -E",
        journal=journal,
    )

    expected_stdout = """                   0  Assets:A
                   5  Assets:B
                   5  Assets:C
                 -10  Equity:Opening balances
                   0  Liabilities:A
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


def test_baseline_cmd_balance_6_9ada37(ledger_runner):
    """
    Source: cmd-balance.test
    Command: bal -E --flat --no-total
    """
    journal = """2012-01-01 * Opening balances
    Assets:A                      10.00
    Equity:Opening balances      -10.00

2012-01-02 * A to B
    Assets:A                     -10.00
    Assets:B                      10.00

2012-01-03 * B partly to C
    Assets:B                      -5.00
    Assets:C                       5.00

2012-01-04 * Borrow
    Assets:A                      10.00
    Liabilities:A                -10.00

2012-01-05 * Return A
    Assets:A                     -10.00
    Liabilities:A                 10.00"""

    result = ledger_runner(
        command="bal -E --flat --no-total",
        journal=journal,
    )

    expected_stdout = """                   0  Assets:A
                   5  Assets:B
                   5  Assets:C
                 -10  Equity:Opening balances
                   0  Liabilities:A"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_balance_7_295e63(ledger_runner):
    """
    Source: cmd-balance.test
    Command: bal -n --flat
    """
    journal = """2012-01-01 * Opening balances
    Assets:A                      10.00
    Equity:Opening balances      -10.00

2012-01-02 * A to B
    Assets:A                     -10.00
    Assets:B                      10.00

2012-01-03 * B partly to C
    Assets:B                      -5.00
    Assets:C                       5.00

2012-01-04 * Borrow
    Assets:A                      10.00
    Liabilities:A                -10.00

2012-01-05 * Return A
    Assets:A                     -10.00
    Liabilities:A                 10.00"""

    result = ledger_runner(
        command="bal -n --flat",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_budget_0_6504d7(ledger_runner):
    """
    Source: cmd-budget.test
    Command: budget -X GBP -p "in january 2012"
    """
    journal = """~ Monthly
    Expenses:Phone            10.00 GBP
    Expenses:Rent            550.00 GBP
    Assets

2012-01-10 * Phone expense on holidays
    Expenses:Phone            12.00 EUR @@ 10.00 GBP
    Assets:Cash              -10.00 GBP

2012-01-31 * Rent expense
    Expenses:Rent            550.00 GBP
    Assets:Cash             -550.00 GBP

2012-02-28 * Phone expense
    Expenses:Phone            20.00 GBP
    Assets:Cash              -20.00 GBP

2012-02-29 * Rent expense
    Expenses:Rent            530.00 GBP
    Assets:Cash             -530.00 GBP

2012-03-10 * Phone expense
    Expenses:Phone            15.00 GBP
    Assets:Cash              -15.00 GBP

2012-03-31 * Rent expense
    Expenses:Rent            570.00 GBP
    Assets:Cash             -570.00 GBP"""

    result = ledger_runner(
        command="budget -X GBP -p \"in january 2012\"",
        journal=journal,
    )

    expected_stdout = """ -560.00 GBP  -560.00 GBP            0  100%  Assets
  560.00 GBP   560.00 GBP            0  100%  Expenses
   10.00 GBP    10.00 GBP            0  100%    Phone
  550.00 GBP   550.00 GBP            0  100%    Rent
------------ ------------ ------------ -----
           0            0            0     0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_budget_1_ea25ae(ledger_runner):
    """
    Source: cmd-budget.test
    Command: budget -X GBP -p "in feb 2012"
    """
    journal = """~ Monthly
    Expenses:Phone            10.00 GBP
    Expenses:Rent            550.00 GBP
    Assets

2012-01-10 * Phone expense on holidays
    Expenses:Phone            12.00 EUR @@ 10.00 GBP
    Assets:Cash              -10.00 GBP

2012-01-31 * Rent expense
    Expenses:Rent            550.00 GBP
    Assets:Cash             -550.00 GBP

2012-02-28 * Phone expense
    Expenses:Phone            20.00 GBP
    Assets:Cash              -20.00 GBP

2012-02-29 * Rent expense
    Expenses:Rent            530.00 GBP
    Assets:Cash             -530.00 GBP

2012-03-10 * Phone expense
    Expenses:Phone            15.00 GBP
    Assets:Cash              -15.00 GBP

2012-03-31 * Rent expense
    Expenses:Rent            570.00 GBP
    Assets:Cash             -570.00 GBP"""

    result = ledger_runner(
        command="budget -X GBP -p \"in feb 2012\"",
        journal=journal,
    )

    expected_stdout = """ -550.00 GBP  -560.00 GBP    10.00 GBP   98%  Assets
  550.00 GBP   560.00 GBP   -10.00 GBP   98%  Expenses
   20.00 GBP    10.00 GBP    10.00 GBP  200%    Phone
  530.00 GBP   550.00 GBP   -20.00 GBP   96%    Rent
------------ ------------ ------------ -----
           0            0            0     0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_budget_2_7ed92a(ledger_runner):
    """
    Source: cmd-budget.test
    Command: budget -X GBP -p "in march  2012"
    """
    journal = """~ Monthly
    Expenses:Phone            10.00 GBP
    Expenses:Rent            550.00 GBP
    Assets

2012-01-10 * Phone expense on holidays
    Expenses:Phone            12.00 EUR @@ 10.00 GBP
    Assets:Cash              -10.00 GBP

2012-01-31 * Rent expense
    Expenses:Rent            550.00 GBP
    Assets:Cash             -550.00 GBP

2012-02-28 * Phone expense
    Expenses:Phone            20.00 GBP
    Assets:Cash              -20.00 GBP

2012-02-29 * Rent expense
    Expenses:Rent            530.00 GBP
    Assets:Cash             -530.00 GBP

2012-03-10 * Phone expense
    Expenses:Phone            15.00 GBP
    Assets:Cash              -15.00 GBP

2012-03-31 * Rent expense
    Expenses:Rent            570.00 GBP
    Assets:Cash             -570.00 GBP"""

    result = ledger_runner(
        command="budget -X GBP -p \"in march  2012\"",
        journal=journal,
    )

    expected_stdout = """ -585.00 GBP  -560.00 GBP   -25.00 GBP  104%  Assets
  585.00 GBP   560.00 GBP    25.00 GBP  104%  Expenses
   15.00 GBP    10.00 GBP     5.00 GBP  150%    Phone
  570.00 GBP   550.00 GBP    20.00 GBP  104%    Rent
------------ ------------ ------------ -----
           0            0            0     0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_budget_3_833dfe(ledger_runner):
    """
    Source: cmd-budget.test
    Command: budget -X GBP --now "2012-03-31"
    """
    journal = """~ Monthly
    Expenses:Phone            10.00 GBP
    Expenses:Rent            550.00 GBP
    Assets

2012-01-10 * Phone expense on holidays
    Expenses:Phone            12.00 EUR @@ 10.00 GBP
    Assets:Cash              -10.00 GBP

2012-01-31 * Rent expense
    Expenses:Rent            550.00 GBP
    Assets:Cash             -550.00 GBP

2012-02-28 * Phone expense
    Expenses:Phone            20.00 GBP
    Assets:Cash              -20.00 GBP

2012-02-29 * Rent expense
    Expenses:Rent            530.00 GBP
    Assets:Cash             -530.00 GBP

2012-03-10 * Phone expense
    Expenses:Phone            15.00 GBP
    Assets:Cash              -15.00 GBP

2012-03-31 * Rent expense
    Expenses:Rent            570.00 GBP
    Assets:Cash             -570.00 GBP"""

    result = ledger_runner(
        command="budget -X GBP --now \"2012-03-31\"",
        journal=journal,
    )

    expected_stdout = """-1695.00 GBP -1680.00 GBP   -15.00 GBP  101%  Assets
 1695.00 GBP  1680.00 GBP    15.00 GBP  101%  Expenses
   45.00 GBP    30.00 GBP    15.00 GBP  150%    Phone
 1650.00 GBP  1650.00 GBP            0  100%    Rent
------------ ------------ ------------ -----
           0            0            0     0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_cleared_0_aecea5(ledger_runner):
    """
    Source: cmd-cleared.test
    Command: cleared
    """
    journal = """2012-02-23 * Test 1
    A     10.00
    B

2012-02-24 Test 1
    C     15.00
    D

; leave E/F uncleared
2012-02-25 Test 1
    E     20.00
    F

; have a cleared posting last for C
2012-02-26 * Test 1
    C     30.00
    G

; have an uncleared posting last for A
2012-02-27 Test 1
    A     40.00
    H"""

    result = ledger_runner(
        command="cleared",
        journal=journal,
    )

    expected_stdout = """              50                  10    12-Feb-23    A
             -10                 -10    12-Feb-23    B
              45                  30    12-Feb-26    C
             -15                   0                 D
              20                   0                 E
             -20                   0                 F
             -30                 -30    12-Feb-26    G
             -40                   0                 H
----------------    ----------------    ---------
               0                   0             """
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_commodities_0_8fe803(ledger_runner):
    """
    Source: cmd-commodities.test
    Command: commodities
    """
    journal = """2011-01-01 * Opening balance
    Assets:Bank                    10.00 GBP
    Equity:Opening balance

2011-03-04 * Buy AAA
    Assets:Broker           2 AAA @ 0.90 GBP
    Assets:Bank                    -1.80 GBP

2011-03-05 * Buy AA2
    Assets:Broker           2 "AA2" @ 1.00 GBP
    Assets:Bank

2011-03-06 * Get Miles&More airmiles
    Assets:Rewards           1000 "M&M"
    Income:Rewards"""

    result = ledger_runner(
        command="commodities",
        journal=journal,
    )

    expected_stdout = """\"AA2"
"M&M"
AAA
GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_commodities_1_9301ba(ledger_runner):
    """
    Source: cmd-commodities.test
    Command: commodities Assets:Rewards
    """
    journal = """2011-01-01 * Opening balance
    Assets:Bank                    10.00 GBP
    Equity:Opening balance

2011-03-04 * Buy AAA
    Assets:Broker           2 AAA @ 0.90 GBP
    Assets:Bank                    -1.80 GBP

2011-03-05 * Buy AA2
    Assets:Broker           2 "AA2" @ 1.00 GBP
    Assets:Bank

2011-03-06 * Get Miles&More airmiles
    Assets:Rewards           1000 "M&M"
    Income:Rewards"""

    result = ledger_runner(
        command="commodities Assets:Rewards",
        journal=journal,
    )

    expected_stdout = """\"M&M\""""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_commodities_2_2b7a77(ledger_runner):
    """
    Source: cmd-commodities.test
    Command: commodities no:such:account
    """
    journal = """2011-01-01 * Opening balance
    Assets:Bank                    10.00 GBP
    Equity:Opening balance

2011-03-04 * Buy AAA
    Assets:Broker           2 AAA @ 0.90 GBP
    Assets:Bank                    -1.80 GBP

2011-03-05 * Buy AA2
    Assets:Broker           2 "AA2" @ 1.00 GBP
    Assets:Bank

2011-03-06 * Get Miles&More airmiles
    Assets:Rewards           1000 "M&M"
    Income:Rewards"""

    result = ledger_runner(
        command="commodities no:such:account",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_convert_0_7d1055(ledger_runner):
    """
    Source: cmd-convert.test
    Command: -f /dev/null --input-date-format "%m/%d/%Y" convert test/baseline/cmd-convert1.d
    """
    journal = """"""

    result = ledger_runner(
        command="-f /dev/null --input-date-format \"%m/%d/%Y\" convert test/baseline/cmd-convert1.dat",
        journal=journal,
    )

    expected_stdout = """2011/12/12=2011/12/13 * (100) Test  ;test
    Expenses:Unknown                             $10
    Equity:Unknown                              $-10 = $20

2011/12/12=2011/12/12 * 
    Expenses:Unknown                             $10
    Equity:Unknown"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_convert_1_9161cf(ledger_runner):
    """
    Source: cmd-convert.test
    Command: -f /dev/null --input-date-format "%m/%d/%Y" convert test/baseline/cmd-convert2.d
    """
    journal = """"""

    result = ledger_runner(
        command="-f /dev/null --input-date-format \"%m/%d/%Y\" convert test/baseline/cmd-convert2.dat",
        journal=journal,
    )

    expected_stdout = """2011/01/01 * test
    Expenses:Unknown                       20.00 EUR
    Equity:Unknown"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_convert_2_b85586(ledger_runner):
    """
    Source: cmd-convert.test
    Command: -f /dev/null --input-date-format "%m/%d/%Y" convert test/baseline/cmd-convert3.d
    """
    journal = """"""

    result = ledger_runner(
        command="-f /dev/null --input-date-format \"%m/%d/%Y\" convert test/baseline/cmd-convert3.dat",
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


def test_baseline_cmd_convert_3_8f39dd(ledger_runner):
    """
    Source: cmd-convert.test
    Command: -f /dev/null convert test/baseline/cmd-convert4.dat
    """
    journal = """"""

    result = ledger_runner(
        command="-f /dev/null convert test/baseline/cmd-convert4.dat",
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


def test_baseline_cmd_convert_4_4e6108(ledger_runner):
    """
    Source: cmd-convert.test
    Command: -f /dev/null --input-date-format "%m/%d/%Y" convert test/baseline/cmd-convert5.d
    """
    journal = """"""

    result = ledger_runner(
        command="-f /dev/null --input-date-format \"%m/%d/%Y\" convert test/baseline/cmd-convert5.dat",
        journal=journal,
    )

    expected_stdout = """2011/01/01 * test1
    Expenses:Unknown                       20.00 EUR
    Equity:Unknown

2011/01/02 * test2
    Expenses:Unknown                      -10.00 EUR
    Equity:Unknown"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_convert_5_18958a(ledger_runner):
    """
    Source: cmd-convert.test
    Command: -f /dev/null --input-date-format "%m/%d/%Y" convert test/baseline/cmd-convert6.d
    """
    journal = """"""

    result = ledger_runner(
        command="-f /dev/null --input-date-format \"%m/%d/%Y\" convert test/baseline/cmd-convert6.dat",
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


def test_baseline_cmd_csv_0_628cb5(ledger_runner):
    """
    Source: cmd-csv.test
    Command: csv
    """
    journal = """2012-01-01 * Opening balances
    Assets:A                      10.00
    Equity:Opening balances      -10.00

2012-01-02 * Cleared posting
    Assets:A                     -10.00
    Assets:B                      10.00

2012-01-03 Uncleared posting
    Assets:B                      -5.00
    Assets:C                       5.00

2012-01-04=2012-01-05 * aux date
    Assets:A                      10.00
    Liabilities:A                -10.00

2012-01-05 * (100) Code
    Assets:A                     -10.00
    Liabilities:A                 10.00

2012-01-06 * (100) Specify commodity
    Assets:A                    $-10.00
    Liabilities:A                $10.00

2012-01-07 * (100) Specify commodity
    Assets:A                     -10.00 EUR
    Liabilities:A                 10.00 EUR

2012-01-08 * (100) With note
    ;This is an xact note
    Assets:A                     -10.00 EUR
    Liabilities:A                 10.00 EUR"""

    result = ledger_runner(
        command="csv",
        journal=journal,
    )

    expected_stdout = """\"2012/01/01","","Opening balances","Assets:A","","10","*",""
"2012/01/01","","Opening balances","Equity:Opening balances","","-10","*",""
"2012/01/02","","Cleared posting","Assets:A","","-10","*",""
"2012/01/02","","Cleared posting","Assets:B","","10","*",""
"2012/01/03","","Uncleared posting","Assets:B","","-5","",""
"2012/01/03","","Uncleared posting","Assets:C","","5","",""
"2012/01/04","","aux date","Assets:A","","10","*",""
"2012/01/04","","aux date","Liabilities:A","","-10","*",""
"2012/01/05","100","Code","Assets:A","","-10","*",""
"2012/01/05","100","Code","Liabilities:A","","10","*",""
"2012/01/06","100","Specify commodity","Assets:A","$","-10","*",""
"2012/01/06","100","Specify commodity","Liabilities:A","$","10","*",""
"2012/01/07","100","Specify commodity","Assets:A","EUR","-10","*",""
"2012/01/07","100","Specify commodity","Liabilities:A","EUR","10","*",""
"2012/01/08","100","With note","Assets:A","EUR","-10","*","This is an xact note"
"2012/01/08","100","With note","Liabilities:A","EUR","10","*","This is an xact note\""""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_echo_0_97f9a3(ledger_runner):
    """
    Source: cmd-echo.test
    Command: echo foo
    """
    journal = """"""

    result = ledger_runner(
        command="echo foo",
        journal=journal,
    )

    expected_stdout = """foo"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_echo_1_6c7e74(ledger_runner):
    """
    Source: cmd-echo.test
    Command: echo "foo bar"
    """
    journal = """"""

    result = ledger_runner(
        command="echo \"foo bar\"",
        journal=journal,
    )

    expected_stdout = """foo bar"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_echo_2_b4479c(ledger_runner):
    """
    Source: cmd-echo.test
    Command: echo "foo\nbar"
    """
    journal = """"""

    result = ledger_runner(
        command="echo \"foo\\nbar\"",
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


def test_baseline_cmd_entry_0_78ffed(ledger_runner):
    """
    Source: cmd-entry.test
    Command: --now 2012/03/25 entry "Test 1"
    """
    journal = """2012-03-23 * Test 1
    A                  $10.00
    B

2012-03-24 * Test 2
    ; Payee: Test 3
    C               20.00 EUR
    D

2012-03-25 * Test 4
    E               30.00 GBP
    F"""

    result = ledger_runner(
        command="--now 2012/03/25 entry \"Test 1\"",
        journal=journal,
    )

    expected_stdout = """2012/03/25 Test 1
    A                                         $10.00
    B"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_entry_1_f022e5(ledger_runner):
    """
    Source: cmd-entry.test
    Command: --now 2012/03/25 entry "Test 2"
    """
    journal = """2012-03-23 * Test 1
    A                  $10.00
    B

2012-03-24 * Test 2
    ; Payee: Test 3
    C               20.00 EUR
    D

2012-03-25 * Test 4
    E               30.00 GBP
    F"""

    result = ledger_runner(
        command="--now 2012/03/25 entry \"Test 2\"",
        journal=journal,
    )

    expected_stdout = """2012/03/25 Test 2
    C                                      20.00 EUR
    D"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_entry_2_0482cb(ledger_runner):
    """
    Source: cmd-entry.test
    Command: --now 2012/03/25 entry "Test 3"
    """
    journal = """2012-03-23 * Test 1
    A                  $10.00
    B

2012-03-24 * Test 2
    ; Payee: Test 3
    C               20.00 EUR
    D

2012-03-25 * Test 4
    E               30.00 GBP
    F"""

    result = ledger_runner(
        command="--now 2012/03/25 entry \"Test 3\"",
        journal=journal,
    )

    expected_stdout = """2012/03/25 Test 4
    E                                      30.00 GBP
    F"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_entry_3_c518f7(ledger_runner):
    """
    Source: cmd-entry.test
    Command: --now 2012/03/25 entry "Test 4"
    """
    journal = """2012-03-23 * Test 1
    A                  $10.00
    B

2012-03-24 * Test 2
    ; Payee: Test 3
    C               20.00 EUR
    D

2012-03-25 * Test 4
    E               30.00 GBP
    F"""

    result = ledger_runner(
        command="--now 2012/03/25 entry \"Test 4\"",
        journal=journal,
    )

    expected_stdout = """2012/03/25 Test 4
    E                                      30.00 GBP
    F"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_entry_4_ff7161(ledger_runner):
    """
    Source: cmd-entry.test
    Command: entry no:such:account
    """
    journal = """2012-03-23 * Test 1
    A                  $10.00
    B

2012-03-24 * Test 2
    ; Payee: Test 3
    C               20.00 EUR
    D

2012-03-25 * Test 4
    E               30.00 GBP
    F"""

    result = ledger_runner(
        command="entry no:such:account",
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


def test_baseline_cmd_entry_5_41e801(ledger_runner):
    """
    Source: cmd-entry.test
    Command: entry --now 2012/03/25 thursday "Test 1"
    """
    journal = """2012-03-23 * Test 1
    A                  $10.00
    B

2012-03-24 * Test 2
    ; Payee: Test 3
    C               20.00 EUR
    D

2012-03-25 * Test 4
    E               30.00 GBP
    F"""

    result = ledger_runner(
        command="entry --now 2012/03/25 thursday \"Test 1\"",
        journal=journal,
    )

    expected_stdout = """2012/03/22 Test 1
    A                                         $10.00
    B"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_entry_6_a617c6(ledger_runner):
    """
    Source: cmd-entry.test
    Command: --now 2012/03/25 entry tue at "Test 2"
    """
    journal = """2012-03-23 * Test 1
    A                  $10.00
    B

2012-03-24 * Test 2
    ; Payee: Test 3
    C               20.00 EUR
    D

2012-03-25 * Test 4
    E               30.00 GBP
    F"""

    result = ledger_runner(
        command="--now 2012/03/25 entry tue at \"Test 2\"",
        journal=journal,
    )

    expected_stdout = """2012/03/20 Test 2
    C                                      20.00 EUR
    D"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_entry_7_2c071f(ledger_runner):
    """
    Source: cmd-entry.test
    Command: --now 2012/03/25 entry "Test 1" from D
    """
    journal = """2012-03-23 * Test 1
    A                  $10.00
    B

2012-03-24 * Test 2
    ; Payee: Test 3
    C               20.00 EUR
    D

2012-03-25 * Test 4
    E               30.00 GBP
    F"""

    result = ledger_runner(
        command="--now 2012/03/25 entry \"Test 1\" from D",
        journal=journal,
    )

    expected_stdout = """2012/03/25 Test 1
    A                                         $10.00
    D"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_entry_8_610896(ledger_runner):
    """
    Source: cmd-entry.test
    Command: --now 2012/03/25 entry "Test 1" from
    """
    journal = """2012-03-23 * Test 1
    A                  $10.00
    B

2012-03-24 * Test 2
    ; Payee: Test 3
    C               20.00 EUR
    D

2012-03-25 * Test 4
    E               30.00 GBP
    F"""

    result = ledger_runner(
        command="--now 2012/03/25 entry \"Test 1\" from",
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


def test_baseline_cmd_equity_0_c05f85(ledger_runner):
    """
    Source: cmd-equity.test
    Command: equity
    """
    journal = """D 1000.00 GBP

2011-03-04 Buy shares
    Assets:Broker           2 AAA @ 0.90 GBP
    Assets:Bank

2011-03-05 Buy shares
    Assets:Broker           2 AAA @ 1.00 GBP
    Assets:Bank"""

    result = ledger_runner(
        command="equity",
        journal=journal,
    )

    expected_stdout = """2011/03/05 Opening Balances
    Assets:Bank                            -3.80 GBP
    Assets:Broker                              4 AAA
    Equity:Opening Balances                   -4 AAA
    Equity:Opening Balances                 3.80 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_equity_1_9ec1e8(ledger_runner):
    """
    Source: cmd-equity.test
    Command: equity assets
    """
    journal = """D 1000.00 GBP

2011-03-04 Buy shares
    Assets:Broker           2 AAA @ 0.90 GBP
    Assets:Bank

2011-03-05 Buy shares
    Assets:Broker           2 AAA @ 1.00 GBP
    Assets:Bank"""

    result = ledger_runner(
        command="equity assets",
        journal=journal,
    )

    expected_stdout = """2011/03/05 Opening Balances
    Assets:Bank                            -3.80 GBP
    Assets:Broker                              4 AAA
    Equity:Opening Balances                   -4 AAA
    Equity:Opening Balances                 3.80 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_equity_2_10f6bb(ledger_runner):
    """
    Source: cmd-equity.test
    Command: equity assets:bank
    """
    journal = """D 1000.00 GBP

2011-03-04 Buy shares
    Assets:Broker           2 AAA @ 0.90 GBP
    Assets:Bank

2011-03-05 Buy shares
    Assets:Broker           2 AAA @ 1.00 GBP
    Assets:Bank"""

    result = ledger_runner(
        command="equity assets:bank",
        journal=journal,
    )

    expected_stdout = """2011/03/05 Opening Balances
    Assets:Bank                            -3.80 GBP
    Equity:Opening Balances"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_equity_3_82239f(ledger_runner):
    """
    Source: cmd-equity.test
    Command: equity assets:broker
    """
    journal = """D 1000.00 GBP

2011-03-04 Buy shares
    Assets:Broker           2 AAA @ 0.90 GBP
    Assets:Bank

2011-03-05 Buy shares
    Assets:Broker           2 AAA @ 1.00 GBP
    Assets:Bank"""

    result = ledger_runner(
        command="equity assets:broker",
        journal=journal,
    )

    expected_stdout = """2011/03/05 Opening Balances
    Assets:Broker                              4 AAA
    Equity:Opening Balances"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_equity_4_624b83(ledger_runner):
    """
    Source: cmd-equity.test
    Command: equity --lot-prices
    """
    journal = """D 1000.00 GBP

2011-03-04 Buy shares
    Assets:Broker           2 AAA @ 0.90 GBP
    Assets:Bank

2011-03-05 Buy shares
    Assets:Broker           2 AAA @ 1.00 GBP
    Assets:Bank"""

    result = ledger_runner(
        command="equity --lot-prices",
        journal=journal,
    )

    expected_stdout = """2011/03/05 Opening Balances
    Assets:Bank                            -3.80 GBP
    Assets:Broker                       2 AAA {0.90 GBP}
    Assets:Broker                       2 AAA {1.00 GBP}
    Equity:Opening Balances             -2 AAA {0.90 GBP}
    Equity:Opening Balances             -2 AAA {1.00 GBP}
    Equity:Opening Balances                 3.80 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_equity_5_61aabd(ledger_runner):
    """
    Source: cmd-equity.test
    Command: equity --lots --date-format %Y/%m/%d
    """
    journal = """D 1000.00 GBP

2011-03-04 Buy shares
    Assets:Broker           2 AAA @ 0.90 GBP
    Assets:Bank

2011-03-05 Buy shares
    Assets:Broker           2 AAA @ 1.00 GBP
    Assets:Bank"""

    result = ledger_runner(
        command="equity --lots --date-format %Y/%m/%d",
        journal=journal,
    )

    expected_stdout = """2011/03/05 Opening Balances
    Assets:Bank                            -3.80 GBP
    Assets:Broker                       2 AAA {0.90 GBP} [2011/03/04]
    Assets:Broker                       2 AAA {1.00 GBP} [2011/03/05]
    Equity:Opening Balances             -2 AAA {0.90 GBP} [2011/03/04]
    Equity:Opening Balances             -2 AAA {1.00 GBP} [2011/03/05]
    Equity:Opening Balances                 3.80 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_payees_0_4311c3(ledger_runner):
    """
    Source: cmd-payees.test
    Command: payees
    """
    journal = """2011-03-01 * Z
    A            10
    B

2011-03-02 * A
    C            10
    D

2011-03-03 * 9
    B            10
    E

2011-03-04 * B
    B            10
    E

2011-03-05 * 1
    B            10
    E

2011-03-06 * 2
    ; Payee: 3
    E            10
    F"""

    result = ledger_runner(
        command="payees",
        journal=journal,
    )

    expected_stdout = """1
3
9
A
B
Z"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_payees_1_7e3d10(ledger_runner):
    """
    Source: cmd-payees.test
    Command: payees a
    """
    journal = """2011-03-01 * Z
    A            10
    B

2011-03-02 * A
    C            10
    D

2011-03-03 * 9
    B            10
    E

2011-03-04 * B
    B            10
    E

2011-03-05 * 1
    B            10
    E

2011-03-06 * 2
    ; Payee: 3
    E            10
    F"""

    result = ledger_runner(
        command="payees a",
        journal=journal,
    )

    expected_stdout = """Z"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_payees_2_65644e(ledger_runner):
    """
    Source: cmd-payees.test
    Command: payees no:such:account
    """
    journal = """2011-03-01 * Z
    A            10
    B

2011-03-02 * A
    C            10
    D

2011-03-03 * 9
    B            10
    E

2011-03-04 * B
    B            10
    E

2011-03-05 * 1
    B            10
    E

2011-03-06 * 2
    ; Payee: 3
    E            10
    F"""

    result = ledger_runner(
        command="payees no:such:account",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_payees_3_f8bb25(ledger_runner):
    """
    Source: cmd-payees.test
    Command: payees "^B$"
    """
    journal = """2011-03-01 * Z
    A            10
    B

2011-03-02 * A
    C            10
    D

2011-03-03 * 9
    B            10
    E

2011-03-04 * B
    B            10
    E

2011-03-05 * 1
    B            10
    E

2011-03-06 * 2
    ; Payee: 3
    E            10
    F"""

    result = ledger_runner(
        command="payees \"^B$\"",
        journal=journal,
    )

    expected_stdout = """1
9
B
Z"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_pricedb_0_31efff(ledger_runner):
    """
    Source: cmd-pricedb.test
    Command: pricedb
    """
    journal = """2012-01-01 * Opening balance
    A           10.00 GBP
    B

2012-01-02 * Test
    A           10.00 GBP @@ 12.00 EUR
    B

2012-01-03 * Test
    B           12.00 EUR @@ 15.80 USD
    C

2012-01-04 * Test
    C           15.80 USD @ 0.63 GBP
    D"""

    result = ledger_runner(
        command="pricedb",
        journal=journal,
    )

    expected_stdout = """P 2012/01/02 00:00:00 GBP 1.20 EUR
P 2012/01/03 00:00:00 EUR 1.3166666667 USD
P 2012/01/04 00:00:00 USD 0.63 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_pricedb_1_1d24e2(ledger_runner):
    """
    Source: cmd-pricedb.test
    Command: pricedb EUR
    """
    journal = """2012-01-01 * Opening balance
    A           10.00 GBP
    B

2012-01-02 * Test
    A           10.00 GBP @@ 12.00 EUR
    B

2012-01-03 * Test
    B           12.00 EUR @@ 15.80 USD
    C

2012-01-04 * Test
    C           15.80 USD @ 0.63 GBP
    D"""

    result = ledger_runner(
        command="pricedb EUR",
        journal=journal,
    )

    expected_stdout = """P 2012/01/03 00:00:00 EUR 1.3166666667 USD"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_pricedb_2_372463(ledger_runner):
    """
    Source: cmd-pricedb.test
    Command: pricedb GBP
    """
    journal = """2012-01-01 * Opening balance
    A           10.00 GBP
    B

2012-01-02 * Test
    A           10.00 GBP @@ 12.00 EUR
    B

2012-01-03 * Test
    B           12.00 EUR @@ 15.80 USD
    C

2012-01-04 * Test
    C           15.80 USD @ 0.63 GBP
    D"""

    result = ledger_runner(
        command="pricedb GBP",
        journal=journal,
    )

    expected_stdout = """P 2012/01/02 00:00:00 GBP 1.20 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_pricedb_3_2a2dda(ledger_runner):
    """
    Source: cmd-pricedb.test
    Command: pricedb USD
    """
    journal = """2012-01-01 * Opening balance
    A           10.00 GBP
    B

2012-01-02 * Test
    A           10.00 GBP @@ 12.00 EUR
    B

2012-01-03 * Test
    B           12.00 EUR @@ 15.80 USD
    C

2012-01-04 * Test
    C           15.80 USD @ 0.63 GBP
    D"""

    result = ledger_runner(
        command="pricedb USD",
        journal=journal,
    )

    expected_stdout = """P 2012/01/04 00:00:00 USD 0.63 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_pricedb_4_a62c02(ledger_runner):
    """
    Source: cmd-pricedb.test
    Command: pricedb U
    """
    journal = """2012-01-01 * Opening balance
    A           10.00 GBP
    B

2012-01-02 * Test
    A           10.00 GBP @@ 12.00 EUR
    B

2012-01-03 * Test
    B           12.00 EUR @@ 15.80 USD
    C

2012-01-04 * Test
    C           15.80 USD @ 0.63 GBP
    D"""

    result = ledger_runner(
        command="pricedb U",
        journal=journal,
    )

    expected_stdout = """P 2012/01/03 00:00:00 EUR 1.3166666667 USD
P 2012/01/04 00:00:00 USD 0.63 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_pricemap_0_241a2f(ledger_runner):
    """
    Source: cmd-pricemap.test
    Command: pricemap
    """
    journal = """P 2012-03-25 EUR 0.83 GBP
P 2012-03-25 EUR 1.32 $
P 2012-03-25 USD 0.75 EUR
P 2012-03-25 AAA $10.00

2012-03-23 * Test 1
    C               20.00 EUR @@ 16.71 GBP
    D

2012-03-24 * Test 2
    E               30.00 GBP
    F

2012-03-25 * Test 3
    G          1 AAA @ $10.00
    H"""

    result = ledger_runner(
        command="pricemap",
        journal=journal,
    )

    expected_stdout = """graph G {
0[label=""];
1[label="s"];
2[label="%"];
3[label="m"];
4[label="h"];
5[label="GBP"];
6[label="EUR"];
7[label="$"];
8[label="USD"];
9[label="AAA"];
6--5 ;
6--7 ;
8--6 ;
9--7 ;
}"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_prices_0_afae32(ledger_runner):
    """
    Source: cmd-prices.test
    Command: prices
    """
    journal = """2012-01-01 * Opening balance
    A           10.00 GBP
    B

2012-01-02 * Test
    A           10.00 GBP @@ 12.00 EUR
    B

2012-01-03 * Test
    B           12.00 EUR @@ 15.80 USD
    C

2012-01-04 * Test
    C           15.80 USD @ 0.63 GBP
    D"""

    result = ledger_runner(
        command="prices",
        journal=journal,
    )

    expected_stdout = """2012/01/02 GBP          1.20 EUR
2012/01/03 EUR      1.3166666667 USD
2012/01/04 USD          0.63 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_prices_1_1cd7a0(ledger_runner):
    """
    Source: cmd-prices.test
    Command: prices EUR
    """
    journal = """2012-01-01 * Opening balance
    A           10.00 GBP
    B

2012-01-02 * Test
    A           10.00 GBP @@ 12.00 EUR
    B

2012-01-03 * Test
    B           12.00 EUR @@ 15.80 USD
    C

2012-01-04 * Test
    C           15.80 USD @ 0.63 GBP
    D"""

    result = ledger_runner(
        command="prices EUR",
        journal=journal,
    )

    expected_stdout = """2012/01/03 EUR      1.3166666667 USD"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_prices_2_440c25(ledger_runner):
    """
    Source: cmd-prices.test
    Command: prices USD
    """
    journal = """2012-01-01 * Opening balance
    A           10.00 GBP
    B

2012-01-02 * Test
    A           10.00 GBP @@ 12.00 EUR
    B

2012-01-03 * Test
    B           12.00 EUR @@ 15.80 USD
    C

2012-01-04 * Test
    C           15.80 USD @ 0.63 GBP
    D"""

    result = ledger_runner(
        command="prices USD",
        journal=journal,
    )

    expected_stdout = """2012/01/04 USD          0.63 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_prices_3_055605(ledger_runner):
    """
    Source: cmd-prices.test
    Command: prices GBP
    """
    journal = """2012-01-01 * Opening balance
    A           10.00 GBP
    B

2012-01-02 * Test
    A           10.00 GBP @@ 12.00 EUR
    B

2012-01-03 * Test
    B           12.00 EUR @@ 15.80 USD
    C

2012-01-04 * Test
    C           15.80 USD @ 0.63 GBP
    D"""

    result = ledger_runner(
        command="prices GBP",
        journal=journal,
    )

    expected_stdout = """2012/01/02 GBP          1.20 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_prices_4_b95491(ledger_runner):
    """
    Source: cmd-prices.test
    Command: prices U
    """
    journal = """2012-01-01 * Opening balance
    A           10.00 GBP
    B

2012-01-02 * Test
    A           10.00 GBP @@ 12.00 EUR
    B

2012-01-03 * Test
    B           12.00 EUR @@ 15.80 USD
    C

2012-01-04 * Test
    C           15.80 USD @ 0.63 GBP
    D"""

    result = ledger_runner(
        command="prices U",
        journal=journal,
    )

    expected_stdout = """2012/01/03 EUR      1.3166666667 USD
2012/01/04 USD          0.63 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_print_0_d11534(ledger_runner):
    """
    Source: cmd-print.test
    Command: print --decimal-comma
    """
    journal = """2008/12/31 Market
   Expenses:Food           ($10,00 + $2,50)
   Assets:Cash"""

    result = ledger_runner(
        command="print --decimal-comma",
        journal=journal,
    )

    expected_stdout = """2008/12/31 Market
    Expenses:Food                       ($10,00 + $2,50)
    Assets:Cash"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_register_0_33c0ee(ledger_runner):
    """
    Source: cmd-register.test
    Command: reg
    """
    journal = """2012-01-10 * Phone expense on holidays
    Expenses:Phone            12.00 EUR @@ 10.00 GBP
    Assets:Cash              -10.00 GBP

2012-01-31 * Rent expense
    Expenses:Rent            550.00 GBP
    Assets:Cash             -550.00 GBP

2012-02-01 * Buy AAA
    Assets:Investment             1 AAA @ 10.00 GBP
    Assets:Cash              -10.00 GBP"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """12-Jan-10 Phone expense on ho.. Expenses:Phone            12.00 EUR    12.00 EUR
                                Assets:Cash              -10.00 GBP    12.00 EUR
                                                                      -10.00 GBP
12-Jan-31 Rent expense          Expenses:Rent            550.00 GBP    12.00 EUR
                                                                      540.00 GBP
                                Assets:Cash             -550.00 GBP    12.00 EUR
                                                                      -10.00 GBP
12-Feb-01 Buy AAA               Assets:Investment             1 AAA        1 AAA
                                                                       12.00 EUR
                                                                      -10.00 GBP
                                Assets:Cash              -10.00 GBP        1 AAA
                                                                       12.00 EUR
                                                                      -20.00 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_register_1_1ca2f2(ledger_runner):
    """
    Source: cmd-register.test
    Command: r :inve
    """
    journal = """2012-01-10 * Phone expense on holidays
    Expenses:Phone            12.00 EUR @@ 10.00 GBP
    Assets:Cash              -10.00 GBP

2012-01-31 * Rent expense
    Expenses:Rent            550.00 GBP
    Assets:Cash             -550.00 GBP

2012-02-01 * Buy AAA
    Assets:Investment             1 AAA @ 10.00 GBP
    Assets:Cash              -10.00 GBP"""

    result = ledger_runner(
        command="r :inve",
        journal=journal,
    )

    expected_stdout = """12-Feb-01 Buy AAA               Assets:Investment             1 AAA        1 AAA"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_register_2_9da30b(ledger_runner):
    """
    Source: cmd-register.test
    Command: reg :inve
    """
    journal = """2012-01-10 * Phone expense on holidays
    Expenses:Phone            12.00 EUR @@ 10.00 GBP
    Assets:Cash              -10.00 GBP

2012-01-31 * Rent expense
    Expenses:Rent            550.00 GBP
    Assets:Cash             -550.00 GBP

2012-02-01 * Buy AAA
    Assets:Investment             1 AAA @ 10.00 GBP
    Assets:Cash              -10.00 GBP"""

    result = ledger_runner(
        command="reg :inve",
        journal=journal,
    )

    expected_stdout = """12-Feb-01 Buy AAA               Assets:Investment             1 AAA        1 AAA"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_register_3_55ef06(ledger_runner):
    """
    Source: cmd-register.test
    Command: register :inve
    """
    journal = """2012-01-10 * Phone expense on holidays
    Expenses:Phone            12.00 EUR @@ 10.00 GBP
    Assets:Cash              -10.00 GBP

2012-01-31 * Rent expense
    Expenses:Rent            550.00 GBP
    Assets:Cash             -550.00 GBP

2012-02-01 * Buy AAA
    Assets:Investment             1 AAA @ 10.00 GBP
    Assets:Cash              -10.00 GBP"""

    result = ledger_runner(
        command="register :inve",
        journal=journal,
    )

    expected_stdout = """12-Feb-01 Buy AAA               Assets:Investment             1 AAA        1 AAA"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_script_0_0fc2e3(ledger_runner):
    """
    Source: cmd-script.test
    Command: eval 'foo(w, u)=(z=w+u;z*2); (a=1 + 1; foo(10, 15))'
    """
    journal = """"""

    result = ledger_runner(
        command="eval 'foo(w, u)=(z=w+u;z*2); (a=1 + 1; foo(10, 15))'",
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


def test_baseline_cmd_script_1_af90d7(ledger_runner):
    """
    Source: cmd-script.test
    Command: eval 'foo(x, y, z)=print(x, y, z); bar(x)=x; foo(1, 2, 3); bar(3)'
    """
    journal = """"""

    result = ledger_runner(
        command="eval 'foo(x, y, z)=print(x, y, z); bar(x)=x; foo(1, 2, 3); bar(3)'",
        journal=journal,
    )

    expected_stdout = """123
3"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_script_2_58f85f(ledger_runner):
    """
    Source: cmd-script.test
    Command: eval 'total_expr=$100;amount_expr=$15;x=total_expr;x=x/5;x=amount_expr-x*5;x'
    """
    journal = """"""

    result = ledger_runner(
        command="eval 'total_expr=$100;amount_expr=$15;x=total_expr;x=x/5;x=amount_expr-x*5;x'",
        journal=journal,
    )

    expected_stdout = """$-85"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_script_3_844b2e(ledger_runner):
    """
    Source: cmd-script.test
    Command: eval 'foo = x, y, z -> print(x, y, z); foo(1, 2, 3)'
    """
    journal = """"""

    result = ledger_runner(
        command="eval 'foo = x, y, z -> print(x, y, z); foo(1, 2, 3)'",
        journal=journal,
    )

    expected_stdout = """123
1"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_script_4_515ff6(ledger_runner):
    """
    Source: cmd-script.test
    Command: eval 'foo(x,y)=y(1, 2, 3);foo(amount_expr, (s,d,t -> t))'
    """
    journal = """"""

    result = ledger_runner(
        command="eval 'foo(x,y)=y(1, 2, 3);foo(amount_expr, (s,d,t -> t))'",
        journal=journal,
    )

    expected_stdout = """3"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_select_0_810cb5(ledger_runner):
    """
    Source: cmd-select.test
    Command: select "date, account, amount" from posts
    """
    journal = """2012-02-28 * Test 1
    E               20.00 EUR
    F

2012-02-29 * Test 2
    Test            10.01 EUR
    F

2012-03-24 Test 3
    C               30.00 EUR
    D

2012-03-25 (test) Test 4
    ; Payee: Test 5
    E               40.00 GBP
    F"""

    result = ledger_runner(
        command="select \"date, account, amount\" from posts",
        journal=journal,
    )

    expected_stdout = """12-Feb-28 E                                                           20.00 EUR
12-Feb-28 F                                                          -20.00 EUR
12-Feb-29 Test                                                        10.01 EUR
12-Feb-29 F                                                          -10.01 EUR
12-Mar-24 C                                                           30.00 EUR
12-Mar-24 D                                                          -30.00 EUR
12-Mar-25 E                                                           40.00 GBP
12-Mar-25 F                                                          -40.00 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_select_1_ea0b60(ledger_runner):
    """
    Source: cmd-select.test
    Command: select "date, account, amount from posts where account =~ /^e/"
    """
    journal = """2012-02-28 * Test 1
    E               20.00 EUR
    F

2012-02-29 * Test 2
    Test            10.01 EUR
    F

2012-03-24 Test 3
    C               30.00 EUR
    D

2012-03-25 (test) Test 4
    ; Payee: Test 5
    E               40.00 GBP
    F"""

    result = ledger_runner(
        command="select \"date, account, amount from posts where account =~ /^e/\"",
        journal=journal,
    )

    expected_stdout = """12-Feb-28 E                                                           20.00 EUR
12-Mar-25 E                                                           40.00 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_select_2_316768(ledger_runner):
    """
    Source: cmd-select.test
    Command: select "date, account, amount from posts where account =~ /e/"
    """
    journal = """2012-02-28 * Test 1
    E               20.00 EUR
    F

2012-02-29 * Test 2
    Test            10.01 EUR
    F

2012-03-24 Test 3
    C               30.00 EUR
    D

2012-03-25 (test) Test 4
    ; Payee: Test 5
    E               40.00 GBP
    F"""

    result = ledger_runner(
        command="select \"date, account, amount from posts where account =~ /e/\"",
        journal=journal,
    )

    expected_stdout = """12-Feb-28 E                                                           20.00 EUR
12-Feb-29 Test                                                        10.01 EUR
12-Mar-25 E                                                           40.00 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_select_3_592deb(ledger_runner):
    """
    Source: cmd-select.test
    Command: select "date, account, amount where account =~ /e/"
    """
    journal = """2012-02-28 * Test 1
    E               20.00 EUR
    F

2012-02-29 * Test 2
    Test            10.01 EUR
    F

2012-03-24 Test 3
    C               30.00 EUR
    D

2012-03-25 (test) Test 4
    ; Payee: Test 5
    E               40.00 GBP
    F"""

    result = ledger_runner(
        command="select \"date, account, amount where account =~ /e/\"",
        journal=journal,
    )

    expected_stdout = """12-Feb-28 E                                                           20.00 EUR
12-Feb-29 Test                                                        10.01 EUR
12-Mar-25 E                                                           40.00 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_select_4_f3ca28(ledger_runner):
    """
    Source: cmd-select.test
    Command: select "date, payee, amount from posts where account =~ /e/ and commodity =~ /GB
    """
    journal = """2012-02-28 * Test 1
    E               20.00 EUR
    F

2012-02-29 * Test 2
    Test            10.01 EUR
    F

2012-03-24 Test 3
    C               30.00 EUR
    D

2012-03-25 (test) Test 4
    ; Payee: Test 5
    E               40.00 GBP
    F"""

    result = ledger_runner(
        command="select \"date, payee, amount from posts where account =~ /e/ and commodity =~ /GBP/\"",
        journal=journal,
    )

    expected_stdout = """12-Mar-25 Test 5                                                      40.00 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_select_5_1a3410(ledger_runner):
    """
    Source: cmd-select.test
    Command: select "date, payee, amount * 2 from posts where account =~ /e/ and commodity =~
    """
    journal = """2012-02-28 * Test 1
    E               20.00 EUR
    F

2012-02-29 * Test 2
    Test            10.01 EUR
    F

2012-03-24 Test 3
    C               30.00 EUR
    D

2012-03-25 (test) Test 4
    ; Payee: Test 5
    E               40.00 GBP
    F"""

    result = ledger_runner(
        command="select \"date, payee, amount * 2 from posts where account =~ /e/ and commodity =~ /GBP/\"",
        journal=journal,
    )

    expected_stdout = """12-Mar-25 Test 5                                                      80.00 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_select_6_b2a94c(ledger_runner):
    """
    Source: cmd-select.test
    Command: select "date, code, amount from posts where account =~ /e/ and commodity =~ /GBP
    """
    journal = """2012-02-28 * Test 1
    E               20.00 EUR
    F

2012-02-29 * Test 2
    Test            10.01 EUR
    F

2012-03-24 Test 3
    C               30.00 EUR
    D

2012-03-25 (test) Test 4
    ; Payee: Test 5
    E               40.00 GBP
    F"""

    result = ledger_runner(
        command="select \"date, code, amount from posts where account =~ /e/ and commodity =~ /GBP/\"",
        journal=journal,
    )

    expected_stdout = """12-Mar-25 test          40.00 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_select_7_428e54(ledger_runner):
    """
    Source: cmd-select.test
    Command: select "date, code * 2, amount from posts where account =~ /e/ and commodity =~ 
    """
    journal = """2012-02-28 * Test 1
    E               20.00 EUR
    F

2012-02-29 * Test 2
    Test            10.01 EUR
    F

2012-03-24 Test 3
    C               30.00 EUR
    D

2012-03-25 (test) Test 4
    ; Payee: Test 5
    E               40.00 GBP
    F"""

    result = ledger_runner(
        command="select \"date, code * 2, amount from posts where account =~ /e/ and commodity =~ /GBP/\"",
        journal=journal,
    )

    expected_stdout = """12-Mar-25 testtest      40.00 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_source_0_36cd38(ledger_runner):
    """
    Source: cmd-source.test
    Command: source
    """
    journal = """~ xxx

2012-02-28 * Test
    E               30.00 EUR
    F
    G

2012-03-24 Test
    C               30.00 EUR
    D
    C

2012/03/xx
    E               30.00 EUR
    F

2012-03-25 * Test
    G               AAA
    H

2012-03-26 * Test
    I             1,00.00 EUR
    J             -100.00 EUR

2012-03-27 * Test
    K              100.00 EUR
    L             -200.00 EUR"""

    result = ledger_runner(
        command="source",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 7

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_stats_0_365363(ledger_runner):
    """
    Source: cmd-stats.test
    Command: stats --now "2012-03-31"
    """
    journal = """2012-02-28 * Test
    E               30.00 EUR
    F

2012-02-29 * Test
    E               30.00 EUR
    F

2012-03-24 Test
    A               30.00 EUR
    B"""

    result = ledger_runner(
        command="stats --now \"2012-03-31\"",
        journal=journal,
    )

    expected_stdout = """Time period: 12-Feb-28 to 12-Mar-24 (25 days)

  Files these postings came from:
    $sourcepath/test/baseline/cmd-stats.test

  Unique payees:               1
  Unique accounts:             4

  Number of postings:          6 (0.24 per day)
  Uncleared postings:          2

  Days since last post:        7
  Posts in last 7 days:        2
  Posts in last 30 days:       2
  Posts seen this month:       2"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_stats1_0_97759c(ledger_runner):
    """
    Source: cmd-stats1.test
    Command: stats --now "2023-02-06"
    """
    journal = """= /^Income:/
    (Liabilities:Tithe)                   0.10

~ Monthly
    Income:Interest:Bank Interest     -$960.00
    Equity"""

    result = ledger_runner(
        command="stats --now \"2023-02-06\"",
        journal=journal,
    )

    expected_stdout = """Time period: 23-Feb-06 to 23-Feb-06 (0 days)

  Files these postings came from:
    $FILE

  Unique payees:               1
  Unique accounts:             1

  Number of postings:          1 (inf per day)
  Uncleared postings:          1

  Days since last post:        0
  Posts in last 7 days:        1
  Posts in last 30 days:       1
  Posts seen this month:       1"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_tags_0_d57ac4(ledger_runner):
    """
    Source: cmd-tags.test
    Command: tags
    """
    journal = """2014-01-01 * Test 1
    A          $10 ; :bar:
    B              ; :foo:

2014-01-02 * Test 2
    A          $10 ; :a:
    B

2014-01-03 * Test 3
    A          $10
    B              ; :b:

2014-01-03 * Test 4
    ; :xxx:
    A          $10
    B

2014-01-03 * Test 5
    A          $10 ; a: aaa
    B

2014-02-04 * Test 6
    A          $10 ; a: aaa
    B

2014-01-01 * Test 7
    A          $10
    B              ; b: bbb"""

    result = ledger_runner(
        command="tags",
        journal=journal,
    )

    expected_stdout = """a
b
bar
foo
xxx"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_tags_1_482e61(ledger_runner):
    """
    Source: cmd-tags.test
    Command: tags --values
    """
    journal = """2014-01-01 * Test 1
    A          $10 ; :bar:
    B              ; :foo:

2014-01-02 * Test 2
    A          $10 ; :a:
    B

2014-01-03 * Test 3
    A          $10
    B              ; :b:

2014-01-03 * Test 4
    ; :xxx:
    A          $10
    B

2014-01-03 * Test 5
    A          $10 ; a: aaa
    B

2014-02-04 * Test 6
    A          $10 ; a: aaa
    B

2014-01-01 * Test 7
    A          $10
    B              ; b: bbb"""

    result = ledger_runner(
        command="tags --values",
        journal=journal,
    )

    expected_stdout = """a
a: aaa
b
b: bbb
bar
foo
xxx"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_tags_2_1ebf34(ledger_runner):
    """
    Source: cmd-tags.test
    Command: tags --values --count
    """
    journal = """2014-01-01 * Test 1
    A          $10 ; :bar:
    B              ; :foo:

2014-01-02 * Test 2
    A          $10 ; :a:
    B

2014-01-03 * Test 3
    A          $10
    B              ; :b:

2014-01-03 * Test 4
    ; :xxx:
    A          $10
    B

2014-01-03 * Test 5
    A          $10 ; a: aaa
    B

2014-02-04 * Test 6
    A          $10 ; a: aaa
    B

2014-01-01 * Test 7
    A          $10
    B              ; b: bbb"""

    result = ledger_runner(
        command="tags --values --count",
        journal=journal,
    )

    expected_stdout = """1 a
2 a: aaa
1 b
1 b: bbb
1 bar
1 foo
2 xxx"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_xact_0_ecd9f8(ledger_runner):
    """
    Source: cmd-xact.test
    Command: --now 2012/03/25 xact "Test 1"
    """
    journal = """2012-03-23 * Test 1
    A                  $10.00
    B

2012-03-24 * Test 2
    ; Payee: Test 3
    C               20.00 EUR
    D

2012-03-25 * Test 4
    E               30.00 GBP
    F"""

    result = ledger_runner(
        command="--now 2012/03/25 xact \"Test 1\"",
        journal=journal,
    )

    expected_stdout = """2012/03/25 Test 1
    A                                         $10.00
    B"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_xact_1_8ed777(ledger_runner):
    """
    Source: cmd-xact.test
    Command: --now 2012/03/25 xact "Test 2"
    """
    journal = """2012-03-23 * Test 1
    A                  $10.00
    B

2012-03-24 * Test 2
    ; Payee: Test 3
    C               20.00 EUR
    D

2012-03-25 * Test 4
    E               30.00 GBP
    F"""

    result = ledger_runner(
        command="--now 2012/03/25 xact \"Test 2\"",
        journal=journal,
    )

    expected_stdout = """2012/03/25 Test 2
    C                                      20.00 EUR
    D"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_xact_2_ea9e47(ledger_runner):
    """
    Source: cmd-xact.test
    Command: --now 2012/03/25 xact "Test 3"
    """
    journal = """2012-03-23 * Test 1
    A                  $10.00
    B

2012-03-24 * Test 2
    ; Payee: Test 3
    C               20.00 EUR
    D

2012-03-25 * Test 4
    E               30.00 GBP
    F"""

    result = ledger_runner(
        command="--now 2012/03/25 xact \"Test 3\"",
        journal=journal,
    )

    expected_stdout = """2012/03/25 Test 4
    E                                      30.00 GBP
    F"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_xact_3_17f9b4(ledger_runner):
    """
    Source: cmd-xact.test
    Command: --now 2012/03/25 xact "Test 4"
    """
    journal = """2012-03-23 * Test 1
    A                  $10.00
    B

2012-03-24 * Test 2
    ; Payee: Test 3
    C               20.00 EUR
    D

2012-03-25 * Test 4
    E               30.00 GBP
    F"""

    result = ledger_runner(
        command="--now 2012/03/25 xact \"Test 4\"",
        journal=journal,
    )

    expected_stdout = """2012/03/25 Test 4
    E                                      30.00 GBP
    F"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_cmd_xact_4_6e4c01(ledger_runner):
    """
    Source: cmd-xact.test
    Command: xact no:such:account
    """
    journal = """2012-03-23 * Test 1
    A                  $10.00
    B

2012-03-24 * Test 2
    ; Payee: Test 3
    C               20.00 EUR
    D

2012-03-25 * Test 4
    E               30.00 GBP
    F"""

    result = ledger_runner(
        command="xact no:such:account",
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



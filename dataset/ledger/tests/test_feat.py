"""
Auto-generated merged tests from ledger test suite.
Category: Feature tests (annotations, balance assertions, etc.)
Test count: 10
"""


def test_baseline_feat_annotations_0_f7531e(ledger_runner):
    """
    Source: feat-annotations.test
    Command: print
    """
    journal = """2012-03-09 KFC
    Expenses:Food                10 CHIK @ $50
    Assets:Cash

2012-03-09 KFC
    Assets:Cash                  $75
    Expenses:Food                -10 CHIK {{$50}} @ $75
    Equity:Capital Gains         $-25

2012-03-09 KFC
    Expenses:Food                10 CHIK
    Assets:Cash                  $-50

2012-03-09 KFC
    Assets:Cash                  $75
    Expenses:Food                -10 CHIK {{$50}}
    Equity:Capital Gains         $-25"""

    result = ledger_runner(
        command="print",
        journal=journal,
    )

    expected_stdout = """2012/03/09 KFC
    Expenses:Food                            10 CHIK @ $50
    Assets:Cash

2012/03/09 KFC
    Assets:Cash                                  $75
    Expenses:Food                       -10 CHIK {$5} @ $75
    Equity:Capital Gains                        $-25

2012/03/09 KFC
    Expenses:Food                            10 CHIK
    Assets:Cash                                 $-50

2012/03/09 KFC
    Assets:Cash                                  $75
    Expenses:Food                       -10 CHIK {$5}
    Equity:Capital Gains                        $-25"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_feat_balance_assert_0_2069ca(ledger_runner):
    """
    Source: feat-balance_assert.test
    Command: balance
    """
    journal = """2012-01-01 Opening Balance
    Assets:Checking     $100
    Equity

2012-01-01 Reconciliation
    [Assets:Checking]    = $100"""

    result = ledger_runner(
        command="balance",
        journal=journal,
    )

    expected_stdout = """                $100  Assets:Checking
               $-100  Equity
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


def test_baseline_feat_balance_assert_off_0_ff9c63(ledger_runner):
    """
    Source: feat-balance_assert-off.test
    Command: bal
    """
    journal = """2014-05-01 * Opening balance
    Assets:Cash          $100
    Equity:Opening balance

2014-05-10 * Spend money
    Expenses:Foo          $10
    Assets:Cash          -$10 = $80"""

    result = ledger_runner(
        command="bal",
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


def test_baseline_feat_balance_assert_split_0_2069ca(ledger_runner):
    """
    Source: feat-balance_assert_split.test
    Command: balance
    """
    journal = """;; a.dat

2012-01-01 Test
    Expenses:Unknown        $100.00
    Liabilities:MasterCard

2012-01-02 Test
    Expenses:Unknown        $100.00
    Liabilities:MasterCard

2012-01-03 Test
    Expenses:Unknown        $100.00
    Liabilities:MasterCard

2012-01-04 Test
    ; UUID: foo
    Liabilities:MasterCard  $150.00 = $-150
    <Assets:Checking>

2012-01-04 Test
    ; UUID: bar
    Liabilities:MasterCard  $150.00 = $0
    <Assets:Checking>

2012-01-04 Test
    ; UUID: baz
    Liabilities:MasterCard  $150.00 = $150
    <Assets:Checking>

;; b.dat

2012-01-01 Test
    Assets:Checking         $150.00
    Income

2012-01-02 Test
    Assets:Checking         $150.00
    Income

2012-01-03 Test
    Assets:Checking         $150.00
    Income

2012-01-04 Test
    ; UUID: foo
    Liabilities:MasterCard  $150.00
    Assets:Checking        $-150.00 = $300.00

2012-01-04 Test
    ; UUID: bar
    Liabilities:MasterCard  $150.00
    Assets:Checking        $-150.00 = $150.00"""

    result = ledger_runner(
        command="balance",
        journal=journal,
    )

    expected_stdout = """             $300.00  Expenses:Unknown
            $-450.00  Income
             $150.00  Liabilities:MasterCard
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


def test_baseline_feat_balance_assignments_0_ff9c63(ledger_runner):
    """
    Source: feat-balance-assignments.test
    Command: bal
    """
    journal = """2009/01/01 Entry
    Assets:Cash                $10,000.00
    Equity:Opening Balances

2009/02/01 Entry
    Expenses:Cash                 $100.00
    Assets:Cash

2009/02/02 Entry
    Expenses:Cash                 $100.00
    Assets:Cash

2009/02/03 Entry
    Expenses:Cash                 $100.00
    Assets:Cash                  $-100.00 = $9,700.00

2009/02/04 Entry
    Expenses:Cash                 $100.00
    Assets:Cash                  $-100.00 = $9,600.00

2009/02/05 Entry
    Expenses:Cash                 $100.00
    Assets:Cash

2009/02/05 Entry
    Expenses:Cash
    Assets:Cash                         = ($4,000.00 + $100.00)"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """           $4,100.00  Assets:Cash
         $-10,000.00  Equity:Opening Balances
           $5,900.00  Expenses:Cash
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


def test_baseline_feat_check_0_ff9c63(ledger_runner):
    """
    Source: feat-check.test
    Command: bal
    """
    journal = """= /Checking/
  check account =~ /Foo/

2010-06-24 Sample
  Expenses:Food    $100
  Assets:Checking

check account("Assets:Checking").all(account =~ /Expense/)"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """               $-100  Assets:Checking
                $100  Expenses:Food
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


def test_baseline_feat_commodity_swap_0_2069ca(ledger_runner):
    """
    Source: feat-commodity_swap.test
    Command: balance
    """
    journal = """;; swap.ledger

2025-04-10 Coinbase
    Assets:Coinbase                              100 BTC @ $100
    Assets:Coinbase                      -$10,000.00

2025-04-11 Coinbase
    Assets:Coinbase                             -100 BTC {$100} @ $40
    Assets:Coinbase                        $4,000.00
    Expenses:Capital Loss                  $6,000.00

2025-04-12 Coinbase
    Assets:Coinbase                             -100 BTC {$100} @ 2 ETH {$40} [2025-04-12]
    Assets:Coinbase                              200 ETH {$40} [2025-04-12]
    Expenses:Capital Loss                  $2,000.00

2025-04-13 Coinbase
    Assets:Coinbase                             -200 ETH {$40} [2025-04-12] @ $50
    Assets:Coinbase                          $10,000
    Income:Capital Gain                   $-2,000.00"""

    result = ledger_runner(
        command="balance",
        journal=journal,
    )

    expected_stdout = """           $4,000.00
            -100 BTC  Assets:Coinbase
           $8,000.00  Expenses:Capital Loss
          $-2,000.00  Income:Capital Gain
--------------------
          $10,000.00
            -100 BTC"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_feat_convert_with_directives_0_edfee1(ledger_runner):
    """
    Source: feat-convert-with-directives.test
    Command: -f /dev/null convert test/baseline/feat-convert-with-directives.dat
    """
    journal = """account Expenses:Food
    payee KFC
    payee REWE

payee REWE
    alias REWE SAGT DANKE

# When reading csv file without directives:"""

    result = ledger_runner(
        command="-f /dev/null convert test/baseline/feat-convert-with-directives.dat",
        journal=journal,
    )

    expected_stdout = """2012/01/01 * KFC
    Expenses:Unknown                             $10
    Equity:Unknown

2012/01/02 * REWE SAGT DANKE  123454321
    Expenses:Unknown                             10€
    Equity:Unknown"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_feat_convert_with_directives_1_eb7016(ledger_runner):
    """
    Source: feat-convert-with-directives.test
    Command: --account "Assets:Cash" convert test/baseline/feat-convert-with-directives.dat
    """
    journal = """account Expenses:Food
    payee KFC
    payee REWE

payee REWE
    alias REWE SAGT DANKE

# When reading csv file without directives:"""

    result = ledger_runner(
        command="--account \"Assets:Cash\" convert test/baseline/feat-convert-with-directives.dat",
        journal=journal,
    )

    expected_stdout = """2012/01/01 * KFC
    Expenses:Food                                $10
    Assets:Cash

2012/01/02 * REWE
    Expenses:Food                                10€
    Assets:Cash"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_baseline_feat_fixated_prices_0_5f63e3(ledger_runner):
    """
    Source: feat-fixated-prices.test
    Command: reg -V gas
    """
    journal = """P 1989/01/15 12:00:00 GAL $3

1990/01/01 Payee
    Expenses:Gas                100 GAL {=$2}
    Liabilities:MasterCard        $-200

P 1990/01/15 12:00:00 GAL $3

1990/02/01 Payee
    Expenses:Gas                100 FOO {$2}
    Liabilities:MasterCard        $-200

P 1990/02/15 12:00:00 FOO $3

1990/02/20 Payee
    Expenses:Gas                100 FOO
    Liabilities:MasterCard"""

    result = ledger_runner(
        command="reg -V gas",
        journal=journal,
    )

    expected_stdout = """90-Jan-01 Payee                 Expenses:Gas                   $200         $200
90-Feb-01 Payee                 Expenses:Gas                   $200         $400
90-Feb-20 Payee                 <Adjustment>                   $100         $500
                                Expenses:Gas                   $300         $800"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"



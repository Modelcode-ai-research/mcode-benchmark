"""
Auto-generated merged tests from ledger test suite.
Category: Regression tests for specific issues and commits
Test count: 388
"""


def test_regress_012adb60_0_fcb245(ledger_runner):
    """
    Source: 012ADB60.test
    Command: equity -e 2006
    """
    journal = """2005/01/03 * Pay Credit card
    Liabilities:CredCard    $1,000.00  ; Electronic/ACH Debit
    Assets:Current:Checking  ; Electronic/ACH Debit
    (Virtualaccount)        $1,000.00

2006/01/03 Gift shop
    Expenses:Gifts                          $46.50   
    * Liabilities:CredCard

2006/01/03 Bike shop
    Expenses:Misc               $199.00
    * Liabilities:CredCard
    (testvirtual)                          $184.72

2006/01/04 Store
    Expenses:Misc                           $49.95
    * Liabilities:CredCard"""

    result = ledger_runner(
        command="equity -e 2006",
        journal=journal,
    )

    expected_stdout = """2005/01/03 Opening Balances
    Assets:Current:Checking               $-1,000.00
    Liabilities:CredCard                   $1,000.00
    (Virtualaccount)                       $1,000.00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_0161eb1e_0_33c0ee(ledger_runner):
    """
    Source: 0161EB1E.test
    Command: reg
    """
    journal = """bucket Assets:Checking
2011/04/25 Tom's Used Cars
  Auto                    $ 5,500.00
  ; :nobudget:

A Assets:Checking
2011/04/27 Book Store
  Books                       $20.00"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """11-Apr-25 Tom's Used Cars       Auto                     $ 5,500.00   $ 5,500.00
                                Assets:Checking         $ -5,500.00            0
11-Apr-27 Book Store            Books                       $ 20.00      $ 20.00
                                Assets:Checking            $ -20.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_04c5e1ca_0_33c0ee(ledger_runner):
    """
    Source: 04C5E1CA.test
    Command: reg
    """
    journal = """2009/04/04 CS Club Sign
 Expenses:School:CS Club:Home Depot:4" Brush   2 @ $3.97
 Liabilities:Mastercard

2009/04/04 CS Club Sign
 Expenses:School:CS Club:Home Depot:4" Brush   (2 * $3.97)
 Liabilities:Mastercard"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """09-Apr-04 CS Club Sign          Ex:Sc:CS:Home:4" Brush            2            2
                                Liabilities:Mastercard       $-7.94            2
                                                                          $-7.94
09-Apr-04 CS Club Sign          Ex:Sc:CS:Home:4" Brush        $7.94            2
                                Liabilities:Mastercard       $-7.94            2
                                                                          $-7.94"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_04d86cd0_0_ff9c63(ledger_runner):
    """
    Source: 04D86CD0.test
    Command: bal
    """
    journal = """; Test for invalid option embedded in journal

--foo"""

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


def test_regress_0ca014f9_0_ff9c63(ledger_runner):
    """
    Source: 0CA014F9.test
    Command: bal
    """
    journal = """2007/02/02 RD VMMXX
    Assets:Investments:Vanguard:VMMXX  0.350 VMMXX @ $1.00
    Income:Dividends:Vanguard:VMMXX        $-0.35"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """         0.350 VMMXX  Assets:Investments:Vanguard:VMMXX
              $-0.35  Income:Dividends:Vanguard:VMMXX
--------------------
              $-0.35
         0.350 VMMXX"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_0dddebc0_0_cf9671(ledger_runner):
    """
    Source: 0DDDEBC0.test
    Command: -f /dev/null --input-date-format '%m/%d/%Y' convert test/regress/0DDDEBC0.dat
    """
    journal = """"""

    result = ledger_runner(
        command="-f /dev/null --input-date-format '%m/%d/%Y' convert test/regress/0DDDEBC0.dat",
        journal=journal,
    )

    expected_stdout = """2011/12/12=2011/12/13 * 
    Expenses:Unknown                             $10
    Equity:Unknown

2011/12/12 * 
    Expenses:Unknown                             $20
    Equity:Unknown"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1038_1_0_3d8755(ledger_runner):
    """
    Source: 1038_1.test
    Command: reg --now 2014-05-14 -p 'this month'
    """
    journal = """Y2014

04/13 Bank
    Expenses:Loan          $400
    Assets:Cash

05/13 Bug 1038 Test
    Expenses:Some:Account  $500
    Assets:Cash

06/13 Landlord
    Expenses:Rent          $600
    Assets:Cash"""

    result = ledger_runner(
        command="reg --now 2014-05-14 -p 'this month'",
        journal=journal,
    )

    expected_stdout = """14-May-13 Bug 1038 Test         Expenses:Some:Account          $500         $500
                                Assets:Cash                   $-500            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1038_2_0_3d8755(ledger_runner):
    """
    Source: 1038_2.test
    Command: reg --now 2014-05-14 -p 'this month'
    """
    journal = """year 2014

04/13 Bank
    Expenses:Loan          $400
    Assets:Cash

05/13 Bug 1038 Test
    Expenses:Some:Account  $500
    Assets:Cash

06/13 Landlord
    Expenses:Rent          $600
    Assets:Cash"""

    result = ledger_runner(
        command="reg --now 2014-05-14 -p 'this month'",
        journal=journal,
    )

    expected_stdout = """14-May-13 Bug 1038 Test         Expenses:Some:Account          $500         $500
                                Assets:Cash                   $-500            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1038_3_0_3d8755(ledger_runner):
    """
    Source: 1038_3.test
    Command: reg --now 2014-05-14 -p 'this month'
    """
    journal = """apply year 2014

04/13 Bank
    Expenses:Loan          $400
    Assets:Cash

05/13 Bug 1038 Test
    Expenses:Some:Account  $500
    Assets:Cash

06/13 Landlord
    Expenses:Rent          $600
    Assets:Cash

end apply"""

    result = ledger_runner(
        command="reg --now 2014-05-14 -p 'this month'",
        journal=journal,
    )

    expected_stdout = """14-May-13 Bug 1038 Test         Expenses:Some:Account          $500         $500
                                Assets:Cash                   $-500            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1046_0_f7531e(ledger_runner):
    """
    Source: 1046.test
    Command: print
    """
    journal = """2014-05-01 * Test 1
    A                  1.00 GBP (@) 1.23 EUR
    B                 -1.23 EUR

2014-05-02 * Test 2
    A                  1.00 GBP (@@) 1.23 EUR
    B                 -1.23 EUR

2014-05-03 * Test 3
    A                  1.00 GBP @ 1.23 EUR
    B                 -1.23 EUR

2014-05-04 * Test 4
    A                  1.00 GBP @@ 1.23 EUR
    B                 -1.23 EUR"""

    result = ledger_runner(
        command="print",
        journal=journal,
    )

    expected_stdout = """2014/05/01 * Test 1
    A                                       1.00 GBP (@) 1.23 EUR
    B                                      -1.23 EUR

2014/05/02 * Test 2
    A                                       1.00 GBP (@@) 1.23 EUR
    B                                      -1.23 EUR

2014/05/03 * Test 3
    A                                       1.00 GBP @ 1.23 EUR
    B                                      -1.23 EUR

2014/05/04 * Test 4
    A                                       1.00 GBP @@ 1.23 EUR
    B                                      -1.23 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1050_0_ff9c63(ledger_runner):
    """
    Source: 1050.test
    Command: bal
    """
    journal = """D $1000.00
D £1000.00
D €1000.00
D 1000.00 EUR

2014-06-05 * Test
  A             2 EUR @$1.37
  C

2014-06-05 * Test
  A             2 EUR @@£1.62
  C

2014-06-05 * Test
  A             2 EUR (@)€1.00
  C

2014-06-05 * Test
  A             2 EUR (@@)€2.00
  C"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """            8.00 EUR  A
              $-2.74
              £-1.62
              €-4.00  C
--------------------
              $-2.74
            8.00 EUR
              £-1.62
              €-4.00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1050_1_31efff(ledger_runner):
    """
    Source: 1050.test
    Command: pricedb
    """
    journal = """D $1000.00
D £1000.00
D €1000.00
D 1000.00 EUR

2014-06-05 * Test
  A             2 EUR @$1.37
  C

2014-06-05 * Test
  A             2 EUR @@£1.62
  C

2014-06-05 * Test
  A             2 EUR (@)€1.00
  C

2014-06-05 * Test
  A             2 EUR (@@)€2.00
  C"""

    result = ledger_runner(
        command="pricedb",
        journal=journal,
    )

    expected_stdout = """P 2014/06/05 00:00:00 EUR $1.37
P 2014/06/05 00:00:00 EUR £0.81"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1055_0_ff9c63(ledger_runner):
    """
    Source: 1055.test
    Command: bal
    """
    journal = """2011-01-01 * Opening balance
    Assets:Broker                           250.00 GBP = 250.00 GBP
    Equity:Opening balance                 -250.00 GBP

2011-02-01 * Buy 1 AAA for 10.00 GBP
    Assets:Broker                                1 AAA = 1 AAA
    Assets:Broker                           -10.00 GBP

2011-03-01 * Buy 1 AAA for 10.00 GBP
    Assets:Broker                                1 AAA = 2 AAA
    Assets:Broker                           -10.00 GBP

2011-04-01 * Buy 1 BBB for 15.00 GBP
    Assets:Broker                                1 BBB = 1 BBB
    Assets:Broker                           -15.00 GBP"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """               2 AAA
               1 BBB
          215.00 GBP  Assets:Broker
         -250.00 GBP  Equity:Opening balance
--------------------
               2 AAA
               1 BBB
          -35.00 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1057_0_ced99f(ledger_runner):
    """
    Source: 1057.test
    Command: --now=2014/06/27 emacs
    """
    journal = """2014/04/03 www.amazon.fr
    Dépense:Loisir:Ordi:Matériel            101,50 €  ; disque dur portable 2,5" 2000 Go
    Dépense:Maison:Service:Poste
    * Passif:Crédit:BanqueAccord           -171,63 €"""

    result = ledger_runner(
        command="--now=2014/06/27 emacs",
        journal=journal,
    )

    expected_stdout = """(("$sourcepath/test/regress/1057.test" 1 (21308 60112 0) nil "www.amazon.fr"
  (2 "Dépense:Loisir:Ordi:Matériel" "101,50 €" nil " disque dur portable 2,5\\" 2000 Go")
  (3 "Dépense:Maison:Service:Poste" "70,13 €" nil)
  (4 "Passif:Crédit:BanqueAccord" "-171,63 €" t)))"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1072_0_519160(ledger_runner):
    """
    Source: 1072.test
    Command: --input-date-format %d/%m/%y reg --begin 2/1/13
    """
    journal = """--input-date-format %d/%m/%y
--date-format %d/%m/%y

1/1/14 * Test
  A        $10
  B

12/1/14 * Test
  A        $20
  B"""

    result = ledger_runner(
        command="--input-date-format %d/%m/%y reg --begin 2/1/13",
        journal=journal,
    )

    expected_stdout = """01/01/14 Test                  A                                $10          $10
                               B                               $-10            0
12/01/14 Test                  A                                $20          $20
                               B                               $-20            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1072_1_426a77(ledger_runner):
    """
    Source: 1072.test
    Command: --input-date-format %d/%m/%y reg --begin 1/1/14
    """
    journal = """--input-date-format %d/%m/%y
--date-format %d/%m/%y

1/1/14 * Test
  A        $10
  B

12/1/14 * Test
  A        $20
  B"""

    result = ledger_runner(
        command="--input-date-format %d/%m/%y reg --begin 1/1/14",
        journal=journal,
    )

    expected_stdout = """01/01/14 Test                  A                                $10          $10
                               B                               $-10            0
12/01/14 Test                  A                                $20          $20
                               B                               $-20            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1072_2_204096(ledger_runner):
    """
    Source: 1072.test
    Command: --input-date-format %d/%m/%y reg --begin 2/1/14
    """
    journal = """--input-date-format %d/%m/%y
--date-format %d/%m/%y

1/1/14 * Test
  A        $10
  B

12/1/14 * Test
  A        $20
  B"""

    result = ledger_runner(
        command="--input-date-format %d/%m/%y reg --begin 2/1/14",
        journal=journal,
    )

    expected_stdout = """12/01/14 Test                  A                                $20          $20
                               B                               $-20            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1074_0_44758e(ledger_runner):
    """
    Source: 1074.test
    Command: --now 2012-02-03 reg -p "from june to july"
    """
    journal = """--input-date-format %Y-%m-%d
--date-format %Y-%m-%d

2011-06-01 * Jun 2011
    A                 $10
    B

2011-07-01 * Jul 2011
    A                 $10
    B

2011-08-01 * Aug 2011
    A                 $10
    B

2012-06-01 * Jun 2012
    A                 $10
    B

2012-07-01 * Jul 2012
    A                 $10
    B

2012-08-01 * Aug 2012
    A                 $10
    B

2013-06-01 * Jun 2013
    A                 $10
    B

2013-07-01 * Jul 2013
    A                 $10
    B

2013-08-01 * Aug 2013
    A                 $10
    B

2014-06-01 * Jun 2014
    A                 $10
    B

2014-07-01 * Jul 2014
    A                 $10
    B

2014-08-01 * Aug 2014
    A                 $10
    B

2015-06-01 * Jun 2015
    A                 $10
    B

2015-07-01 * Jul 2015
    A                 $10
    B

2015-08-01 * Aug 2015
    A                 $10
    B"""

    result = ledger_runner(
        command="--now 2012-02-03 reg -p \"from june to july\"",
        journal=journal,
    )

    expected_stdout = """2012-06-01 Jun 2012             A                               $10          $10
                                B                              $-10            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1074_1_1603bf(ledger_runner):
    """
    Source: 1074.test
    Command: --now 2013-02-03 reg -p "from june to july"
    """
    journal = """--input-date-format %Y-%m-%d
--date-format %Y-%m-%d

2011-06-01 * Jun 2011
    A                 $10
    B

2011-07-01 * Jul 2011
    A                 $10
    B

2011-08-01 * Aug 2011
    A                 $10
    B

2012-06-01 * Jun 2012
    A                 $10
    B

2012-07-01 * Jul 2012
    A                 $10
    B

2012-08-01 * Aug 2012
    A                 $10
    B

2013-06-01 * Jun 2013
    A                 $10
    B

2013-07-01 * Jul 2013
    A                 $10
    B

2013-08-01 * Aug 2013
    A                 $10
    B

2014-06-01 * Jun 2014
    A                 $10
    B

2014-07-01 * Jul 2014
    A                 $10
    B

2014-08-01 * Aug 2014
    A                 $10
    B

2015-06-01 * Jun 2015
    A                 $10
    B

2015-07-01 * Jul 2015
    A                 $10
    B

2015-08-01 * Aug 2015
    A                 $10
    B"""

    result = ledger_runner(
        command="--now 2013-02-03 reg -p \"from june to july\"",
        journal=journal,
    )

    expected_stdout = """2013-06-01 Jun 2013             A                               $10          $10
                                B                              $-10            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1074_2_980974(ledger_runner):
    """
    Source: 1074.test
    Command: --now 2014-02-03 reg -p "from june to july"
    """
    journal = """--input-date-format %Y-%m-%d
--date-format %Y-%m-%d

2011-06-01 * Jun 2011
    A                 $10
    B

2011-07-01 * Jul 2011
    A                 $10
    B

2011-08-01 * Aug 2011
    A                 $10
    B

2012-06-01 * Jun 2012
    A                 $10
    B

2012-07-01 * Jul 2012
    A                 $10
    B

2012-08-01 * Aug 2012
    A                 $10
    B

2013-06-01 * Jun 2013
    A                 $10
    B

2013-07-01 * Jul 2013
    A                 $10
    B

2013-08-01 * Aug 2013
    A                 $10
    B

2014-06-01 * Jun 2014
    A                 $10
    B

2014-07-01 * Jul 2014
    A                 $10
    B

2014-08-01 * Aug 2014
    A                 $10
    B

2015-06-01 * Jun 2015
    A                 $10
    B

2015-07-01 * Jul 2015
    A                 $10
    B

2015-08-01 * Aug 2015
    A                 $10
    B"""

    result = ledger_runner(
        command="--now 2014-02-03 reg -p \"from june to july\"",
        journal=journal,
    )

    expected_stdout = """2014-06-01 Jun 2014             A                               $10          $10
                                B                              $-10            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1074_3_54b049(ledger_runner):
    """
    Source: 1074.test
    Command: --now 2014-10-02 reg -p "from june to july"
    """
    journal = """--input-date-format %Y-%m-%d
--date-format %Y-%m-%d

2011-06-01 * Jun 2011
    A                 $10
    B

2011-07-01 * Jul 2011
    A                 $10
    B

2011-08-01 * Aug 2011
    A                 $10
    B

2012-06-01 * Jun 2012
    A                 $10
    B

2012-07-01 * Jul 2012
    A                 $10
    B

2012-08-01 * Aug 2012
    A                 $10
    B

2013-06-01 * Jun 2013
    A                 $10
    B

2013-07-01 * Jul 2013
    A                 $10
    B

2013-08-01 * Aug 2013
    A                 $10
    B

2014-06-01 * Jun 2014
    A                 $10
    B

2014-07-01 * Jul 2014
    A                 $10
    B

2014-08-01 * Aug 2014
    A                 $10
    B

2015-06-01 * Jun 2015
    A                 $10
    B

2015-07-01 * Jul 2015
    A                 $10
    B

2015-08-01 * Aug 2015
    A                 $10
    B"""

    result = ledger_runner(
        command="--now 2014-10-02 reg -p \"from june to july\"",
        journal=journal,
    )

    expected_stdout = """2014-06-01 Jun 2014             A                               $10          $10
                                B                              $-10            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1074_4_8b4601(ledger_runner):
    """
    Source: 1074.test
    Command: --now 2012-02-03 reg -p "from june to july 2014"
    """
    journal = """--input-date-format %Y-%m-%d
--date-format %Y-%m-%d

2011-06-01 * Jun 2011
    A                 $10
    B

2011-07-01 * Jul 2011
    A                 $10
    B

2011-08-01 * Aug 2011
    A                 $10
    B

2012-06-01 * Jun 2012
    A                 $10
    B

2012-07-01 * Jul 2012
    A                 $10
    B

2012-08-01 * Aug 2012
    A                 $10
    B

2013-06-01 * Jun 2013
    A                 $10
    B

2013-07-01 * Jul 2013
    A                 $10
    B

2013-08-01 * Aug 2013
    A                 $10
    B

2014-06-01 * Jun 2014
    A                 $10
    B

2014-07-01 * Jul 2014
    A                 $10
    B

2014-08-01 * Aug 2014
    A                 $10
    B

2015-06-01 * Jun 2015
    A                 $10
    B

2015-07-01 * Jul 2015
    A                 $10
    B

2015-08-01 * Aug 2015
    A                 $10
    B"""

    result = ledger_runner(
        command="--now 2012-02-03 reg -p \"from june to july 2014\"",
        journal=journal,
    )

    expected_stdout = """2012-06-01 Jun 2012             A                               $10          $10
                                B                              $-10            0
2012-07-01 Jul 2012             A                               $10          $10
                                B                              $-10            0
2012-08-01 Aug 2012             A                               $10          $10
                                B                              $-10            0
2013-06-01 Jun 2013             A                               $10          $10
                                B                              $-10            0
2013-07-01 Jul 2013             A                               $10          $10
                                B                              $-10            0
2013-08-01 Aug 2013             A                               $10          $10
                                B                              $-10            0
2014-06-01 Jun 2014             A                               $10          $10
                                B                              $-10            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1074_5_545830(ledger_runner):
    """
    Source: 1074.test
    Command: --now 2013-10-02 reg -p "from june to july 2014"
    """
    journal = """--input-date-format %Y-%m-%d
--date-format %Y-%m-%d

2011-06-01 * Jun 2011
    A                 $10
    B

2011-07-01 * Jul 2011
    A                 $10
    B

2011-08-01 * Aug 2011
    A                 $10
    B

2012-06-01 * Jun 2012
    A                 $10
    B

2012-07-01 * Jul 2012
    A                 $10
    B

2012-08-01 * Aug 2012
    A                 $10
    B

2013-06-01 * Jun 2013
    A                 $10
    B

2013-07-01 * Jul 2013
    A                 $10
    B

2013-08-01 * Aug 2013
    A                 $10
    B

2014-06-01 * Jun 2014
    A                 $10
    B

2014-07-01 * Jul 2014
    A                 $10
    B

2014-08-01 * Aug 2014
    A                 $10
    B

2015-06-01 * Jun 2015
    A                 $10
    B

2015-07-01 * Jul 2015
    A                 $10
    B

2015-08-01 * Aug 2015
    A                 $10
    B"""

    result = ledger_runner(
        command="--now 2013-10-02 reg -p \"from june to july 2014\"",
        journal=journal,
    )

    expected_stdout = """2013-06-01 Jun 2013             A                               $10          $10
                                B                              $-10            0
2013-07-01 Jul 2013             A                               $10          $10
                                B                              $-10            0
2013-08-01 Aug 2013             A                               $10          $10
                                B                              $-10            0
2014-06-01 Jun 2014             A                               $10          $10
                                B                              $-10            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1074_6_083527(ledger_runner):
    """
    Source: 1074.test
    Command: --now 2014-01-02 reg -p "from june to july 2014"
    """
    journal = """--input-date-format %Y-%m-%d
--date-format %Y-%m-%d

2011-06-01 * Jun 2011
    A                 $10
    B

2011-07-01 * Jul 2011
    A                 $10
    B

2011-08-01 * Aug 2011
    A                 $10
    B

2012-06-01 * Jun 2012
    A                 $10
    B

2012-07-01 * Jul 2012
    A                 $10
    B

2012-08-01 * Aug 2012
    A                 $10
    B

2013-06-01 * Jun 2013
    A                 $10
    B

2013-07-01 * Jul 2013
    A                 $10
    B

2013-08-01 * Aug 2013
    A                 $10
    B

2014-06-01 * Jun 2014
    A                 $10
    B

2014-07-01 * Jul 2014
    A                 $10
    B

2014-08-01 * Aug 2014
    A                 $10
    B

2015-06-01 * Jun 2015
    A                 $10
    B

2015-07-01 * Jul 2015
    A                 $10
    B

2015-08-01 * Aug 2015
    A                 $10
    B"""

    result = ledger_runner(
        command="--now 2014-01-02 reg -p \"from june to july 2014\"",
        journal=journal,
    )

    expected_stdout = """2014-06-01 Jun 2014             A                               $10          $10
                                B                              $-10            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1074_7_4b6b91(ledger_runner):
    """
    Source: 1074.test
    Command: --now 2014-10-02 reg -p "from june to july 2014"
    """
    journal = """--input-date-format %Y-%m-%d
--date-format %Y-%m-%d

2011-06-01 * Jun 2011
    A                 $10
    B

2011-07-01 * Jul 2011
    A                 $10
    B

2011-08-01 * Aug 2011
    A                 $10
    B

2012-06-01 * Jun 2012
    A                 $10
    B

2012-07-01 * Jul 2012
    A                 $10
    B

2012-08-01 * Aug 2012
    A                 $10
    B

2013-06-01 * Jun 2013
    A                 $10
    B

2013-07-01 * Jul 2013
    A                 $10
    B

2013-08-01 * Aug 2013
    A                 $10
    B

2014-06-01 * Jun 2014
    A                 $10
    B

2014-07-01 * Jul 2014
    A                 $10
    B

2014-08-01 * Aug 2014
    A                 $10
    B

2015-06-01 * Jun 2015
    A                 $10
    B

2015-07-01 * Jul 2015
    A                 $10
    B

2015-08-01 * Aug 2015
    A                 $10
    B"""

    result = ledger_runner(
        command="--now 2014-10-02 reg -p \"from june to july 2014\"",
        journal=journal,
    )

    expected_stdout = """2014-06-01 Jun 2014             A                               $10          $10
                                B                              $-10            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1074_8_b40a00(ledger_runner):
    """
    Source: 1074.test
    Command: --now 2012-02-03 reg -p "from june 2012 to july 2014"
    """
    journal = """--input-date-format %Y-%m-%d
--date-format %Y-%m-%d

2011-06-01 * Jun 2011
    A                 $10
    B

2011-07-01 * Jul 2011
    A                 $10
    B

2011-08-01 * Aug 2011
    A                 $10
    B

2012-06-01 * Jun 2012
    A                 $10
    B

2012-07-01 * Jul 2012
    A                 $10
    B

2012-08-01 * Aug 2012
    A                 $10
    B

2013-06-01 * Jun 2013
    A                 $10
    B

2013-07-01 * Jul 2013
    A                 $10
    B

2013-08-01 * Aug 2013
    A                 $10
    B

2014-06-01 * Jun 2014
    A                 $10
    B

2014-07-01 * Jul 2014
    A                 $10
    B

2014-08-01 * Aug 2014
    A                 $10
    B

2015-06-01 * Jun 2015
    A                 $10
    B

2015-07-01 * Jul 2015
    A                 $10
    B

2015-08-01 * Aug 2015
    A                 $10
    B"""

    result = ledger_runner(
        command="--now 2012-02-03 reg -p \"from june 2012 to july 2014\"",
        journal=journal,
    )

    expected_stdout = """2012-06-01 Jun 2012             A                               $10          $10
                                B                              $-10            0
2012-07-01 Jul 2012             A                               $10          $10
                                B                              $-10            0
2012-08-01 Aug 2012             A                               $10          $10
                                B                              $-10            0
2013-06-01 Jun 2013             A                               $10          $10
                                B                              $-10            0
2013-07-01 Jul 2013             A                               $10          $10
                                B                              $-10            0
2013-08-01 Aug 2013             A                               $10          $10
                                B                              $-10            0
2014-06-01 Jun 2014             A                               $10          $10
                                B                              $-10            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1074_9_68f92e(ledger_runner):
    """
    Source: 1074.test
    Command: --now 2012-02-03 reg -p "from june 2013 to july 2014"
    """
    journal = """--input-date-format %Y-%m-%d
--date-format %Y-%m-%d

2011-06-01 * Jun 2011
    A                 $10
    B

2011-07-01 * Jul 2011
    A                 $10
    B

2011-08-01 * Aug 2011
    A                 $10
    B

2012-06-01 * Jun 2012
    A                 $10
    B

2012-07-01 * Jul 2012
    A                 $10
    B

2012-08-01 * Aug 2012
    A                 $10
    B

2013-06-01 * Jun 2013
    A                 $10
    B

2013-07-01 * Jul 2013
    A                 $10
    B

2013-08-01 * Aug 2013
    A                 $10
    B

2014-06-01 * Jun 2014
    A                 $10
    B

2014-07-01 * Jul 2014
    A                 $10
    B

2014-08-01 * Aug 2014
    A                 $10
    B

2015-06-01 * Jun 2015
    A                 $10
    B

2015-07-01 * Jul 2015
    A                 $10
    B

2015-08-01 * Aug 2015
    A                 $10
    B"""

    result = ledger_runner(
        command="--now 2012-02-03 reg -p \"from june 2013 to july 2014\"",
        journal=journal,
    )

    expected_stdout = """2013-06-01 Jun 2013             A                               $10          $10
                                B                              $-10            0
2013-07-01 Jul 2013             A                               $10          $10
                                B                              $-10            0
2013-08-01 Aug 2013             A                               $10          $10
                                B                              $-10            0
2014-06-01 Jun 2014             A                               $10          $10
                                B                              $-10            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1074_10_075454(ledger_runner):
    """
    Source: 1074.test
    Command: --now 2015-02-03 reg -p "from june 2013 to july 2014"
    """
    journal = """--input-date-format %Y-%m-%d
--date-format %Y-%m-%d

2011-06-01 * Jun 2011
    A                 $10
    B

2011-07-01 * Jul 2011
    A                 $10
    B

2011-08-01 * Aug 2011
    A                 $10
    B

2012-06-01 * Jun 2012
    A                 $10
    B

2012-07-01 * Jul 2012
    A                 $10
    B

2012-08-01 * Aug 2012
    A                 $10
    B

2013-06-01 * Jun 2013
    A                 $10
    B

2013-07-01 * Jul 2013
    A                 $10
    B

2013-08-01 * Aug 2013
    A                 $10
    B

2014-06-01 * Jun 2014
    A                 $10
    B

2014-07-01 * Jul 2014
    A                 $10
    B

2014-08-01 * Aug 2014
    A                 $10
    B

2015-06-01 * Jun 2015
    A                 $10
    B

2015-07-01 * Jul 2015
    A                 $10
    B

2015-08-01 * Aug 2015
    A                 $10
    B"""

    result = ledger_runner(
        command="--now 2015-02-03 reg -p \"from june 2013 to july 2014\"",
        journal=journal,
    )

    expected_stdout = """2013-06-01 Jun 2013             A                               $10          $10
                                B                              $-10            0
2013-07-01 Jul 2013             A                               $10          $10
                                B                              $-10            0
2013-08-01 Aug 2013             A                               $10          $10
                                B                              $-10            0
2014-06-01 Jun 2014             A                               $10          $10
                                B                              $-10            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_10d19c11_0_d2c96c(ledger_runner):
    """
    Source: 10D19C11.test
    Command: -E bal liabilities
    """
    journal = """; Test for: ./ledger -f doc/sample.dat -E bal liab' shows the Assets account

= /^Expenses:Books/
  (Liabilities:Taxes)             -0.10

~ Monthly
  Assets:Bank:Checking          $500.00
  Income:Salary

2004/05/01 * Checking balance
  Assets:Bank:Checking        $1,000.00
  Equity:Opening Balances

2004/05/01 * Investment balance
  Assets:Brokerage              50 AAPL @ $30.00
  Equity:Opening Balances

2004/05/14 * Pay day
  Assets:Bank:Checking          $500.00
  Income:Salary

2004/05/27 Book Store
  Expenses:Books                 $20.00
  Liabilities:MasterCard

2004/05/27 (100) Credit card company
  Liabilities:MasterCard         $20.00
  Assets:Bank:Checking"""

    result = ledger_runner(
        command="-E bal liabilities",
        journal=journal,
    )

    expected_stdout = """              $-2.00  Liabilities
                   0    MasterCard
              $-2.00    Taxes
--------------------
              $-2.00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1102_0_6892ee(ledger_runner):
    """
    Source: 1102.test
    Command: -i /dev/null reg
    """
    journal = """2015/01/15 * Grocery Store
  Assets:Cash       ¤ -5,00
  Expenses:Food"""

    result = ledger_runner(
        command="-i /dev/null reg",
        journal=journal,
    )

    expected_stdout = """15-Jan-15 Grocery Store         Assets:Cash                 ¤ -5,00      ¤ -5,00
                                Expenses:Food                ¤ 5,00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1106_0_787181(ledger_runner):
    """
    Source: 1106.test
    Command: -F "»%(trim(' 	Trimmed 	 '))«\n" reg expenses
    """
    journal = """2015/01/20 Payee
  Assets:Cash      ¤ 12,34
  Expenses:Food"""

    result = ledger_runner(
        command="-F \"»%(trim(' 	Trimmed 	 '))«\\n\" reg expenses",
        journal=journal,
    )

    expected_stdout = """»Trimmed«"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1106_1_48b671(ledger_runner):
    """
    Source: 1106.test
    Command: -F "»%(trim('Trimmed'))«\n" reg expenses
    """
    journal = """2015/01/20 Payee
  Assets:Cash      ¤ 12,34
  Expenses:Food"""

    result = ledger_runner(
        command="-F \"»%(trim('Trimmed'))«\\n\" reg expenses",
        journal=journal,
    )

    expected_stdout = """»Trimmed«"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1127_0_06ebea(ledger_runner):
    """
    Source: 1127.test
    Command: bal Foo
    """
    journal = """; Test that automated transactions are added to accounts soon enough
; for assertions to work.

= expr account =~ /^Assets/
    (Foo)                            1

2018-06-09 Something
    Assets                           $100
    Equity

2018-06-09 Assert amount added by automated transaction
    [Foo]                            = $100"""

    result = ledger_runner(
        command="bal Foo",
        journal=journal,
    )

    expected_stdout = """                $100  Foo"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1132_0_ff9c63(ledger_runner):
    """
    Source: 1132.test
    Command: bal
    """
    journal = """1994/09/02=1994/08/25 * Joe 
    Actif:Courant:BnpCc                     126,00 F
    Actif:Remboursement:Autre              -126,00 F = 0,00 F

1994/10/20=1994/08/25 * (3551465) Bill 
    Actif:Remboursement:Autre               126,00 F
    Actif:Courant:BnpCc"""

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


def test_regress_1144_0_64bd15(ledger_runner):
    """
    Source: 1144.test
    Command: print --date-format '%Y-%d-%m'
    """
    journal = """2015-10-20=2015-10-19 Test
    Account1                                       2 EUR
    Account2

2015-10-20=2015-10-21 Test
    Account1                                       2 EUR
    Account2"""

    result = ledger_runner(
        command="print --date-format '%Y-%d-%m'",
        journal=journal,
    )

    expected_stdout = """2015-20-10=2015-19-10 Test
    Account1                                   2 EUR
    Account2

2015-20-10=2015-21-10 Test
    Account1                                   2 EUR
    Account2"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1144_1_f7531e(ledger_runner):
    """
    Source: 1144.test
    Command: print
    """
    journal = """2015-10-20=2015-10-19 Test
    Account1                                       2 EUR
    Account2

2015-10-20=2015-10-21 Test
    Account1                                       2 EUR
    Account2"""

    result = ledger_runner(
        command="print",
        journal=journal,
    )

    expected_stdout = """2015/10/20=2015/10/19 Test
    Account1                                   2 EUR
    Account2

2015/10/20=2015/10/21 Test
    Account1                                   2 EUR
    Account2"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1147_a_0_ff9c63(ledger_runner):
    """
    Source: 1147-a.test
    Command: bal
    """
    journal = """2000/01/01 Pre-transaction balance
    A  $5.00 = $0.00
    B"""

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


def test_regress_1147_b_0_ff9c63(ledger_runner):
    """
    Source: 1147-b.test
    Command: bal
    """
    journal = """2000/01/01 Post-transaction balance
	A  $5.00 = $5.00
	B"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """               $5.00  A
              $-5.00  B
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


def test_regress_1159_0_c0d6aa(ledger_runner):
    """
    Source: 1159.test
    Command: reg -p "every 12 months from 2001/04/01"
    """
    journal = """2003/09/13 a payee ; sat
    A  $100.00
    B

2003/09/14 a payee ; mon
    A  $100.00
    B
    
2004/10/15 a payee ; fri
    A  $50.00
    B

2004/10/19 a payee ; tue
    A  $50.00
    B

;sun first day of month"""

    result = ledger_runner(
        command="reg -p \"every 12 months from 2001/04/01\"",
        journal=journal,
    )

    expected_stdout = """03-Apr-01 - 04-Mar-31           A                           $200.00      $200.00
                                B                          $-200.00            0
04-Apr-01 - 05-Mar-31           A                           $100.00      $100.00
                                B                          $-100.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1159_1_4430eb(ledger_runner):
    """
    Source: 1159.test
    Command: reg -p 'every 12 months'
    """
    journal = """2003/09/13 a payee ; sat
    A  $100.00
    B

2003/09/14 a payee ; mon
    A  $100.00
    B
    
2004/10/15 a payee ; fri
    A  $50.00
    B

2004/10/19 a payee ; tue
    A  $50.00
    B

;sun first day of month"""

    result = ledger_runner(
        command="reg -p 'every 12 months'",
        journal=journal,
    )

    expected_stdout = """03-Sep-01 - 04-Aug-31           A                           $200.00      $200.00
                                B                          $-200.00            0
04-Sep-01 - 05-Aug-31           A                           $100.00      $100.00
                                B                          $-100.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1176_0_0a7b7e(ledger_runner):
    """
    Source: 1176.test
    Command: reg --time-colon
    """
    journal = """2016-01-01 Employer
        Me   -5400s
        Them  5400s
2016-01-01 Employer
        Me   -3600s
        Them  3600s
2016-01-02 Employer
        Me   -1800s
        Them  1800s
2016-01-02 Employer
        Me   -30s
        Them  30s"""

    result = ledger_runner(
        command="reg --time-colon",
        journal=journal,
    )

    expected_stdout = """16-Jan-01 Employer              Me                           -1:30h       -1:30h
                                Them                          1:30h            0
16-Jan-01 Employer              Me                           -1:00h       -1:00h
                                Them                          1:00h            0
16-Jan-02 Employer              Me                           -30:0m       -30:0m
                                Them                          30:0m            0
16-Jan-02 Employer              Me                             -30s         -30s
                                Them                            30s            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1182_1_0_ff9c63(ledger_runner):
    """
    Source: 1182_1.test
    Command: bal
    """
    journal = """=
2000/01/01 Test
    A  $1.00
	B"""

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


def test_regress_1182_2_0_ff9c63(ledger_runner):
    """
    Source: 1182_2.test
    Command: bal
    """
    journal = """2000/01/01 Test
    A  $1.00
	B

============

2000/01/02 Test
    A  $1.00
	B"""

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


def test_regress_1187_1_0_ff9c63(ledger_runner):
    """
    Source: 1187_1.test
    Command: bal
    """
    journal = """2006/08/17 * Au Bon Bec
    Dépense:Alimentation:Restaurant      100,00 €
    Passif:Crédit:Banque

2006/08/20 * Retrait
    Dépense:Liquide                       60,00 €
    Passif:Crédit:Banque                 -60,00 €
    Passif:Crédit:Banque                  60,00 € = -100,00 €
    Actif:Courant:Cc                     -60,00 €"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """            -60,00 €  Actif:Courant:Cc
            160,00 €  Dépense
            100,00 €    Alimentation:Restaurant
             60,00 €    Liquide
           -100,00 €  Passif:Crédit:Banque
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


def test_regress_1187_2_0_ff9c63(ledger_runner):
    """
    Source: 1187_2.test
    Command: bal
    """
    journal = """2001/01/01 * Balance
    Actif:Courant:Cc   10000,00 F = 10000,00 F
    Equity

2002/01/11 * Passage à l'euro
    Actif:Courant:Cc   -10000,00 F = 0,00 F
    Actif:Courant:Cc   1524,49 € = 1524,49 €
    Revenu:Devise      10000,00 F
    Revenu:Devise      -1524,49 €"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """           1524,49 €  Actif:Courant:Cc
         -10000,00 F  Equity
          10000,00 F
          -1524,49 €  Revenu:Devise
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


def test_regress_1187_3_0_ff9c63(ledger_runner):
    """
    Source: 1187_3.test
    Command: bal
    """
    journal = """2000/01/01 Multiple posts
    A  $5.00
    B  $7.20
    C  $-114.99
    D

2000/01/02 Many assertions
    A  $2.00
    A  $3.00 = $10.00
    B  $0.80 = $8.00
    C  $-0.01 = $-115.00
    B  $1.00
    C  $1
    C  $4 = $-110
    D

2000/01/03 Incremental
    A  $1.00 = $11.00
    A  $1.00 = $12.00
    A  $1.00 = $13.00
    D

2000/01/04 Assignment
    A  $2
    A  = $25
    D  $-10
    D  $-2"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """              $25.00  A
               $9.00  B
            $-110.00  C
              $76.00  D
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


def test_regress_1187_4_0_ff9c63(ledger_runner):
    """
    Source: 1187_4.test
    Command: bal
    """
    journal = """2000/01/01 Multiple commodities
    A  $5.00
    A  32 F
    B  $-12
    C

2000/01/02 Assertions
    A  $1  = $6
    A  1 F = 33 F
    A  $1  = $7
    A  1 F = 34 F
    B  3 F = 3 F
    B  $12 = $0
    B  1 F = 4 F
    C

2000/01/03 Assignments
    A       = $0
    A  -4 F = 30 F
    B  $-7  = $-7
    B       = 0 F
    C  $14
    C  8 F"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """                30 F  A
              $-7.00  B
               $7.00
               -30 F  C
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


def test_regress_1187_5_0_ff9c63(ledger_runner):
    """
    Source: 1187_5.test
    Command: bal
    """
    journal = """2013/12/01 * Initial State
    Crédit:Viseca:MasterCard P1                        -618.50 CHF
    Crédit:Viseca:MasterCard P2                         -52.10 CHF
    Equity:Opening Balances

2013/12/15 * Buy Some Chocolate
    Dépenses:Nourriture                                  19.00 EUR ; #1
    Crédit:Viseca:MasterCard P1

2013/12/15 * Buy Some Chocolate
    Crédit:Viseca:MasterCard P1                          18.00 EUR ; #2
    Recettes:Erreurs

2013/12/23 * Facture Viseca
    Crédit:Viseca:MasterCard P2                          52.10 CHF = 0 ; #3
    Crédit:Viseca:MasterCard P1                         618.50 CHF = 0 CHF ; #4
    Dépenses:Frais:Gestion Comptes                        1.50 CHF
    Crédit:Viseca                                      -672.10 CHF

2014/01/03 * Facture Viseca
    Crédit:Viseca                                       672.10 CHF = 0
    Actif:Comptes:CP courant"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """         -672.10 CHF  Actif:Comptes:CP courant
           -1.00 EUR  Crédit:Viseca
           -1.00 EUR    MasterCard P1
            1.50 CHF
           19.00 EUR  Dépenses
            1.50 CHF    Frais:Gestion Comptes
           19.00 EUR    Nourriture
          670.60 CHF  Equity:Opening Balances
          -18.00 EUR  Recettes:Erreurs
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


def test_regress_1222_0_33c0ee(ledger_runner):
    """
    Source: 1222.test
    Command: reg
    """
    journal = """--fooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooo"""

    result = ledger_runner(
        command="reg",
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


def test_regress_1224_0_33c0ee(ledger_runner):
    """
    Source: 1224.test
    Command: reg
    """
    journal = """2000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"""

    result = ledger_runner(
        command="reg",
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


def test_regress_1384c1d8_0_ff9c63(ledger_runner):
    """
    Source: 1384C1D8.test
    Command: bal
    """
    journal = """@alias OLD1 = NEW1

2012-01-01 Something
  OLD1  $10.00
  Other

!alias OLD2 = NEW2

2012-01-01 Something
  OLD2  $10.00
  Other

account NEW3
  alias OLD3

2012-01-01 Something
  OLD3  $10.00
  Other"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """              $10.00  NEW1
              $10.00  NEW2
              $10.00  NEW3
             $-30.00  Other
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


def test_regress_13965214_0_33c0ee(ledger_runner):
    """
    Source: 13965214.test
    Command: reg
    """
    journal = """Y2008

01/30 A
        Bank    130
        Income

02/01 B
        Bank    140
        Income

02/20 C
        Bank    150
        Income

03/01 D
        Bank    160
        Income"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """08-Jan-30 A                     Bank                            130          130
                                Income                         -130            0
08-Feb-01 B                     Bank                            140          140
                                Income                         -140            0
08-Feb-20 C                     Bank                            150          150
                                Income                         -150            0
08-Mar-01 D                     Bank                            160          160
                                Income                         -160            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1454_0_71d7c9(ledger_runner):
    """
    Source: 1454.test
    Command: bal expenses --lots
    """
    journal = """; Test for issue #1454 - {xx} vs {=xx} lot price handling
;
; This test verifies that variable lot prices {xx} are treated differently
; from fixed lot prices {=xx}. The = prefix indicates a "fixated" price
; that should not be affected by market price changes.
;
; Bug: Ledger was treating {xx} and {=xx} as equivalent, using whichever
; was seen first for all subsequent uses of that price.

; Use variable lot price (not fixated)
2024/12/10 * Food with variable price
    Expenses:Food                               100.00 Kc {0.05 EUR}
    Assets:Bank                                 -5.00 EUR

; Use fixed lot price (fixated with =)
2024/12/11 * Food with fixed price
    Expenses:Food                               100.00 Kc {=0.05 EUR}
    Assets:Bank                                 -5.00 EUR

; Use variable lot price again - should remain variable, not become fixed
2024/12/12 * Food with variable price again
    Expenses:Food                               100.00 Kc {0.05 EUR}
    Assets:Bank                                 -5.00 EUR

; Test that --lots shows both variable {0.05 EUR} and fixed {=0.05 EUR} separately"""

    result = ledger_runner(
        command="bal expenses --lots",
        journal=journal,
    )

    expected_stdout = """200.00 Kc {0.05 EUR}
100.00 Kc {=0.05 EUR}  Expenses:Food"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_14db77e7_0_e7cf8d(ledger_runner):
    """
    Source: 14DB77E7.test
    Command: reg income:adse -X GBP -H
    """
    journal = """D 1000.00 GBP

;P 2011-01-01 EUR 0.8604 GBP
P 2011-02-01 EUR 0.8576 GBP

2011-01-31 * AdSense earnings
    Assets:Receivable:AdSense              11.00 EUR
    Income:AdSense

2011-02-28 * AdSense earnings
    Assets:Receivable:AdSense              10.00 EUR
    Income:AdSense"""

    result = ledger_runner(
        command="reg income:adse -X GBP -H",
        journal=journal,
    )

    expected_stdout = """11-Jan-31 AdSense earnings      Income:AdSense           -11.00 EUR   -11.00 EUR
11-Feb-28 Commodities revalued  <Revalued>                -9.43 GBP    -9.43 GBP
11-Feb-28 AdSense earnings      Income:AdSense            -8.58 GBP   -18.01 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_15230b79_0_33c0ee(ledger_runner):
    """
    Source: 15230B79.test
    Command: reg
    """
    journal = """2010-04-02 Opening balance
    Assets:A                   14.75 EUR
    Assets:B                    2.84 GBP
    Equity:Opening balance"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """10-Apr-02 Opening balance       Assets:A                  14.75 EUR    14.75 EUR
                                Assets:B                   2.84 GBP    14.75 EUR
                                                                        2.84 GBP
                                Equity:Opening balance   -14.75 EUR     2.84 GBP
                                Equity:Opening balance    -2.84 GBP            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_15a80f68_0_ff9c63(ledger_runner):
    """
    Source: 15A80F68.test
    Command: bal
    """
    journal = """; Test for: Confusing error message with ledger v3 with invalid input

2008/03/03
    A                          (2 FOO @ 10.00 EUR) = 20.00 EUR
    B"""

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


def test_regress_1626_0_b52b7f(ledger_runner):
    """
    Source: 1626.test
    Command: period every 1000 years from 1 Sep 2011 to 30 May 2012 --now=2018-06-10
    """
    journal = """"""

    result = ledger_runner(
        command="period every 1000 years from 1 Sep 2011 to 30 May 2012 --now=2018-06-10",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_EVERY: every
TOK_INT: 1000
TOK_YEARS: years
TOK_SINCE: since
TOK_INT: 1
TOK_A_MONTH: Sep
TOK_INT: 2011
TOK_UNTIL: until
TOK_INT: 30
TOK_A_MONTH: May
TOK_INT: 2012
END_REACHED: <EOF>

--- Before stabilization ---
   range: from day 1 to day 30
duration: 1000 years

--- After stabilization ---
   range: from day 1 to day 30
   start: 18-Jan-01
  finish: 18-Jan-30
duration: 1000 years

--- Sample dates in range (max. 20) ---
 1: 18-Jan-01 -- 18-Jan-29"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1654_0_2069ca(ledger_runner):
    """
    Source: 1654.test
    Command: balance
    """
    journal = """2018/01/01 foo
        Account  = 10 USD
        Equity"""

    result = ledger_runner(
        command="balance",
        journal=journal,
    )

    expected_stdout = """              10 USD  Account
             -10 USD  Equity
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


def test_regress_1685_0_ff9c63(ledger_runner):
    """
    Source: 1685.test
    Command: bal
    """
    journal = """account Assets:Cash
    assert account("Assets:Cash").amount >= 0.00 EUR

2018/06/23 * Misc
    Expenses:Food                              30.00 EUR
    Assets:Cash                               -30.00 EUR

2018/06/24 * Gift
    Income:Gift                               -60.00 EUR
    Assets:Cash                                60.00 EUR"""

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


def test_regress_1702_0_ff9c63(ledger_runner):
    """
    Source: 1702.test
    Command: bal
    """
    journal = """tag Foo
    assert value =~ /^Bar$/

2019/01/01 * Payee
    ;; Foo: Bar
    Income:Foo    $-1
    Assets:Cash    $1
2019/01/01 * Another Payee
    Assets:Cash   $-1
    Expenses:Baz   $1"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """                  $1  Expenses:Baz
                 $-1  Income:Foo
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


def test_regress_1703_0_88a0b3(ledger_runner):
    """
    Source: 1703.test
    Command: reg assets:a -V --now 2018-12-31
    """
    journal = """P 2018-10-31 MultifundosPlus R$0

2017-05-03 * Test
    Assets:A                     1 AAA @ R$ 3000
    Assets:B"""

    result = ledger_runner(
        command="reg assets:a -V --now 2018-12-31",
        journal=journal,
    )

    expected_stdout = """17-May-03 Test                  Assets:A                     R$3000       R$3000"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1722_0_ff9c63(ledger_runner):
    """
    Source: 1722.test
    Command: bal
    """
    journal = """2003/12/20 Organic Co-op
  Expenses:Food:Groceries             $ 37.50  ; ] [=2004/01/01]
  Assets:Cash                         $-37.50"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """            $ -37.50  Assets:Cash
             $ 37.50  Expenses:Food:Groceries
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


def test_regress_1723_0_33c0ee(ledger_runner):
    """
    Source: 1723.test
    Command: reg
    """
    journal = """2017/3/17 deferred posting
    <deferred posting>"""

    result = ledger_runner(
        command="reg",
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


def test_regress_1753_0_33c0ee(ledger_runner):
    """
    Source: 1753.test
    Command: reg
    """
    journal = """2018-01-02 * Account name starting with semicolon
    * ;A        10.00 EUR
    B"""

    result = ledger_runner(
        command="reg",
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


def test_regress_1775_0_87b50a(ledger_runner):
    """
    Source: 1775.test
    Command: reg --input-date-format %F
    """
    journal = """2017-02-28 * Test
    Assets:A                10.00 EUR
    Assets:B               -10.00 EUR

2017-03-30 * Test
    Assets:A                10.00 EUR
    Assets:B               -10.00 EUR

2018-03-30 * Test
    Assets:A                10.00 EUR
    Assets:B               -10.00 EUR"""

    result = ledger_runner(
        command="reg --input-date-format %F",
        journal=journal,
    )

    expected_stdout = """17-Feb-28 Test                  Assets:A                  10.00 EUR    10.00 EUR
                                Assets:B                 -10.00 EUR            0
17-Mar-30 Test                  Assets:A                  10.00 EUR    10.00 EUR
                                Assets:B                 -10.00 EUR            0
18-Mar-30 Test                  Assets:A                  10.00 EUR    10.00 EUR
                                Assets:B                 -10.00 EUR            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1784_0_ff9c63(ledger_runner):
    """
    Source: 1784.test
    Command: bal
    """
    journal = """; Test for issue #1784 - Stock split with lot notation
;
; This test documents the correct way to record stock splits using lot notation.
; In a stock split, the total cost basis must be preserved - the per-share cost
; changes inversely to the split ratio.
;
; Example: 4:1 split of 7 shares at 40 EUR each
; - Before: 7 shares at 40 EUR = 280 EUR total cost basis
; - After: 28 shares at 10 EUR = 280 EUR total cost basis (40 / 4 = 10)
;
; IMPORTANT: The cost basis per share must be DIVIDED by the split ratio,
; not multiplied. Using {160.00 EUR} (40 * 4) instead of {10.00 EUR} (40 / 4)
; is a user error and will correctly fail with "Transaction does not balance".

2021-02-25 Buy shares
    Assets:depot  7 "ABCDEF" {40.00 EUR} [2021-02-25]
    Assets:Bank  -280.00 EUR

; Correct 4:1 stock split - cost basis preserved (40/4 = 10)
2022-08-03 Stock split 4:1
    Assets:depot  28 "ABCDEF" {10.00 EUR} [2022-08-03]
    Assets:depot  -7 "ABCDEF" {40.00 EUR} [2021-02-25]

; Verify the balance - should have 28 shares and 280 EUR spent"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """           28 ABCDEF
         -280.00 EUR  Assets
         -280.00 EUR    Bank
           28 ABCDEF    depot
--------------------
           28 ABCDEF
         -280.00 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1784_1_466b47(ledger_runner):
    """
    Source: 1784.test
    Command: bal --lots
    """
    journal = """; Test for issue #1784 - Stock split with lot notation
;
; This test documents the correct way to record stock splits using lot notation.
; In a stock split, the total cost basis must be preserved - the per-share cost
; changes inversely to the split ratio.
;
; Example: 4:1 split of 7 shares at 40 EUR each
; - Before: 7 shares at 40 EUR = 280 EUR total cost basis
; - After: 28 shares at 10 EUR = 280 EUR total cost basis (40 / 4 = 10)
;
; IMPORTANT: The cost basis per share must be DIVIDED by the split ratio,
; not multiplied. Using {160.00 EUR} (40 * 4) instead of {10.00 EUR} (40 / 4)
; is a user error and will correctly fail with "Transaction does not balance".

2021-02-25 Buy shares
    Assets:depot  7 "ABCDEF" {40.00 EUR} [2021-02-25]
    Assets:Bank  -280.00 EUR

; Correct 4:1 stock split - cost basis preserved (40/4 = 10)
2022-08-03 Stock split 4:1
    Assets:depot  28 "ABCDEF" {10.00 EUR} [2022-08-03]
    Assets:depot  -7 "ABCDEF" {40.00 EUR} [2021-02-25]

; Verify the balance - should have 28 shares and 280 EUR spent"""

    result = ledger_runner(
        command="bal --lots",
        journal=journal,
    )

    expected_stdout = """28 ABCDEF {10.00 EUR} [2022/08/03]
         -280.00 EUR  Assets
         -280.00 EUR    Bank
28 ABCDEF {10.00 EUR} [2022/08/03]    depot
--------------------
28 ABCDEF {10.00 EUR} [2022/08/03]
         -280.00 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1784_2_63a33b(ledger_runner):
    """
    Source: 1784.test
    Command: bal --basis
    """
    journal = """; Test for issue #1784 - Stock split with lot notation
;
; This test documents the correct way to record stock splits using lot notation.
; In a stock split, the total cost basis must be preserved - the per-share cost
; changes inversely to the split ratio.
;
; Example: 4:1 split of 7 shares at 40 EUR each
; - Before: 7 shares at 40 EUR = 280 EUR total cost basis
; - After: 28 shares at 10 EUR = 280 EUR total cost basis (40 / 4 = 10)
;
; IMPORTANT: The cost basis per share must be DIVIDED by the split ratio,
; not multiplied. Using {160.00 EUR} (40 * 4) instead of {10.00 EUR} (40 / 4)
; is a user error and will correctly fail with "Transaction does not balance".

2021-02-25 Buy shares
    Assets:depot  7 "ABCDEF" {40.00 EUR} [2021-02-25]
    Assets:Bank  -280.00 EUR

; Correct 4:1 stock split - cost basis preserved (40/4 = 10)
2022-08-03 Stock split 4:1
    Assets:depot  28 "ABCDEF" {10.00 EUR} [2022-08-03]
    Assets:depot  -7 "ABCDEF" {40.00 EUR} [2021-02-25]

; Verify the balance - should have 28 shares and 280 EUR spent"""

    result = ledger_runner(
        command="bal --basis",
        journal=journal,
    )

    expected_stdout = """                   0  Assets
         -280.00 EUR    Bank
          280.00 EUR    depot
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


def test_regress_178501dc_0_4ff9bd(ledger_runner):
    """
    Source: 178501DC.test
    Command: bal -r simon
    """
    journal = """; Test for: The bal report does not honor -r (ledger bal simon
; would show all accounts, rather than just simon and the related
; account).

2011/10/26 trader joe's
       simon                         $-50
       alice                         $-50
       expenses:food:groceries"""

    result = ledger_runner(
        command="bal -r simon",
        journal=journal,
    )

    expected_stdout = """                $-50  alice
                $100  expenses:food:groceries
--------------------
                 $50"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_178501dc_1_e6444b(ledger_runner):
    """
    Source: 178501DC.test
    Command: reg -r simon
    """
    journal = """; Test for: The bal report does not honor -r (ledger bal simon
; would show all accounts, rather than just simon and the related
; account).

2011/10/26 trader joe's
       simon                         $-50
       alice                         $-50
       expenses:food:groceries"""

    result = ledger_runner(
        command="reg -r simon",
        journal=journal,
    )

    expected_stdout = """11-Oct-26 trader joe's          alice                          $-50         $-50
                                expense:food:groceries         $100          $50"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1821_1_0_10c14e(ledger_runner):
    """
    Source: 1821_1.test
    Command: bal --unrealized --market
    """
    journal = """; Test for issue #1821 - Bug 1: Multiple prices on same day (stock split)
; Unrealized gains/losses should be correctly calculated when there are
; multiple price changes on the same day within a single transaction.

2004-05-01 Stock purchase
    Assets:Broker     10 AAPL @ $50
    Equity:Broker

2004-05-02 * Stock Split
    Assets:Broker     -10 AAPL @ $50
    Assets:Broker     100 AAPL @ $5

; After the stock split, we have 100 shares at $5 = $500, which is the
; same total value as before (10 shares at $50 = $500). There should be
; no unrealized gains or losses."""

    result = ledger_runner(
        command="bal --unrealized --market",
        journal=journal,
    )

    expected_stdout = """                $500  Assets:Broker
               $-500  Equity:Broker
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


def test_regress_1821_1_1_39fa75(ledger_runner):
    """
    Source: 1821_1.test
    Command: reg --market
    """
    journal = """; Test for issue #1821 - Bug 1: Multiple prices on same day (stock split)
; Unrealized gains/losses should be correctly calculated when there are
; multiple price changes on the same day within a single transaction.

2004-05-01 Stock purchase
    Assets:Broker     10 AAPL @ $50
    Equity:Broker

2004-05-02 * Stock Split
    Assets:Broker     -10 AAPL @ $50
    Assets:Broker     100 AAPL @ $5

; After the stock split, we have 100 shares at $5 = $500, which is the
; same total value as before (10 shares at $50 = $500). There should be
; no unrealized gains or losses."""

    result = ledger_runner(
        command="reg --market",
        journal=journal,
    )

    expected_stdout = """04-May-01 Stock purchase        Assets:Broker                  $500         $500
                                Equity:Broker                 $-500            0
04-May-02 Commodities revalued  <Revalued>                    $-450        $-450
04-May-02 Stock Split           Assets:Broker                  $-50        $-500
                                Assets:Broker                  $500            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1821_2_0_10c14e(ledger_runner):
    """
    Source: 1821_2.test
    Command: bal --unrealized --market
    """
    journal = """; Test for issue #1821 - Bug 2: Lot prices with unrealized gains
; When stock is purchased and then fully sold using lot price notation,
; there should be no unrealized gains (only realized gains).

2004-05-01 Stock purchase
    Assets:Broker                   50 AAPL @ $30.00
    Assets:Broker                   $-1,500

2005-08-01 Stock sale
    Assets:Broker                   -50 AAPL {$30} @ $50.00
    Income:Capital Gains            $-1,000.00
    Assets:Broker                   $2,500

; After selling all stock, there should be no unrealized gains.
; The $1,000 gain is realized and properly recorded in Income:Capital Gains."""

    result = ledger_runner(
        command="bal --unrealized --market",
        journal=journal,
    )

    expected_stdout = """           $1,000.00  Assets:Broker
          $-1,000.00  Income:Capital Gains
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


def test_regress_1821_2_1_33c0ee(ledger_runner):
    """
    Source: 1821_2.test
    Command: reg
    """
    journal = """; Test for issue #1821 - Bug 2: Lot prices with unrealized gains
; When stock is purchased and then fully sold using lot price notation,
; there should be no unrealized gains (only realized gains).

2004-05-01 Stock purchase
    Assets:Broker                   50 AAPL @ $30.00
    Assets:Broker                   $-1,500

2005-08-01 Stock sale
    Assets:Broker                   -50 AAPL {$30} @ $50.00
    Income:Capital Gains            $-1,000.00
    Assets:Broker                   $2,500

; After selling all stock, there should be no unrealized gains.
; The $1,000 gain is realized and properly recorded in Income:Capital Gains."""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """04-May-01 Stock purchase        Assets:Broker               50 AAPL      50 AAPL
                                Assets:Broker            $-1,500.00   $-1,500.00
                                                                         50 AAPL
05-Aug-01 Stock sale            Assets:Broker              -50 AAPL   $-1,500.00
                                Income:Capital Gains     $-1,000.00   $-2,500.00
                                Assets:Broker             $2,500.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1850_0_f7531e(ledger_runner):
    """
    Source: 1850.test
    Command: print
    """
    journal = """; Test for issue #1850
; Fixed by PR #1851: fix #1850: segfault when using ledger print
; https://github.com/ledger/ledger/issues/1850
; Segfault when using ledger print with auto transactions and account directives
; The bug occurred when:
;   - regex matches the payee
;   - Expenses:Unknown is used in automatic transaction
;   - An unrelated account declaration exists

= expr payee =~ /Max/ & account =~ /Expenses:Unknown/
	Expenses:Rent  1
	Expenses:Unknown  -1

account Expenses:Car
	payee SB Tank


2019/12/30 * Max Mustermann  ; Rent
    Expenses:Unknown                        650,00
    Assets:Checking                             -650,00 €

; The fix prevents segfault - print should work without crashing"""

    result = ledger_runner(
        command="print",
        journal=journal,
    )

    expected_stdout = """2019/12/30 * Max Mustermann  ; Rent
    Expenses:Unknown                             650
    Assets:Checking                        -650,00 €"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_186_0_820078(ledger_runner):
    """
    Source: 186.test
    Command: reg --input-date-format '%m/%d-%Y' --columns 80
    """
    journal = """2025/12/26 * Hello
    Expenses                                     $10
    Assets

12/27-2025 * World
    Expenses                                     $20
    Assets"""

    result = ledger_runner(
        command="reg --input-date-format '%m/%d-%Y' --columns 80",
        journal=journal,
    )

    expected_stdout = """25-Dec-26 Hello                 Expenses                        $10          $10
                                Assets                         $-10            0
25-Dec-27 World                 Expenses                        $20          $20
                                Assets                         $-20            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_186_1_f6d5f4(ledger_runner):
    """
    Source: 186.test
    Command: reg --input-date-format '%m/%d-%Y' -b 'Feb' --columns 80
    """
    journal = """2025/12/26 * Hello
    Expenses                                     $10
    Assets

12/27-2025 * World
    Expenses                                     $20
    Assets"""

    result = ledger_runner(
        command="reg --input-date-format '%m/%d-%Y' -b 'Feb' --columns 80",
        journal=journal,
    )

    expected_stdout = """25-Dec-26 Hello                 Expenses                        $10          $10
                                Assets                         $-10            0
25-Dec-27 World                 Expenses                        $20          $20
                                Assets                         $-20            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_186_2_defbac(ledger_runner):
    """
    Source: 186.test
    Command: reg --input-date-format '%m/%d-%Y' -b '2025/12/01' --columns 80
    """
    journal = """2025/12/26 * Hello
    Expenses                                     $10
    Assets

12/27-2025 * World
    Expenses                                     $20
    Assets"""

    result = ledger_runner(
        command="reg --input-date-format '%m/%d-%Y' -b '2025/12/01' --columns 80",
        journal=journal,
    )

    expected_stdout = """25-Dec-26 Hello                 Expenses                        $10          $10
                                Assets                         $-10            0
25-Dec-27 World                 Expenses                        $20          $20
                                Assets                         $-20            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_186_3_faa32f(ledger_runner):
    """
    Source: 186.test
    Command: reg --input-date-format '%m/%d-%Y' -b '12/01-2025' --columns 80
    """
    journal = """2025/12/26 * Hello
    Expenses                                     $10
    Assets

12/27-2025 * World
    Expenses                                     $20
    Assets"""

    result = ledger_runner(
        command="reg --input-date-format '%m/%d-%Y' -b '12/01-2025' --columns 80",
        journal=journal,
    )

    expected_stdout = """25-Dec-26 Hello                 Expenses                        $10          $10
                                Assets                         $-10            0
25-Dec-27 World                 Expenses                        $20          $20
                                Assets                         $-20            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1894_1_0_ff9c63(ledger_runner):
    """
    Source: 1894_1.test
    Command: bal
    """
    journal = """= /Expenses:Transportation/ and not expr "has_tag(/NOTAX/)"
         Expenses:Tax                     0.2
         $account                        -0.2

2020-05-06 * Test
    Expenses:Transportation            200.00 EUR
    Assets:Bank                       -200.00 EUR

2020-05-06 * Test
    ; :NOTAX:
    Expenses:Transportation            300.00 EUR
    Assets:Bank                       -300.00 EUR"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """         -500.00 EUR  Assets:Bank
          500.00 EUR  Expenses
           40.00 EUR    Tax
          460.00 EUR    Transportation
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


def test_regress_1894_2_0_ff9c63(ledger_runner):
    """
    Source: 1894_2.test
    Command: bal
    """
    journal = """= ^Expenses and expr "any(account =~ /^A:Assets/ and R)"
    [A:Assets:Split]              (amount / 2)
    [B:Assets:Split]              (-amount / 2)

= ^Expenses and expr "any(account =~ /^B:Assets/ and R)"
    [B:Assets:Split]              (amount / 2)
    [A:Assets:Split]              (-amount / 2)

2020-05-08 * Test
    Expenses:Transportation            200.00 EUR
    A:Assets:Checking"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """         -100.00 EUR  A:Assets
         -200.00 EUR    Checking
          100.00 EUR    Split
         -100.00 EUR  B:Assets:Split
          200.00 EUR  Expenses:Transportation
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


def test_regress_1895_0_ff9c63(ledger_runner):
    """
    Source: 1895.test
    Command: bal
    """
    journal = """2020-05-18 Test
    Assets:foo    10.00 EUR
    Assets:bar   -10.00 EUR"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """                   0  Assets
          -10.00 EUR    bar
           10.00 EUR    foo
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


def test_regress_1895_1_25a27c(ledger_runner):
    """
    Source: 1895.test
    Command: bal --invert
    """
    journal = """2020-05-18 Test
    Assets:foo    10.00 EUR
    Assets:bar   -10.00 EUR"""

    result = ledger_runner(
        command="bal --invert",
        journal=journal,
    )

    expected_stdout = """                   0  Assets
           10.00 EUR    bar
          -10.00 EUR    foo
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


def test_regress_1895_2_9c5fab(ledger_runner):
    """
    Source: 1895.test
    Command: reg --format="%(account) %10(amount) %10(amount_expr) %10(total)        %10(disp
    """
    journal = """2020-05-18 Test
    Assets:foo    10.00 EUR
    Assets:bar   -10.00 EUR"""

    result = ledger_runner(
        command="reg --format=\"%(account) %10(amount) %10(amount_expr) %10(total)        %10(display_amount) %10(display_total)\\n\"",
        journal=journal,
    )

    expected_stdout = """Assets:foo  10.00 EUR  10.00 EUR  10.00 EUR         10.00 EUR  10.00 EUR
Assets:bar -10.00 EUR -10.00 EUR          0        -10.00 EUR          0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1895_3_b6bc5e(ledger_runner):
    """
    Source: 1895.test
    Command: reg --format="%(account) %10(amount) %10(amount_expr) %10(total)        %10(disp
    """
    journal = """2020-05-18 Test
    Assets:foo    10.00 EUR
    Assets:bar   -10.00 EUR"""

    result = ledger_runner(
        command="reg --format=\"%(account) %10(amount) %10(amount_expr) %10(total)        %10(display_amount) %10(display_total)\\n\" --invert",
        journal=journal,
    )

    expected_stdout = """Assets:foo  10.00 EUR  10.00 EUR  10.00 EUR        -10.00 EUR -10.00 EUR
Assets:bar -10.00 EUR -10.00 EUR          0         10.00 EUR          0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1908_0_b4c2a0(ledger_runner):
    """
    Source: 1908.test
    Command: register Income --invert
    """
    journal = """; Bug #1908: --invert does not work with composite reports
; --invert should correctly invert amounts even when combined with --collapse
; The fix ensures --invert only affects display_amount and display_total,
; not the intermediate amount_expr used for aggregation.

2017-07-01 t1
    Income:Sub1   -10 USD
    Assets

2019-07-01 t2
    Income:Sub1   -100 USD
    Income:Sub2  -1000 USD
    Assets"""

    result = ledger_runner(
        command="register Income --invert",
        journal=journal,
    )

    expected_stdout = """17-Jul-01 t1                    Income:Sub1                  10 USD       10 USD
19-Jul-01 t2                    Income:Sub1                 100 USD      110 USD
                                Income:Sub2                1000 USD     1110 USD"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1908_1_64e2a8(ledger_runner):
    """
    Source: 1908.test
    Command: register Income --invert --collapse
    """
    journal = """; Bug #1908: --invert does not work with composite reports
; --invert should correctly invert amounts even when combined with --collapse
; The fix ensures --invert only affects display_amount and display_total,
; not the intermediate amount_expr used for aggregation.

2017-07-01 t1
    Income:Sub1   -10 USD
    Assets

2019-07-01 t2
    Income:Sub1   -100 USD
    Income:Sub2  -1000 USD
    Assets"""

    result = ledger_runner(
        command="register Income --invert --collapse",
        journal=journal,
    )

    expected_stdout = """17-Jul-01 t1                    Income:Sub1                  10 USD       10 USD
19-Jul-01 t2                    <Total>                    1100 USD     1110 USD"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1908_2_789026(ledger_runner):
    """
    Source: 1908.test
    Command: register Income --collapse
    """
    journal = """; Bug #1908: --invert does not work with composite reports
; --invert should correctly invert amounts even when combined with --collapse
; The fix ensures --invert only affects display_amount and display_total,
; not the intermediate amount_expr used for aggregation.

2017-07-01 t1
    Income:Sub1   -10 USD
    Assets

2019-07-01 t2
    Income:Sub1   -100 USD
    Income:Sub2  -1000 USD
    Assets"""

    result = ledger_runner(
        command="register Income --collapse",
        journal=journal,
    )

    expected_stdout = """17-Jul-01 t1                    Income:Sub1                 -10 USD      -10 USD
19-Jul-01 t2                    <Total>                   -1100 USD    -1110 USD"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1918_0_ff9c63(ledger_runner):
    """
    Source: 1918.test
    Command: bal
    """
    journal = """= /Expenses:Subscriptions:Netflix/ & expr date =~ /\\/(02|06|10)\\//
    Assets:Savings                       $5
    Expenses:Tax                         $-5

2020/02/15 Netflix
    Expenses:Subscriptions:Netflix       $10
    Assets:Checking                     $-10

2020/03/15 Netflix
    Expenses:Subscriptions:Netflix       $10
    Assets:Checking                     $-10

2020/06/15 Netflix
    Expenses:Subscriptions:Netflix       $10
    Assets:Checking                     $-10"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """                $-20  Assets
                $-30    Checking
                 $10    Savings
                 $20  Expenses
                 $30    Subscriptions:Netflix
                $-10    Tax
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


def test_regress_1942_a_0_5e74aa(ledger_runner):
    """
    Source: 1942_a.test
    Command: bal Assets
    """
    journal = """2018/01/01 * Opening Balance
    Assets:Checking                             $1000.00
    Equity:Opening Balances                    -$1000.00

2018/01/01 * Budget
    [Assets:Budget:Rent]                         $100.00
    [Assets:Budget:Emergency]                    $200.00
    [Assets:Checking]                           -$300.00

2018/01/01 * Budget
    [Assets:Budget:Rent]                       = $100.00
    [Assets:Budget:Emergency]                  = $400.00
    [Assets:Bank]                               -$500.00"""

    result = ledger_runner(
        command="bal Assets",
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


def test_regress_1942_b_0_5e74aa(ledger_runner):
    """
    Source: 1942_b.test
    Command: bal Assets
    """
    journal = """2018/01/01 * Opening Balance
    Assets:Checking                             $1000.00
    Equity:Opening Balances                    -$1000.00

2018/01/01 * Budget
    [Assets:Budget:Rent]                         $100.00
    [Assets:Budget:Emergency]                    $200.00
    [Assets:Checking]                           -$300.00

2018/01/01 * Budget
    [Assets:Budget:Rent]                    $0 = $100.00
    [Assets:Budget:Emergency]                  = $400.00
    [Assets:Bank]                               -$500.00"""

    result = ledger_runner(
        command="bal Assets",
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


def test_regress_1942_c_0_5e74aa(ledger_runner):
    """
    Source: 1942_c.test
    Command: bal Assets
    """
    journal = """2018/01/01 * Opening Balance
    Assets:Checking                             $1000.00
    Equity:Opening Balances                    -$1000.00

2018/01/01 * Budget
    Assets:Budget:Rent                           $100.00
    Assets:Budget:Emergency                      $200.00
    Assets:Checking                             -$300.00

2018/01/01 * Budget
    Assets:Budget:Rent                         = $100.00
    Assets:Budget:Emergency                    = $400.00
    Assets:Bank                                 -$500.00"""

    result = ledger_runner(
        command="bal Assets",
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


def test_regress_1942_d_0_5e74aa(ledger_runner):
    """
    Source: 1942_d.test
    Command: bal Assets
    """
    journal = """2018/01/01 * Opening Balance
    Assets:Checking                             $1000.00
    Equity:Opening Balances                    -$1000.00

2018/01/01 * Budget
    Assets:Budget:Rent                           $100.00
    Assets:Budget:Emergency                      $200.00
    Assets:Checking                             -$300.00

2018/01/01 * Budget
    Assets:Budget:Rent                                 $0
    Assets:Budget:Emergency                     = $400.00
    Assets:Bank                                  -$500.00"""

    result = ledger_runner(
        command="bal Assets",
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


def test_regress_1948_0_36cd38(ledger_runner):
    """
    Source: 1948.test
    Command: source
    """
    journal = """; Test for issue #1948
; Fixed by PR #2055: check that commodity format uses correct symbol
; https://github.com/ledger/ledger/issues/1948
; Ledger should reject commodity directives where the format symbol
; doesn't match the commodity name

; Invalid: commodity is CTGXXV but format uses CTG25
commodity CTGXXV
    format 1000.000 CTG25

2024/01/01 Test
    Expenses        1000.000 CTGXXV
    Assets"""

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


def test_regress_1969_0_5cd3fc(ledger_runner):
    """
    Source: 1969.test
    Command: bal Liabilities:Foo
    """
    journal = """2020-10-30 * Set up liability
    Expenses:Test                     310.56 EUR
    Liabilities:Foo                  -310.56 EUR

2020-10-30 * Pay liability
    Assets:Bank          -416.30 AUD @ 0.746 EUR
    Liabilities:Foo

2020-10-30 * Put another commodity into the account so the account is always displayed
    Expenses:Test                      10.00 GBP
    Liabilities:Foo"""

    result = ledger_runner(
        command="bal Liabilities:Foo",
        journal=journal,
    )

    expected_stdout = """          -10.00 GBP  Liabilities:Foo"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1998_0_466b47(ledger_runner):
    """
    Source: 1998.test
    Command: bal --lots
    """
    journal = """2021-01-02 Same commodity, different values
    Assets            -1 Stock {100 USD} [2021-01-01]
    Assets             1 Stock {100 EUR} [2021-01-01]
    Equity"""

    result = ledger_runner(
        command="bal --lots",
        journal=journal,
    )

    expected_stdout = """1 Stock {EUR100} [2021/01/01]
-1 Stock {USD100} [2021/01/01]  Assets
-1 Stock {EUR100} [2021/01/01]
1 Stock {USD100} [2021/01/01]  Equity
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


def test_regress_1a546c4d_0_ff9c63(ledger_runner):
    """
    Source: 1A546C4D.test
    Command: bal
    """
    journal = """2012/02/22 * Testing invalid amount
    Assets:Cash                   $1,00.00
    Equity:Opening Balances"""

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


def test_regress_1cf1eec2_0_9ec1e8(ledger_runner):
    """
    Source: 1CF1EEC2.test
    Command: equity assets
    """
    journal = """2009/01/01 sample
    Assets:Super:ARF                 $1000.00
    Assets:Super:CSS                 $1000.00
    Assets:Super:CSS:Contributions   $1000.00
    Income:Opening Balances

2009/02/01 sample
    Assets:Super:ARF                 $1000.00
    Assets:Super:CSS                 $1000.00
    Assets:Super:CSS:Contributions   $1000.00
    Income:Opening Balances

2009/03/01 sample
    Assets:Super:ARF                 $1000.00
    Assets:Super:CSS                 $1000.00
    Assets:Super:CSS:Contributions   $1000.00
    Income:Opening Balances"""

    result = ledger_runner(
        command="equity assets",
        journal=journal,
    )

    expected_stdout = """2009/03/01 Opening Balances
    Assets:Super:ARF                        $3000.00
    Assets:Super:CSS                        $3000.00
    Assets:Super:CSS:Contributions          $3000.00
    Equity:Opening Balances                $-9000.00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1d275740_0_f7531e(ledger_runner):
    """
    Source: 1D275740.test
    Command: print
    """
    journal = """D 1.200,40 €

1999/11/01 * Achat
   Actif:SSB      125 STK
   Actif:SSB            -1672,42 $

1999/11/04 * Vente
   Actif:SSB        -125 STK
   Dépense:SSB:Commissions       55,07 $
   Actif:SSB             1821,54 $

2001/05/01 * Vente
   Actif:SSEA       -188,7974 STK @ 14,200 $
   Dépense:SSEA:Commissions       19,60 $
   Actif:SSEA          2661,32 $

2001/12/21 * Achat
   Actif:LPG                  7,34316 AMD @ 200,340 €
   Actif:LPG                    -1471,13 €

2002/12/31 * Réinv. des dividendes
   Actif:LPG                0,03032 AMD @ 135,060 €
   Revenu:Dividende:AMD       -4,10 €

2003/12/31 * Réinv. des dividendes
   Actif:LPG                0,02356 AMD @ 147,830 €
   Revenu:Dividende:AMD       -3,48 €

2004/02/17 * Vente
   Actif:LPG                  -7,39704 AMD @ 148,860 €
   Actif:LPG                     1101,12 €

2005/12/31 * Réinv. des dividendes
   Actif:LPG                0,87704 LAPD @ 22,680 €
   Revenu:Dividende:LAPD      -19,89 €

2006/06/30 * Achat
   Actif:CPE                   54,7328 PM @ 33,200 €
   Actif:CPE                     -1817,13 €

2006/06/30 * Achat
   Actif:CPE                   13,8913 PM @ 33,200 €
   Actif:CPE                      -461,19 €

2007/04/01 Achat
   Actif:SV               0,2087 CE @ 622,900 €
   Actif:BC                           -130,00 €

2007/12/27 Vente
   Actif:SV               -0,2086 EA @ 183,800 €
   Actif:SV                      38,34 €

2008/01/01 Achat
   Actif:SV               0,1757 CE @ 739,900 €
   Actif:BC                           -130,00 €

2008/02/01 Achat
   Actif:SV               3,1863 EA @ 163,200 €
   Actif:BC                           -520,00 €

2008/05/01 Achat
   Actif:SV               0,2599 CE @ 654,100 €
   Actif:BC                           -170,00 €

2008/10/30 Vente
   Actif:SV                 -0,0405 CD @ 155,800 €
   Actif:SV                       6,31 €

2008/12/31 Vente
   Actif:SV                 -0,0357 MFE @ 259,100 €
   Actif:SV                       9,25 €

2009/06/29 Vente
   Actif:SV                 -0,0786 CD @ 155,600 €
   Actif:SV                      12,23 €

2009/07/30 Vente
   Actif:SV                 -0,0417 MFE @ 321,100 €
   Actif:SV                      13,39 €

2009/08/01 Achat
   Actif:SV                 1,0204 MFE @ 333,200 €
   Actif:BC                           -340,00 €

2009/09/29 Vente
   Actif:SV                 -0,0415 MFE @ 358,800 €
   Actif:SV                      14,89 €"""

    result = ledger_runner(
        command="print",
        journal=journal,
    )

    expected_stdout = """1999/11/01 * Achat
    Actif:SSB                           125,0000 STK
    Actif:SSB                             -1672,42 $

1999/11/04 * Vente
    Actif:SSB                           -125,0000 STK
    Dépense:SSB:Commissions                  55,07 $
    Actif:SSB                              1821,54 $

2001/05/01 * Vente
    Actif:SSEA                          -188,7974 STK @ 14,20 $
    Dépense:SSEA:Commissions                 19,60 $
    Actif:SSEA                             2661,32 $

2001/12/21 * Achat
    Actif:LPG                            7,34316 AMD @ 200,34 €
    Actif:LPG                            -1.471,13 €

2002/12/31 * Réinv. des dividendes
    Actif:LPG                            0,03032 AMD @ 135,06 €
    Revenu:Dividende:AMD                     -4,10 €

2003/12/31 * Réinv. des dividendes
    Actif:LPG                            0,02356 AMD @ 147,83 €
    Revenu:Dividende:AMD                     -3,48 €

2004/02/17 * Vente
    Actif:LPG                           -7,39704 AMD @ 148,86 €
    Actif:LPG                             1.101,12 €

2005/12/31 * Réinv. des dividendes
    Actif:LPG                           0,87704 LAPD @ 22,68 €
    Revenu:Dividende:LAPD                   -19,89 €

2006/06/30 * Achat
    Actif:CPE                             54,7328 PM @ 33,20 €
    Actif:CPE                            -1.817,13 €

2006/06/30 * Achat
    Actif:CPE                             13,8913 PM @ 33,20 €
    Actif:CPE                              -461,19 €

2007/04/01 Achat
    Actif:SV                               0,2087 CE @ 622,90 €
    Actif:BC                               -130,00 €

2007/12/27 Vente
    Actif:SV                              -0,2086 EA @ 183,80 €
    Actif:SV                                 38,34 €

2008/01/01 Achat
    Actif:SV                               0,1757 CE @ 739,90 €
    Actif:BC                               -130,00 €

2008/02/01 Achat
    Actif:SV                               3,1863 EA @ 163,20 €
    Actif:BC                               -520,00 €

2008/05/01 Achat
    Actif:SV                               0,2599 CE @ 654,10 €
    Actif:BC                               -170,00 €

2008/10/30 Vente
    Actif:SV                              -0,0405 CD @ 155,80 €
    Actif:SV                                  6,31 €

2008/12/31 Vente
    Actif:SV                             -0,0357 MFE @ 259,10 €
    Actif:SV                                  9,25 €

2009/06/29 Vente
    Actif:SV                              -0,0786 CD @ 155,60 €
    Actif:SV                                 12,23 €

2009/07/30 Vente
    Actif:SV                             -0,0417 MFE @ 321,10 €
    Actif:SV                                 13,39 €

2009/08/01 Achat
    Actif:SV                              1,0204 MFE @ 333,20 €
    Actif:BC                               -340,00 €

2009/09/29 Vente
    Actif:SV                             -0,0415 MFE @ 358,80 €
    Actif:SV                                 14,89 €"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_1e192df6_0_33c0ee(ledger_runner):
    """
    Source: 1E192DF6.test
    Command: reg
    """
    journal = """; -*- ledger -*-
D 1000,00 PLN
N $
N h
N PLN
N zł
C 1,00 PLN = 1,00

2010-05-19 * ŁUKASZ STELMACH
    Assets:Checking:Konto24 GBP               200,00 GBP @ 4,8799 PLN  ; fikimiki
    Assets:Checking:Konto<30                 -975,98 PLN

2010-05-19 * ŁUKASZ STELMACH
    Assets:Checking:Konto24 GBP               200,00 GBP @ 4,8799 PLN  ; fikimiki
    Assets:Checking:Konto<30                 -975,98 PLN

2010-05-19 * ŁUKASZ STELMACH
   Assets:Checking:Konto<30                 -975,98 PLN @ 0,204922 GBP
   Assets:Checking:Konto24 GBP               200,00 GBP ; fikimiki

2010-05-19 * ŁUKASZ STELMACH
   Assets:Checking:Konto<30                 -975,98 PLN @ 0,204922 GBP
   Assets:Checking:Konto24 GBP               200,00 GBP ; fikimiki

2010-05-19 * ŁUKASZ STELMACH
   Assets:Checking:Konto24 GBP               200,00 GBP @ 4,8799 PLN  ; fikimiki
   Assets:Checking:Konto<30                 -975,98 PLN

2010-05-19 * ŁUKASZ STELMACH
   Assets:Checking:Konto24 GBP               200,00 GBP @ 4,8799 PLN  ; fikimiki
   Assets:Checking:Konto<30                 -975,98 PLN"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """10-May-19 ŁUKASZ STELMACH       As:Checkin:Konto24 GBP   200,00 GBP   200,00 GBP
                                Asse:Checking:Konto<30      -975.98      -975.98
                                                                      200,00 GBP
10-May-19 ŁUKASZ STELMACH       As:Checkin:Konto24 GBP   200,00 GBP      -975.98
                                                                      400,00 GBP
                                Asse:Checking:Konto<30      -975.98     -1951.96
                                                                      400,00 GBP
10-May-19 ŁUKASZ STELMACH       Asse:Checking:Konto<30      -975.98     -2927.94
                                                                      400,00 GBP
                                As:Checkin:Konto24 GBP   200,00 GBP     -2927.94
                                                                      600,00 GBP
10-May-19 ŁUKASZ STELMACH       Asse:Checking:Konto<30      -975.98     -3903.92
                                                                      600,00 GBP
                                As:Checkin:Konto24 GBP   200,00 GBP     -3903.92
                                                                      800,00 GBP
10-May-19 ŁUKASZ STELMACH       As:Checkin:Konto24 GBP   200,00 GBP     -3903.92
                                                                     1000,00 GBP
                                Asse:Checking:Konto<30      -975.98      -4879.9
                                                                     1000,00 GBP
10-May-19 ŁUKASZ STELMACH       As:Checkin:Konto24 GBP   200,00 GBP      -4879.9
                                                                     1200,00 GBP
                                Asse:Checking:Konto<30      -975.98     -5855.88
                                                                     1200,00 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2001_0_b03186(ledger_runner):
    """
    Source: 2001.test
    Command: reg exp
    """
    journal = """2021/4/1  Was Already Working
    Expenses:Something          (3 - 1)
    Assets:Cash

2021/4/2  Now Fixed
    Expenses:Something          (3-1)
    Assets:Cash"""

    result = ledger_runner(
        command="reg exp",
        journal=journal,
    )

    expected_stdout = """21-Apr-01 Was Already Working   Expenses:Something                2            2
21-Apr-02 Now Fixed             Expenses:Something                2            4"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2031_a_0_d6f9e9(ledger_runner):
    """
    Source: 2031_a.test
    Command: --price-db test/regress/2031_a.dat -V bal
    """
    journal = """commodity $
  format $1,000.00

P 2021-01-01 00:00:00 s $0.006944

i 2021-04-29 07:00:00    Hours:Project
o 2021-04-29 08:30:00

2021-04-30 ! Get paid
  Hours:Project  = 0s
  Assets:Bank:Checking"""

    result = ledger_runner(
        command="--price-db test/regress/2031_a.dat -V bal",
        journal=journal,
    )

    expected_stdout = """              $37.50  Assets:Bank:Checking"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2031_b_0_d6f9e9(ledger_runner):
    """
    Source: 2031_b.test
    Command: --price-db test/regress/2031_a.dat -V bal
    """
    journal = """commodity $
  format $1,000.00

P 2021-01-01 00:00:00 s $0.006944

i 2021-04-29 07:00:00    Hours:Project
o 2021-04-29 08:30:00

2021-04-30 ! Get paid
  Hours:Project           -5400s
  Assets:Bank:Checking    $37.50"""

    result = ledger_runner(
        command="--price-db test/regress/2031_a.dat -V bal",
        journal=journal,
    )

    expected_stdout = """              $37.50  Assets:Bank:Checking"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2057_0_ff9c63(ledger_runner):
    """
    Source: 2057.test
    Command: bal
    """
    journal = """C 1 "" = 1 $

2021-01-01 Test
    A               $10
    B"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """                  10  A
                 -10  B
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


def test_regress_2058_1_0_b7b984(ledger_runner):
    """
    Source: 2058_1.test
    Command: -p 'last %^@' bal
    """
    journal = """2021/1/2 Test
    A  $1.00
    B"""

    result = ledger_runner(
        command="-p 'last %^@' bal",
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


def test_regress_2058_2_0_564961(ledger_runner):
    """
    Source: 2058_2.test
    Command: --limit 'date>=[2020/12/31' register A
    """
    journal = """2021/1/2 Test
    A  $1.00
    B"""

    result = ledger_runner(
        command="--limit 'date>=[2020/12/31' register A",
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


def test_regress_2069_0_b32a0a(ledger_runner):
    """
    Source: 2069.test
    Command: -X USD --sort display_amount reg
    """
    journal = """P 2021-01-01 EUR 1.15 USD

2021-01-01 Test 1
    A             100 USD
    B

2021-01-01 Test 2
    A             100 EUR
    B"""

    result = ledger_runner(
        command="-X USD --sort display_amount reg",
        journal=journal,
    )

    expected_stdout = """21-Jan-01 Test 2                B                       -115.00 USD  -115.00 USD
21-Jan-01 Test 1                B                       -100.00 USD  -215.00 USD
                                A                        100.00 USD  -115.00 USD
21-Jan-01 Test 2                A                        115.00 USD            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2109_0_33c0ee(ledger_runner):
    """
    Source: 2109.test
    Command: reg
    """
    journal = """2021/11/22 Entry
    Assets:Foo        100 FOO (Note) {$43.44}
    Income:Bar

2021/11/22 Entry
    Assets:Foo        100 FOO (Misc) {$45.44} = 200 FOO
    Income:Bar

2021/11/22 Entry
    Assets:Foo        $100
    Income:Bar

2021/11/22 Balance Check
    Assets:Foo                                0 FOO = 200 FOO"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """21-Nov-22 Entry                 Assets:Foo                  100 FOO      100 FOO
                                Income:Bar                 -100 FOO            0
21-Nov-22 Entry                 Assets:Foo                  100 FOO      100 FOO
                                Income:Bar                 -100 FOO            0
21-Nov-22 Entry                 Assets:Foo                     $100         $100
                                Income:Bar                    $-100            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_216_0_9f2563(ledger_runner):
    """
    Source: 216.test
    Command: bal --depth 1
    """
    journal = """; Test for issue #216
; Fixed by PR #1901: Make --depth in register report collapse sub-accounts
; https://github.com/ledger/ledger/issues/216
; --depth for register and balance reports

2024/01/01 Test Transaction
    Expenses:Food:Groceries        $100.00
    Expenses:Food:Restaurant       $50.00
    Expenses:Transport:Gas         $30.00
    Assets:Checking"""

    result = ledger_runner(
        command="bal --depth 1",
        journal=journal,
    )

    expected_stdout = """            $-180.00  Assets
             $180.00  Expenses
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


def test_regress_216_1_eacad6(ledger_runner):
    """
    Source: 216.test
    Command: bal --depth 2
    """
    journal = """; Test for issue #216
; Fixed by PR #1901: Make --depth in register report collapse sub-accounts
; https://github.com/ledger/ledger/issues/216
; --depth for register and balance reports

2024/01/01 Test Transaction
    Expenses:Food:Groceries        $100.00
    Expenses:Food:Restaurant       $50.00
    Expenses:Transport:Gas         $30.00
    Assets:Checking"""

    result = ledger_runner(
        command="bal --depth 2",
        journal=journal,
    )

    expected_stdout = """            $-180.00  Assets:Checking
             $180.00  Expenses
             $150.00    Food
              $30.00    Transport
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


def test_regress_2174_0_33c0ee(ledger_runner):
    """
    Source: 2174.test
    Command: reg
    """
    journal = """; Test for issue #2174
; Fixed by PR #2210: Increase string size limit in src/unistring.h assert
; https://github.com/ledger/ledger/issues/2174
; long transaction causes assertion failure with register format

2023/01/01 Opening Balances
    Assets:Investments:Brokerage  10 ABC @ $1
    Assets:Investments:Brokerage  20 DEF @ $150.10
    Assets:Investments:Brokerage  20 DEF @ $155.10
    Assets:Investments:Brokerage  20 DEF @ $160.10
    Assets:Investments:Brokerage  0.555 DEF @ $139.86
    Assets:Investments:Brokerage  0.555 DEF @ $105.38
    Assets:Investments:Brokerage  0.555 DEF @ $106.03
    Assets:Investments:Brokerage  0.555 DEF @ $100.43
    Assets:Investments:Brokerage  0.555 DEF @ $110.43
    Assets:Investments:Brokerage  0.555 DEF @ $167.84
    Assets:Investments:Brokerage  0.555 DEF @ $154.28
    Assets:Investments:Brokerage  0.555 DEF @ $137.87
    Assets:Investments:Brokerage  0.555 DEF @ $167.62
    Assets:Investments:Brokerage  0.555 DEF @ $103.49
    Assets:Investments:Brokerage  0.555 DEF @ $183.88
    Assets:Investments:Brokerage  0.555 DEF @ $164.78
    Assets:Investments:Brokerage  0.555 DEF @ $124.15
    Assets:Investments:Brokerage  0.555 DEF @ $189.91
    Assets:Investments:Brokerage  0.555 DEF @ $165.80
    Assets:Investments:Brokerage  0.555 DEF @ $172.87
    Assets:Investments:Brokerage  0.555 DEF @ $152.30
    Assets:Investments:Brokerage  0.555 DEF @ $175.06
    Assets:Investments:Brokerage  0.555 DEF @ $140.07
    Assets:Investments:Brokerage  0.555 DEF @ $321.53
    Assets:Investments:Brokerage  0.555 DEF @ $173.77
    Assets:Investments:Brokerage  0.555 DEF @ $183.37
    Assets:Investments:Brokerage  0.555 DEF @ $159.54
    Assets:Investments:Brokerage  0.555 DEF @ $107.77
    Assets:Investments:Brokerage  0.555 DEF @ $122.80
    Assets:Investments:Brokerage  0.555 DEF @ $139.38
    Assets:Investments:Brokerage  0.555 DEF @ $134.81
    Assets:Investments:Brokerage  0.555 DEF @ $177.23
    Equity:Opening Balances"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """23-Jan-01 Opening Balances      As:Investmen:Brokerage       10 ABC       10 ABC
                                As:Investmen:Brokerage   20.000 DEF       10 ABC
                                                                      20.000 DEF
                                As:Investmen:Brokerage   20.000 DEF       10 ABC
                                                                      40.000 DEF
                                As:Investmen:Brokerage   20.000 DEF       10 ABC
                                                                      60.000 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      60.555 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      61.110 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      61.665 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      62.220 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      62.775 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      63.330 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      63.885 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      64.440 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      64.995 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      65.550 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      66.105 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      66.660 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      67.215 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      67.770 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      68.325 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      68.880 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      69.435 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      69.990 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      70.545 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      71.100 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      71.655 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      72.210 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      72.765 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      73.320 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      73.875 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      74.430 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      74.985 DEF
                                As:Investmen:Brokerage    0.555 DEF       10 ABC
                                                                      75.540 DEF
                                Equit:Opening Balances      $-11693      $-11693
                                                                          10 ABC
                                                                      75.540 DEF"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2205_a_0_ff9c63(ledger_runner):
    """
    Source: 2205_a.test
    Command: bal
    """
    journal = """commodity h
    format 1,000.00 h
    default

2023-03-03 * Opening balance
    Assets:Time              100 h
    Equity:Opening balance"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """            100.00 h  Assets:Time
           -100.00 h  Equity:Opening balance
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


def test_regress_2205_b_0_ff9c63(ledger_runner):
    """
    Source: 2205_b.test
    Command: bal
    """
    journal = """C 1.00000000 BTC = 100000000 sat

commodity BTC
    format 1.00000000 BTC

2023-03-03 * Opening balance
    Assets:Investments       1.00 BTC
    Equity:Opening balance"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """      1.00000000 BTC  Assets:Investments
     -1.00000000 BTC  Equity:Opening balance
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


def test_regress_2207_0_ff9c63(ledger_runner):
    """
    Source: 2207.test
    Command: bal
    """
    journal = """commodity FOO
    format 1,000.00 FOO

commodity $
    format $1,000.00

2023/01/03 * Transaction
    Assets:Brokerage   -0.003 FOO @ $16.79
    Assets:Checking"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """               $0.05  Assets:Checking"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2268_0_2069ca(ledger_runner):
    """
    Source: 2268.test
    Command: balance
    """
    journal = """= expr 'has_tag("FOO")'
  A  1 BTC @ $30000
  A  $-30000

2010/05/31 tx
  A  1 BTC @ $30000
  A  $-30000
  ; :FOO:"""

    result = ledger_runner(
        command="balance",
        journal=journal,
    )

    expected_stdout = """             $-60000
               2 BTC  A"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2270_0_05284a(ledger_runner):
    """
    Source: 2270.test
    Command: register --columns 80
    """
    journal = """2023-07-10 * tx
  A   1 USD
  B  -1 USD
  C   1 BTC
  D  -1 BTC
  E"""

    result = ledger_runner(
        command="register --columns 80",
        journal=journal,
    )

    expected_stdout = """23-Jul-10 tx                    A                             1 USD        1 USD
                                B                            -1 USD            0
                                C                             1 BTC        1 BTC
                                D                            -1 BTC            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2329_0_0f892e(ledger_runner):
    """
    Source: 2329.test
    Command: bal --flat --no-total Account
    """
    journal = """; roundto() result should not have large power 2 denominator.
; Pairs to test positive/negative value symmetry.
assert roundto(1.1, 1) == 1.1
assert roundto(-1.1, 1) == -1.1

; positive places
assert roundto(1.13, 1) == 1.1
assert roundto(1.17, 1) == 1.2
assert roundto(1.10, 1) == 1.1
assert roundto(-1.13, 1) == -1.1
assert roundto(-1.17, 1) == -1.2
assert roundto(-1.10, 1) == -1.1

; zero places
assert roundto(0.12, 0) == 0
assert roundto(123.89, 0) == 124
assert roundto(-0.12, 0) == 0
assert roundto(-123.89, 0) == -124

; negative places
assert roundto(123.45, -1) == 120
assert roundto(98765, -3) == 99000
assert roundto(24500, -2) == 24500
assert roundto(-123.45, -1) == -120
assert roundto(-98765, -3) == -99000
assert roundto(-24500, -2) == -24500

; round to even
assert roundto(0.5, 1) + roundto(1.5, 1) + roundto(2.5, 1) + roundto(3.5, 1) + roundto(4.5, 1) == roundto(0.5 + 1.5 + 2.5 + 3.5 + 4.5, 1)
assert roundto(-0.5, 1) + roundto(-1.5, 1) + roundto(-2.5, 1) + roundto(-3.5, 1) + roundto(-4.5, 1) == roundto(-0.5 - 1.5 - 2.5 - 3.5 - 4.5, 1)

assert roundto(0.12345, 4) == 0.1234
assert roundto(0.9875, 3) == 0.988
assert roundto(-0.12345, 4) == -0.1234
assert roundto(-0.9875, 3) == -0.988
assert roundto(1234.5, 0) == 1234
assert roundto(367.5, 0) == 368
assert roundto(-1234.5, 0) == -1234
assert roundto(-367.5, 0) == -368
assert roundto(29500.00, -3) == 30000
assert roundto(72250, -2) == 72200
assert roundto(-29500.00, -3) == -30000
assert roundto(-72250, -2) == -72200

; Assertion in transactions, no error:
comment

While parsing posting:
  Account:NOK  0  = -700.67 NOK
                    ^^^^^^^^^^^
Error: Balance assertion off by -0.00 NOK (expected to see -700.67 NOK)
end comment

2024-02-01 Regular precision
    Account:NOK   (-roundto(12.34 NOK * 56.78, 2))
    Expenses:NOK  700.67 NOK
2024-02-02 Assertion
    Account:NOK  0  = -700.67 NOK

; Transaction balance, no error:
comment

> 2024-02-01 Excessive precision
>     Account:USD   (-roundto($12.34 * 56.78, 2))
>     Expenses:USD  $700.67
Unbalanced remainder is:
    $0.0000000000000
Amount to balance against:
  $700.6700000000000
Error: Transaction does not balance
end comment

commodity $
    format $1000.0000000000000
2024-02-01 Excessive precision
    Account:USD   (-roundto($12.34 * 56.78, 2))
    Expenses:USD  $700.67"""

    result = ledger_runner(
        command="bal --flat --no-total Account",
        journal=journal,
    )

    expected_stdout = """         -700.67 NOK  Account:NOK
 $-700.6700000000000  Account:USD"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2330_0_db2976(ledger_runner):
    """
    Source: 2330.test
    Command: bal --group-by 'payee' --invert ^Expenses:
    """
    journal = """2024/01/01 * Test1
    Expenses:Test                            $1.00
    Assets:Checking
2024/01/01 * Test2
    Expenses:Test                            $1.00
    Assets:Checking"""

    result = ledger_runner(
        command="bal --group-by 'payee' --invert ^Expenses:",
        journal=journal,
    )

    expected_stdout = """Test1
              $-1.00  Expenses:Test

Test2
              $-1.00  Expenses:Test"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2338_0_ff9c63(ledger_runner):
    """
    Source: 2338.test
    Command: bal
    """
    journal = """; Test for issue #2338
; Fixed by PR #2341: Avoid ctype abuse
; https://github.com/ledger/ledger/issues/2338
; UTF-8 encoding should be preserved in ledger print

2024/01/01 田中さん
    Expenses:食費        ¥1000
    Assets:現金"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """              ¥-1000  Assets:現金
               ¥1000  Expenses:食費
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


def test_regress_2348_0_c8a742(ledger_runner):
    """
    Source: 2348.test
    Command: xact --strict 2024/05/12 Foobar
    """
    journal = """2024/04/24 Foobar
    Expenses:Fournitures                                              25.00 EUR
    ; Tag: Hello
    Assets:Cash"""

    result = ledger_runner(
        command="xact --strict 2024/05/12 Foobar",
        journal=journal,
    )

    expected_stdout = """2024/05/12 Foobar
    Expenses:Fournitures                   25.00 EUR
    ; Tag: Hello
    Assets:Cash"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2403_0_66c2aa(ledger_runner):
    """
    Source: 2403.test
    Command: bal --percent
    """
    journal = """i 2025-01-21 08:00:00 dev:abc  payee
o 2025-01-21 08:45:00
i 2025-01-21 12:00:00 dev:xyz  payee
o 2025-01-21 12:30:00"""

    result = ledger_runner(
        command="bal --percent",
        journal=journal,
    )

    expected_stdout = """             100.00%  dev
              60.00%    abc
              40.00%    xyz"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2413_0_194708(ledger_runner):
    """
    Source: 2413.test
    Command: reg --effective
    """
    journal = """# Test case from issue #2413
# The xact command should use the last year directive (2025) when creating
# a new transaction with a partial date like "03-03"
#
# This test reproduces the exact examples from the issue report:
# https://github.com/ledger/ledger/issues/2413

# First example from the issue: multiple year directives
year 2021
year 2022
year 2023

year 2024
2024-03-03=03-07 * Shop  ; for =2024-03-07
    Expenses:Food                                 $9.00
    Account

year 2025
2025-03-03=03-06 Shop    ; for =2025-03-06
    Expenses:Food                                $10.00
    Account"""

    result = ledger_runner(
        command="reg --effective",
        journal=journal,
    )

    expected_stdout = """24-Mar-07 Shop                  Expenses:Food                 $9.00        $9.00
                                Account                      $-9.00            0
25-Mar-06 Shop                  Expenses:Food                $10.00       $10.00
                                Account                     $-10.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2413_1_d87dc3(ledger_runner):
    """
    Source: 2413.test
    Command: xact 03-03 Shop 10
    """
    journal = """# Test case from issue #2413
# The xact command should use the last year directive (2025) when creating
# a new transaction with a partial date like "03-03"
#
# This test reproduces the exact examples from the issue report:
# https://github.com/ledger/ledger/issues/2413

# First example from the issue: multiple year directives
year 2021
year 2022
year 2023

year 2024
2024-03-03=03-07 * Shop  ; for =2024-03-07
    Expenses:Food                                 $9.00
    Account

year 2025
2025-03-03=03-06 Shop    ; for =2025-03-06
    Expenses:Food                                $10.00
    Account"""

    result = ledger_runner(
        command="xact 03-03 Shop 10",
        journal=journal,
    )

    expected_stdout = """2025/03/03 Shop
    Expenses:Food                             $10.00
    Account"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2413_2_798d93(ledger_runner):
    """
    Source: 2413.test
    Command: xact 03/03 Shop 10
    """
    journal = """# Test case from issue #2413
# The xact command should use the last year directive (2025) when creating
# a new transaction with a partial date like "03-03"
#
# This test reproduces the exact examples from the issue report:
# https://github.com/ledger/ledger/issues/2413

# First example from the issue: multiple year directives
year 2021
year 2022
year 2023

year 2024
2024-03-03=03-07 * Shop  ; for =2024-03-07
    Expenses:Food                                 $9.00
    Account

year 2025
2025-03-03=03-06 Shop    ; for =2025-03-06
    Expenses:Food                                $10.00
    Account"""

    result = ledger_runner(
        command="xact 03/03 Shop 10",
        journal=journal,
    )

    expected_stdout = """2025/03/03 Shop
    Expenses:Food                             $10.00
    Account"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2468_0_33c0ee(ledger_runner):
    """
    Source: 2468.test
    Command: reg
    """
    journal = """# Test for issue #2468: Leap year date validation with apply year
# This test ensures that February 29 is correctly handled in leap years
# when using the "apply year" directive

apply year 2024

02/29 * Leap Year Transaction
  Expenses:Cash    $123.45
  Expenses:Misc

03/01 * Regular March Transaction
  Expenses:Food    $50.00
  Income

end apply year"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """24-Feb-29 Leap Year Transaction Expenses:Cash               $123.45      $123.45
                                Expenses:Misc              $-123.45            0
24-Mar-01 Regular March Trans.. Expenses:Food                $50.00       $50.00
                                Income                      $-50.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2468_fail_0_36cd38(ledger_runner):
    """
    Source: 2468_fail.test
    Command: source
    """
    journal = """# Test for issue #2468: Non-leap year should fail with February 29
# This test ensures that February 29 is correctly rejected in non-leap years

apply year 2023

02/29 * Invalid Transaction
  Expenses:Cash    $100.00
  Expenses:Misc

end apply year"""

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


def test_regress_2470_0_3ef72d(ledger_runner):
    """
    Source: 2470.test
    Command: --by-payee reg Z --invert
    """
    journal = """2025/01/01 Payee 1
    A  $-1.00
    Z

2025/01/02 Payee 1
    A  $-1.00
    Z

2025/01/03 Payee 2
    B  €-0.80
    Z  $1.00 @@ €0.80

2025/01/04 Payee 2
    B  €-0.80
    Z  $1.00 @@ €0.80

2025/01/05 Payee 3
    A  $-1.00
    Z

2025/01/06 Payee 3
    A  $-1.00
    Z"""

    result = ledger_runner(
        command="--by-payee reg Z --invert",
        journal=journal,
    )

    expected_stdout = """25-Jan-01 Payee 1               Z                            $-2.00       $-2.00
25-Jan-03 Payee 2               Z                            $-2.00       $-4.00
25-Jan-05 Payee 3               Z                            $-2.00       $-6.00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2481_0_4190da(ledger_runner):
    """
    Source: 2481.test
    Command: bal a -X e
    """
    journal = """# Test for issue #2481: --exchange option produces empty output due to commodity precision issues
# When a commodity is only defined in a price record (P directive), its precision
# should be inferred from the price amount, not default to 0.
#
# Original report syntax:
#   2222-01-01
#       a    1.0000000 g
#       b

P 2020-01-01 g 0.022 e

2222-01-01
    a    1.0000000 g
    b"""

    result = ledger_runner(
        command="bal a -X e",
        journal=journal,
    )

    expected_stdout = """              e0.022  a"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2481_1_4ddcd4(ledger_runner):
    """
    Source: 2481.test
    Command: bal -E -X e
    """
    journal = """# Test for issue #2481: --exchange option produces empty output due to commodity precision issues
# When a commodity is only defined in a price record (P directive), its precision
# should be inferred from the price amount, not default to 0.
#
# Original report syntax:
#   2222-01-01
#       a    1.0000000 g
#       b

P 2020-01-01 g 0.022 e

2222-01-01
    a    1.0000000 g
    b"""

    result = ledger_runner(
        command="bal -E -X e",
        journal=journal,
    )

    expected_stdout = """              e0.022  a
             e-0.022  b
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


def test_regress_2482_0_ff9c63(ledger_runner):
    """
    Source: 2482.test
    Command: bal
    """
    journal = """# Test for issue #2482: Automatic transaction does not match for some commodities
# When an auto-filled posting creates multiple balancing posts for different
# commodities, auto transactions should match all of them, not just the first
# one alphabetically.

= expr ( account =~ /^assets:/ & commodity == 'BTC' )
    (allocation:investments:crypto)       1

= expr ( account =~ /^assets:/ & commodity == 'USD' )
    (allocation:investments:cash)         1

2025/10/25 * BTC buy
    assets:crypto                             0.01 BTC (@@) 1000.00 USD
    expenses:crypto:fee                       0.00001 BTC
    assets:crypto                            -0.00001 BTC
    assets:crypto"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """         0.00999 BTC
            USD-1000  allocation:investments
            USD-1000    cash
         0.00999 BTC    crypto
         0.00999 BTC
            USD-1000  assets:crypto
         0.00001 BTC  expenses:crypto:fee
--------------------
         0.01999 BTC
            USD-2000"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2498_0_466b47(ledger_runner):
    """
    Source: 2498.test
    Command: bal --lots
    """
    journal = """2025/12/13 * Food
    expenses                                  100.00 Kc {{=5.00 EUR}}
    assets

2025/12/13 * Food
    expenses                                  200.00 Kc {=0.05 EUR}
    assets"""

    result = ledger_runner(
        command="bal --lots",
        journal=journal,
    )

    expected_stdout = """-300.00 Kc {=EUR0.05}  assets
300.00 Kc {=EUR0.05}  expenses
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


def test_regress_2512_delete_autoxact_0_ae79e9(ledger_runner):
    """
    Source: 2512_delete_autoxact.test
    Command: bal Expenses:Tax
    """
    journal = """; Test for PR #2512: Delete automated transactions
; https://github.com/ledger/ledger/pull/2512
; Test that delete command removes auto xact permanently

= "temp-tax" :: /^Income:/
    (Expenses:Tax:Estimate)               0.25

2024-01-01 Salary
    Income:Salary                        $1000
    Assets:Checking

= temp-tax delete

2024-02-01 Salary
    Income:Salary                        $1000
    Assets:Checking"""

    result = ledger_runner(
        command="bal Expenses:Tax",
        journal=journal,
    )

    expected_stdout = """                $250  Expenses:Tax:Estimate"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2512_disable_autoxact_0_4c4375(ledger_runner):
    """
    Source: 2512_disable_autoxact.test
    Command: bal Liabilities:Tithe
    """
    journal = """; Test for PR #2512: Disable automated transactions
; https://github.com/ledger/ledger/pull/2512
; Test that disable command prevents auto xact from being applied

= "tithe" :: /^Income:/
    (Liabilities:Tithe)                   0.10

2024-01-01 Salary
    Income:Salary                        $1000
    Assets:Checking

= tithe disable

2024-02-01 Salary
    Income:Salary                        $1000
    Assets:Checking"""

    result = ledger_runner(
        command="bal Liabilities:Tithe",
        journal=journal,
    )

    expected_stdout = """                $100  Liabilities:Tithe"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2512_duplicate_name_fail_0_ff9c63(ledger_runner):
    """
    Source: 2512_duplicate_name_fail.test
    Command: bal
    """
    journal = """; Test for PR #2512: Duplicate name error
; https://github.com/ledger/ledger/pull/2512
; Test that duplicate names produce an error

= "savings" :: /^Income:/
    (Assets:Savings)                      0.10

= "savings" :: /^Income:Bonus/
    (Assets:Savings)                      0.05

2024-01-01 Salary
    Income:Salary                        $1000
    Assets:Checking"""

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


def test_regress_2512_enable_autoxact_0_40f385(ledger_runner):
    """
    Source: 2512_enable_autoxact.test
    Command: bal Assets:Savings
    """
    journal = """; Test for PR #2512: Enable automated transactions
; https://github.com/ledger/ledger/pull/2512
; Test that enable command re-enables a previously disabled auto xact

= "savings" :: /^Income:/
    (Assets:Savings)                      0.10

= savings disable

2024-01-01 Salary
    Income:Salary                        $1000
    Assets:Checking

= savings enable

2024-02-01 Salary
    Income:Salary                        $1000
    Assets:Checking"""

    result = ledger_runner(
        command="bal Assets:Savings",
        journal=journal,
    )

    expected_stdout = """                $100  Assets:Savings"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2512_named_autoxact_0_40f385(ledger_runner):
    """
    Source: 2512_named_autoxact.test
    Command: bal Assets:Savings
    """
    journal = """; Test for PR #2512: Named automated transactions
; https://github.com/ledger/ledger/pull/2512
; Basic test for naming an automated transaction using :: syntax

= "savings" :: /^Income:/
    (Assets:Savings)                      0.10

2024-01-01 Salary
    Income:Salary                        $1000
    Assets:Checking

2024-01-15 Bonus
    Income:Bonus                          $500
    Assets:Checking"""

    result = ledger_runner(
        command="bal Assets:Savings",
        journal=journal,
    )

    expected_stdout = """                $150  Assets:Savings"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2512_pattern_match_0_ae79e9(ledger_runner):
    """
    Source: 2512_pattern_match.test
    Command: bal Expenses:Tax
    """
    journal = """; Test for PR #2512: Pattern matching for automated transaction commands
; https://github.com/ledger/ledger/pull/2512
; Test that pattern matching works for enable/disable commands

= "tax:federal" :: /^Income:/
    (Expenses:Tax:Federal)                0.22

= "tax:state" :: /^Income:/
    (Expenses:Tax:State)                  0.05

2024-01-01 Salary
    Income:Salary                        $1000
    Assets:Checking

= "tax:.*" disable

2024-02-01 Salary
    Income:Salary                        $1000
    Assets:Checking"""

    result = ledger_runner(
        command="bal Expenses:Tax",
        journal=journal,
    )

    expected_stdout = """                $270  Expenses:Tax
                $220    Federal
                 $50    State
--------------------
                $270"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2512_quoted_name_0_441e67(ledger_runner):
    """
    Source: 2512_quoted_name.test
    Command: bal Assets:Vacation
    """
    journal = """; Test for PR #2512: Quoted names with spaces
; https://github.com/ledger/ledger/pull/2512
; Test that quoted names with spaces work correctly

= "vacation fund" :: /^Income:Bonus/
    (Assets:Vacation)                     0.25

2024-01-01 Bonus
    Income:Bonus                         $1000
    Assets:Checking

= "vacation fund" disable

2024-06-01 Bonus
    Income:Bonus                         $1000
    Assets:Checking"""

    result = ledger_runner(
        command="bal Assets:Vacation",
        journal=journal,
    )

    expected_stdout = """                $250  Assets:Vacation"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2512_unquoted_name_0_4c4375(ledger_runner):
    """
    Source: 2512_unquoted_name.test
    Command: bal Liabilities:Tithe
    """
    journal = """; Test for PR #2512: Unquoted names
; https://github.com/ledger/ledger/pull/2512
; Test that unquoted (bare) names work correctly

= tithe :: /^Income:/
    (Liabilities:Tithe)                   0.10

2024-01-01 Salary
    Income:Salary                        $1000
    Assets:Checking"""

    result = ledger_runner(
        command="bal Liabilities:Tithe",
        journal=journal,
    )

    expected_stdout = """                $100  Liabilities:Tithe"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_25a099c9_0_434c9b(ledger_runner):
    """
    Source: 25A099C9.test
    Command: -f test/regress/25A099C9.dat reg
    """
    journal = """"""

    result = ledger_runner(
        command="-f test/regress/25A099C9.dat reg",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 29

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2ce7dadb_0_542dc6(ledger_runner):
    """
    Source: 2CE7DADB.test
    Command: --anon pricedb --format "%(date) %(amount)\n"
    """
    journal = """2012-01-01 * Buy AAA
    A         1 AAA @ 1.00 EUR
    B                -1.00 EUR

2012-02-01 * Buy AAA
    A         1 AAA @ 2.00 EUR
    B                -2.00 EUR"""

    result = ledger_runner(
        command="--anon pricedb --format \"%(date) %(amount)\\n\"",
        journal=journal,
    )

    expected_stdout = """2012/01/01 1.00 A
2012/02/01 2.00 A"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_2e3496bd_0_ff9c63(ledger_runner):
    """
    Source: 2E3496BD.test
    Command: bal
    """
    journal = """D 1,000.00 USD

2007-12-31 * Start of year / Opening balances.
  Account1   1000 EUR @ 1.6 USD
  Account2   -1000 EUR @ 1.5 USD"""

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


def test_regress_370_budget_period_days_0_6eea9c(ledger_runner):
    """
    Source: 370-budget_period_days.test
    Command: reg --budget --now=2010/06/13
    """
    journal = """;budgets care about start dates
~ every 14 days from 2010/02/23
    Expenses:Bills:Housecleaning        $85.00
    Assets:Bank:Checking

;before Sun aug 01 2010
;now is Mon jun 21 2010
;a Tuesday?
;"""

    result = ledger_runner(
        command="reg --budget --now=2010/06/13",
        journal=journal,
    )

    expected_stdout = """10-Feb-23 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-Feb-23 Budget transaction    Assets:Bank:Checking         $85.00            0
10-Mar-09 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-Mar-09 Budget transaction    Assets:Bank:Checking         $85.00            0
10-Mar-23 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-Mar-23 Budget transaction    Assets:Bank:Checking         $85.00            0
10-Apr-06 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-Apr-06 Budget transaction    Assets:Bank:Checking         $85.00            0
10-Apr-20 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-Apr-20 Budget transaction    Assets:Bank:Checking         $85.00            0
10-May-04 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-May-04 Budget transaction    Assets:Bank:Checking         $85.00            0
10-May-18 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-May-18 Budget transaction    Assets:Bank:Checking         $85.00            0
10-Jun-01 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-Jun-01 Budget transaction    Assets:Bank:Checking         $85.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_370_budget_period_weeks_0_6eea9c(ledger_runner):
    """
    Source: 370-budget_period_weeks.test
    Command: reg --budget --now=2010/06/13
    """
    journal = """;budgets care about start dates
~ every 2 weeks from 2010/02/23
    Expenses:Bills:Housecleaning        $85.00
    Assets:Bank:Checking

;before Sun aug 01 2010
;now is Mon jun 21 2010
;a Tuesday?
;"""

    result = ledger_runner(
        command="reg --budget --now=2010/06/13",
        journal=journal,
    )

    expected_stdout = """10-Feb-23 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-Feb-23 Budget transaction    Assets:Bank:Checking         $85.00            0
10-Feb-28 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-Feb-28 Budget transaction    Assets:Bank:Checking         $85.00            0
10-Mar-14 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-Mar-14 Budget transaction    Assets:Bank:Checking         $85.00            0
10-Mar-28 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-Mar-28 Budget transaction    Assets:Bank:Checking         $85.00            0
10-Apr-11 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-Apr-11 Budget transaction    Assets:Bank:Checking         $85.00            0
10-Apr-25 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-Apr-25 Budget transaction    Assets:Bank:Checking         $85.00            0
10-May-09 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-May-09 Budget transaction    Assets:Bank:Checking         $85.00            0
10-May-23 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-May-23 Budget transaction    Assets:Bank:Checking         $85.00            0
10-Jun-06 Budget transaction    Ex:Bills:Housecleaning      $-85.00      $-85.00
10-Jun-06 Budget transaction    Assets:Bank:Checking         $85.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_370_forecast_period_days_0_e33850(ledger_runner):
    """
    Source: 370-forecast_period_days.test
    Command: reg --forecast 'date <[2010/08/01]' --now=2010/06/13
    """
    journal = """;does not care about start date
~ every 14 days from 2010/02/23
    Expenses:Bills:Housecleaning        $85.00
    Assets:Bank:Checking

;before Sun aug 01 2010
;now is Mon jun 21 2010
;a Tuesday?
;forecasts period start is now first forecast transaction is now + 1 'tomorrow'"""

    result = ledger_runner(
        command="reg --forecast 'date <[2010/08/01]' --now=2010/06/13",
        journal=journal,
    )

    expected_stdout = """10-Jun-27 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Jun-27 Forecast transaction  Assets:Bank:Checking        $-85.00            0
10-Jul-11 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Jul-11 Forecast transaction  Assets:Bank:Checking        $-85.00            0
10-Jul-25 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Jul-25 Forecast transaction  Assets:Bank:Checking        $-85.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_370_forecast_period_weeks_0_56e095(ledger_runner):
    """
    Source: 370-forecast_period_weeks.test
    Command: reg --forecast 'date <[2010/08/01]' --now=2010/06/21
    """
    journal = """;Tuesday
~ every 2 weeks from 2010/02/23
    Expenses:Bills:Housecleaning        $85.00
    Assets:Bank:Checking

;before Sun aug 01 2010
;now is Mon jun 21 2010
;a Sunday"""

    result = ledger_runner(
        command="reg --forecast 'date <[2010/08/01]' --now=2010/06/21",
        journal=journal,
    )

    expected_stdout = """10-Jun-27 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Jun-27 Forecast transaction  Assets:Bank:Checking        $-85.00            0
10-Jul-11 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Jul-11 Forecast transaction  Assets:Bank:Checking        $-85.00            0
10-Jul-25 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Jul-25 Forecast transaction  Assets:Bank:Checking        $-85.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_370_period_0_a4cd03(ledger_runner):
    """
    Source: 370-period.test
    Command: period 'every 14 days from 2011/10/03'
    """
    journal = """;period days should not be aligned"""

    result = ledger_runner(
        command="period 'every 14 days from 2011/10/03'",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_EVERY: every
TOK_INT: 14
TOK_DAYS: days
TOK_SINCE: since
TOK_DATE:  year 2011 month Oct day 3
END_REACHED: <EOF>

--- Before stabilization ---
   range: from year 2011 month Oct day 3
duration: 14 days

--- After stabilization ---
   range: from year 2011 month Oct day 3
   start: 11-Oct-03
duration: 14 days

--- Sample dates in range (max. 20) ---
 1: 11-Oct-03 -- 11-Oct-16
 2: 11-Oct-17 -- 11-Oct-30
 3: 11-Oct-31 -- 11-Nov-13
 4: 11-Nov-14 -- 11-Nov-27
 5: 11-Nov-28 -- 11-Dec-11
 6: 11-Dec-12 -- 11-Dec-25
 7: 11-Dec-26 -- 12-Jan-08
 8: 12-Jan-09 -- 12-Jan-22
 9: 12-Jan-23 -- 12-Feb-05
10: 12-Feb-06 -- 12-Feb-19
11: 12-Feb-20 -- 12-Mar-04
12: 12-Mar-05 -- 12-Mar-18
13: 12-Mar-19 -- 12-Apr-01
14: 12-Apr-02 -- 12-Apr-15
15: 12-Apr-16 -- 12-Apr-29
16: 12-Apr-30 -- 12-May-13
17: 12-May-14 -- 12-May-27
18: 12-May-28 -- 12-Jun-10
19: 12-Jun-11 -- 12-Jun-24
20: 12-Jun-25 -- 12-Jul-08"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_370_period_1_2e5975(ledger_runner):
    """
    Source: 370-period.test
    Command: period 'every 1 weeks from 2011/10/03'
    """
    journal = """;period days should not be aligned"""

    result = ledger_runner(
        command="period 'every 1 weeks from 2011/10/03'",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_EVERY: every
TOK_INT: 1
TOK_WEEKS: weeks
TOK_SINCE: since
TOK_DATE:  year 2011 month Oct day 3
END_REACHED: <EOF>

--- Before stabilization ---
   range: from year 2011 month Oct day 3
duration: 1 week

--- After stabilization ---
   range: from year 2011 month Oct day 3
   start: 11-Oct-03
duration: 1 week

--- Sample dates in range (max. 20) ---
 1: 11-Oct-03 -- 11-Oct-08
 2: 11-Oct-09 -- 11-Oct-15
 3: 11-Oct-16 -- 11-Oct-22
 4: 11-Oct-23 -- 11-Oct-29
 5: 11-Oct-30 -- 11-Nov-05
 6: 11-Nov-06 -- 11-Nov-12
 7: 11-Nov-13 -- 11-Nov-19
 8: 11-Nov-20 -- 11-Nov-26
 9: 11-Nov-27 -- 11-Dec-03
10: 11-Dec-04 -- 11-Dec-10
11: 11-Dec-11 -- 11-Dec-17
12: 11-Dec-18 -- 11-Dec-24
13: 11-Dec-25 -- 11-Dec-31
14: 12-Jan-01 -- 12-Jan-07
15: 12-Jan-08 -- 12-Jan-14
16: 12-Jan-15 -- 12-Jan-21
17: 12-Jan-22 -- 12-Jan-28
18: 12-Jan-29 -- 12-Feb-04
19: 12-Feb-05 -- 12-Feb-11
20: 12-Feb-12 -- 12-Feb-18"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_370_period_2_44e149(ledger_runner):
    """
    Source: 370-period.test
    Command: period 'every 2 weeks from 2011/10/03'
    """
    journal = """;period days should not be aligned"""

    result = ledger_runner(
        command="period 'every 2 weeks from 2011/10/03'",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_EVERY: every
TOK_INT: 2
TOK_WEEKS: weeks
TOK_SINCE: since
TOK_DATE:  year 2011 month Oct day 3
END_REACHED: <EOF>

--- Before stabilization ---
   range: from year 2011 month Oct day 3
duration: 2 weeks

--- After stabilization ---
   range: from year 2011 month Oct day 3
   start: 11-Oct-03
duration: 2 weeks

--- Sample dates in range (max. 20) ---
 1: 11-Oct-03 -- 11-Oct-08
 2: 11-Oct-09 -- 11-Oct-22
 3: 11-Oct-23 -- 11-Nov-05
 4: 11-Nov-06 -- 11-Nov-19
 5: 11-Nov-20 -- 11-Dec-03
 6: 11-Dec-04 -- 11-Dec-17
 7: 11-Dec-18 -- 11-Dec-31
 8: 12-Jan-01 -- 12-Jan-14
 9: 12-Jan-15 -- 12-Jan-28
10: 12-Jan-29 -- 12-Feb-11
11: 12-Feb-12 -- 12-Feb-25
12: 12-Feb-26 -- 12-Mar-10
13: 12-Mar-11 -- 12-Mar-24
14: 12-Mar-25 -- 12-Apr-07
15: 12-Apr-08 -- 12-Apr-21
16: 12-Apr-22 -- 12-May-05
17: 12-May-06 -- 12-May-19
18: 12-May-20 -- 12-Jun-02
19: 12-Jun-03 -- 12-Jun-16
20: 12-Jun-17 -- 12-Jun-30"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_370_period_3_a761ac(ledger_runner):
    """
    Source: 370-period.test
    Command: period 'every 3 weeks from 2011/10/03'
    """
    journal = """;period days should not be aligned"""

    result = ledger_runner(
        command="period 'every 3 weeks from 2011/10/03'",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_EVERY: every
TOK_INT: 3
TOK_WEEKS: weeks
TOK_SINCE: since
TOK_DATE:  year 2011 month Oct day 3
END_REACHED: <EOF>

--- Before stabilization ---
   range: from year 2011 month Oct day 3
duration: 3 weeks

--- After stabilization ---
   range: from year 2011 month Oct day 3
   start: 11-Oct-03
duration: 3 weeks

--- Sample dates in range (max. 20) ---
 1: 11-Oct-03 -- 11-Oct-22
 2: 11-Oct-23 -- 11-Nov-12
 3: 11-Nov-13 -- 11-Dec-03
 4: 11-Dec-04 -- 11-Dec-24
 5: 11-Dec-25 -- 12-Jan-14
 6: 12-Jan-15 -- 12-Feb-04
 7: 12-Feb-05 -- 12-Feb-25
 8: 12-Feb-26 -- 12-Mar-17
 9: 12-Mar-18 -- 12-Apr-07
10: 12-Apr-08 -- 12-Apr-28
11: 12-Apr-29 -- 12-May-19
12: 12-May-20 -- 12-Jun-09
13: 12-Jun-10 -- 12-Jun-30
14: 12-Jul-01 -- 12-Jul-21
15: 12-Jul-22 -- 12-Aug-11
16: 12-Aug-12 -- 12-Sep-01
17: 12-Sep-02 -- 12-Sep-22
18: 12-Sep-23 -- 12-Oct-13
19: 12-Oct-14 -- 12-Nov-03
20: 12-Nov-04 -- 12-Nov-24"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_370_period_4_6eb689(ledger_runner):
    """
    Source: 370-period.test
    Command: period 'every 4 weeks from 2011/10/03'
    """
    journal = """;period days should not be aligned"""

    result = ledger_runner(
        command="period 'every 4 weeks from 2011/10/03'",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_EVERY: every
TOK_INT: 4
TOK_WEEKS: weeks
TOK_SINCE: since
TOK_DATE:  year 2011 month Oct day 3
END_REACHED: <EOF>

--- Before stabilization ---
   range: from year 2011 month Oct day 3
duration: 4 weeks

--- After stabilization ---
   range: from year 2011 month Oct day 3
   start: 11-Oct-03
duration: 4 weeks

--- Sample dates in range (max. 20) ---
 1: 11-Oct-03 -- 11-Oct-22
 2: 11-Oct-23 -- 11-Nov-19
 3: 11-Nov-20 -- 11-Dec-17
 4: 11-Dec-18 -- 12-Jan-14
 5: 12-Jan-15 -- 12-Feb-11
 6: 12-Feb-12 -- 12-Mar-10
 7: 12-Mar-11 -- 12-Apr-07
 8: 12-Apr-08 -- 12-May-05
 9: 12-May-06 -- 12-Jun-02
10: 12-Jun-03 -- 12-Jun-30
11: 12-Jul-01 -- 12-Jul-28
12: 12-Jul-29 -- 12-Aug-25
13: 12-Aug-26 -- 12-Sep-22
14: 12-Sep-23 -- 12-Oct-20
15: 12-Oct-21 -- 12-Nov-17
16: 12-Nov-18 -- 12-Dec-15
17: 12-Dec-16 -- 13-Jan-12
18: 13-Jan-13 -- 13-Feb-09
19: 13-Feb-10 -- 13-Mar-09
20: 13-Mar-10 -- 13-Apr-06"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_370_period_5_6b5003(ledger_runner):
    """
    Source: 370-period.test
    Command: period 'every 5 weeks from 2011/10/03'
    """
    journal = """;period days should not be aligned"""

    result = ledger_runner(
        command="period 'every 5 weeks from 2011/10/03'",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_EVERY: every
TOK_INT: 5
TOK_WEEKS: weeks
TOK_SINCE: since
TOK_DATE:  year 2011 month Oct day 3
END_REACHED: <EOF>

--- Before stabilization ---
   range: from year 2011 month Oct day 3
duration: 5 weeks

--- After stabilization ---
   range: from year 2011 month Oct day 3
   start: 11-Oct-03
duration: 5 weeks

--- Sample dates in range (max. 20) ---
 1: 11-Oct-03 -- 11-Oct-22
 2: 11-Oct-23 -- 11-Nov-26
 3: 11-Nov-27 -- 11-Dec-31
 4: 12-Jan-01 -- 12-Feb-04
 5: 12-Feb-05 -- 12-Mar-10
 6: 12-Mar-11 -- 12-Apr-14
 7: 12-Apr-15 -- 12-May-19
 8: 12-May-20 -- 12-Jun-23
 9: 12-Jun-24 -- 12-Jul-28
10: 12-Jul-29 -- 12-Sep-01
11: 12-Sep-02 -- 12-Oct-06
12: 12-Oct-07 -- 12-Nov-10
13: 12-Nov-11 -- 12-Dec-15
14: 12-Dec-16 -- 13-Jan-19
15: 13-Jan-20 -- 13-Feb-23
16: 13-Feb-24 -- 13-Mar-30
17: 13-Mar-31 -- 13-May-04
18: 13-May-05 -- 13-Jun-08
19: 13-Jun-09 -- 13-Jul-13
20: 13-Jul-14 -- 13-Aug-17"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_370_period_6_394705(ledger_runner):
    """
    Source: 370-period.test
    Command: period 'every 6 weeks from 2011/10/03'
    """
    journal = """;period days should not be aligned"""

    result = ledger_runner(
        command="period 'every 6 weeks from 2011/10/03'",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_EVERY: every
TOK_INT: 6
TOK_WEEKS: weeks
TOK_SINCE: since
TOK_DATE:  year 2011 month Oct day 3
END_REACHED: <EOF>

--- Before stabilization ---
   range: from year 2011 month Oct day 3
duration: 6 weeks

--- After stabilization ---
   range: from year 2011 month Oct day 3
   start: 11-Oct-03
duration: 6 weeks

--- Sample dates in range (max. 20) ---
 1: 11-Oct-03 -- 11-Oct-22
 2: 11-Oct-23 -- 11-Dec-03
 3: 11-Dec-04 -- 12-Jan-14
 4: 12-Jan-15 -- 12-Feb-25
 5: 12-Feb-26 -- 12-Apr-07
 6: 12-Apr-08 -- 12-May-19
 7: 12-May-20 -- 12-Jun-30
 8: 12-Jul-01 -- 12-Aug-11
 9: 12-Aug-12 -- 12-Sep-22
10: 12-Sep-23 -- 12-Nov-03
11: 12-Nov-04 -- 12-Dec-15
12: 12-Dec-16 -- 13-Jan-26
13: 13-Jan-27 -- 13-Mar-09
14: 13-Mar-10 -- 13-Apr-20
15: 13-Apr-21 -- 13-Jun-01
16: 13-Jun-02 -- 13-Jul-13
17: 13-Jul-14 -- 13-Aug-24
18: 13-Aug-25 -- 13-Oct-05
19: 13-Oct-06 -- 13-Nov-16
20: 13-Nov-17 -- 13-Dec-28"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_370_period_7_cf7910(ledger_runner):
    """
    Source: 370-period.test
    Command: period 'every 7 weeks from 2011/10/03'
    """
    journal = """;period days should not be aligned"""

    result = ledger_runner(
        command="period 'every 7 weeks from 2011/10/03'",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_EVERY: every
TOK_INT: 7
TOK_WEEKS: weeks
TOK_SINCE: since
TOK_DATE:  year 2011 month Oct day 3
END_REACHED: <EOF>

--- Before stabilization ---
   range: from year 2011 month Oct day 3
duration: 7 weeks

--- After stabilization ---
   range: from year 2011 month Oct day 3
   start: 11-Oct-03
duration: 7 weeks

--- Sample dates in range (max. 20) ---
 1: 11-Oct-03 -- 11-Nov-12
 2: 11-Nov-13 -- 11-Dec-31
 3: 12-Jan-01 -- 12-Feb-18
 4: 12-Feb-19 -- 12-Apr-07
 5: 12-Apr-08 -- 12-May-26
 6: 12-May-27 -- 12-Jul-14
 7: 12-Jul-15 -- 12-Sep-01
 8: 12-Sep-02 -- 12-Oct-20
 9: 12-Oct-21 -- 12-Dec-08
10: 12-Dec-09 -- 13-Jan-26
11: 13-Jan-27 -- 13-Mar-16
12: 13-Mar-17 -- 13-May-04
13: 13-May-05 -- 13-Jun-22
14: 13-Jun-23 -- 13-Aug-10
15: 13-Aug-11 -- 13-Sep-28
16: 13-Sep-29 -- 13-Nov-16
17: 13-Nov-17 -- 14-Jan-04
18: 14-Jan-05 -- 14-Feb-22
19: 14-Feb-23 -- 14-Apr-12
20: 14-Apr-13 -- 14-May-31"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_370_period_8_360eef(ledger_runner):
    """
    Source: 370-period.test
    Command: period 'every 8 weeks from 2011/10/03'
    """
    journal = """;period days should not be aligned"""

    result = ledger_runner(
        command="period 'every 8 weeks from 2011/10/03'",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_EVERY: every
TOK_INT: 8
TOK_WEEKS: weeks
TOK_SINCE: since
TOK_DATE:  year 2011 month Oct day 3
END_REACHED: <EOF>

--- Before stabilization ---
   range: from year 2011 month Oct day 3
duration: 8 weeks

--- After stabilization ---
   range: from year 2011 month Oct day 3
   start: 11-Oct-03
duration: 8 weeks

--- Sample dates in range (max. 20) ---
 1: 11-Oct-03 -- 11-Nov-19
 2: 11-Nov-20 -- 12-Jan-14
 3: 12-Jan-15 -- 12-Mar-10
 4: 12-Mar-11 -- 12-May-05
 5: 12-May-06 -- 12-Jun-30
 6: 12-Jul-01 -- 12-Aug-25
 7: 12-Aug-26 -- 12-Oct-20
 8: 12-Oct-21 -- 12-Dec-15
 9: 12-Dec-16 -- 13-Feb-09
10: 13-Feb-10 -- 13-Apr-06
11: 13-Apr-07 -- 13-Jun-01
12: 13-Jun-02 -- 13-Jul-27
13: 13-Jul-28 -- 13-Sep-21
14: 13-Sep-22 -- 13-Nov-16
15: 13-Nov-17 -- 14-Jan-11
16: 14-Jan-12 -- 14-Mar-08
17: 14-Mar-09 -- 14-May-03
18: 14-May-04 -- 14-Jun-28
19: 14-Jun-29 -- 14-Aug-23
20: 14-Aug-24 -- 14-Oct-18"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_370_period_9_921b95(ledger_runner):
    """
    Source: 370-period.test
    Command: period 'every 9 weeks from 2011/10/03'
    """
    journal = """;period days should not be aligned"""

    result = ledger_runner(
        command="period 'every 9 weeks from 2011/10/03'",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_EVERY: every
TOK_INT: 9
TOK_WEEKS: weeks
TOK_SINCE: since
TOK_DATE:  year 2011 month Oct day 3
END_REACHED: <EOF>

--- Before stabilization ---
   range: from year 2011 month Oct day 3
duration: 9 weeks

--- After stabilization ---
   range: from year 2011 month Oct day 3
   start: 11-Oct-03
duration: 9 weeks

--- Sample dates in range (max. 20) ---
 1: 11-Oct-03 -- 11-Nov-12
 2: 11-Nov-13 -- 12-Jan-14
 3: 12-Jan-15 -- 12-Mar-17
 4: 12-Mar-18 -- 12-May-19
 5: 12-May-20 -- 12-Jul-21
 6: 12-Jul-22 -- 12-Sep-22
 7: 12-Sep-23 -- 12-Nov-24
 8: 12-Nov-25 -- 13-Jan-26
 9: 13-Jan-27 -- 13-Mar-30
10: 13-Mar-31 -- 13-Jun-01
11: 13-Jun-02 -- 13-Aug-03
12: 13-Aug-04 -- 13-Oct-05
13: 13-Oct-06 -- 13-Dec-07
14: 13-Dec-08 -- 14-Feb-08
15: 14-Feb-09 -- 14-Apr-12
16: 14-Apr-13 -- 14-Jun-14
17: 14-Jun-15 -- 14-Aug-16
18: 14-Aug-17 -- 14-Oct-18
19: 14-Oct-19 -- 14-Dec-20
20: 14-Dec-21 -- 15-Feb-21"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_370_period_10_5077a9(ledger_runner):
    """
    Source: 370-period.test
    Command: period 'every 10 weeks from 2011/10/03'
    """
    journal = """;period days should not be aligned"""

    result = ledger_runner(
        command="period 'every 10 weeks from 2011/10/03'",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_EVERY: every
TOK_INT: 10
TOK_WEEKS: weeks
TOK_SINCE: since
TOK_DATE:  year 2011 month Oct day 3
END_REACHED: <EOF>

--- Before stabilization ---
   range: from year 2011 month Oct day 3
duration: 10 weeks

--- After stabilization ---
   range: from year 2011 month Oct day 3
   start: 11-Oct-03
duration: 10 weeks

--- Sample dates in range (max. 20) ---
 1: 11-Oct-03 -- 11-Oct-22
 2: 11-Oct-23 -- 11-Dec-31
 3: 12-Jan-01 -- 12-Mar-10
 4: 12-Mar-11 -- 12-May-19
 5: 12-May-20 -- 12-Jul-28
 6: 12-Jul-29 -- 12-Oct-06
 7: 12-Oct-07 -- 12-Dec-15
 8: 12-Dec-16 -- 13-Feb-23
 9: 13-Feb-24 -- 13-May-04
10: 13-May-05 -- 13-Jul-13
11: 13-Jul-14 -- 13-Sep-21
12: 13-Sep-22 -- 13-Nov-30
13: 13-Dec-01 -- 14-Feb-08
14: 14-Feb-09 -- 14-Apr-19
15: 14-Apr-20 -- 14-Jun-28
16: 14-Jun-29 -- 14-Sep-06
17: 14-Sep-07 -- 14-Nov-15
18: 14-Nov-16 -- 15-Jan-24
19: 15-Jan-25 -- 15-Apr-04
20: 15-Apr-05 -- 15-Jun-13"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_373540cc_0_7dc86c(ledger_runner):
    """
    Source: 373540CC.test
    Command: bal --sort total --flat -X '$' not '(Income|Liabilities)'
    """
    journal = """2004/05/27 Book Store
    Expenses:Books                 20 BOOK @ $10
    Liabilities:MasterCard        $-200.00"""

    result = ledger_runner(
        command="bal --sort total --flat -X '$' not '(Income|Liabilities)'",
        journal=journal,
    )

    expected_stdout = """             $200.00  Expenses:Books"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_375_0_6a366e(ledger_runner):
    """
    Source: 375.test
    Command: reg -p "until Feb 2009"
    """
    journal = """2009-01-01 * Jan 09
    Assets:Current               100.00 EUR
    Income:Salary

2009-02-01 * Feb 09
    Assets:Current               100.00 EUR
    Income:Salary

2009-03-01 * Mar 09
    Assets:Current               100.00 EUR
    Income:Salary

2010-01-01 * Jan 10
    Assets:Current               100.00 EUR
    Income:Salary

2010-02-01 * Feb 10
    Assets:Current               100.00 EUR
    Income:Salary"""

    result = ledger_runner(
        command="reg -p \"until Feb 2009\"",
        journal=journal,
    )

    expected_stdout = """09-Jan-01 Jan 09                Assets:Current           100.00 EUR   100.00 EUR
                                Income:Salary           -100.00 EUR            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_375_1_91cb8a(ledger_runner):
    """
    Source: 375.test
    Command: reg -p "until February 2009"
    """
    journal = """2009-01-01 * Jan 09
    Assets:Current               100.00 EUR
    Income:Salary

2009-02-01 * Feb 09
    Assets:Current               100.00 EUR
    Income:Salary

2009-03-01 * Mar 09
    Assets:Current               100.00 EUR
    Income:Salary

2010-01-01 * Jan 10
    Assets:Current               100.00 EUR
    Income:Salary

2010-02-01 * Feb 10
    Assets:Current               100.00 EUR
    Income:Salary"""

    result = ledger_runner(
        command="reg -p \"until February 2009\"",
        journal=journal,
    )

    expected_stdout = """09-Jan-01 Jan 09                Assets:Current           100.00 EUR   100.00 EUR
                                Income:Salary           -100.00 EUR            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_375_2_216d9f(ledger_runner):
    """
    Source: 375.test
    Command: reg -p "in Feb 2009"
    """
    journal = """2009-01-01 * Jan 09
    Assets:Current               100.00 EUR
    Income:Salary

2009-02-01 * Feb 09
    Assets:Current               100.00 EUR
    Income:Salary

2009-03-01 * Mar 09
    Assets:Current               100.00 EUR
    Income:Salary

2010-01-01 * Jan 10
    Assets:Current               100.00 EUR
    Income:Salary

2010-02-01 * Feb 10
    Assets:Current               100.00 EUR
    Income:Salary"""

    result = ledger_runner(
        command="reg -p \"in Feb 2009\"",
        journal=journal,
    )

    expected_stdout = """09-Feb-01 Feb 09                Assets:Current           100.00 EUR   100.00 EUR
                                Income:Salary           -100.00 EUR            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_383_0_cf5eae(ledger_runner):
    """
    Source: 383.test
    Command: bal Assets:Investments --lots --date-format %Y.%m.%d
    """
    journal = """--input-date-format %Y:%m:%d

D 1000.00 GBP

2014:05:12 * Test
    Assets:Investments       100 AA {2.00 GBP} [2014:01:01] @@ 200.00 GBP
    Equity:Opening balance"""

    result = ledger_runner(
        command="bal Assets:Investments --lots --date-format %Y.%m.%d",
        journal=journal,
    )

    expected_stdout = """100 AA {2.00 GBP} [2014.01.01]  Assets:Investments"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_383_1_888fcf(ledger_runner):
    """
    Source: 383.test
    Command: bal Assets:Investments --lots --date-format %Y/%m/%d
    """
    journal = """--input-date-format %Y:%m:%d

D 1000.00 GBP

2014:05:12 * Test
    Assets:Investments       100 AA {2.00 GBP} [2014:01:01] @@ 200.00 GBP
    Equity:Opening balance"""

    result = ledger_runner(
        command="bal Assets:Investments --lots --date-format %Y/%m/%d",
        journal=journal,
    )

    expected_stdout = """100 AA {2.00 GBP} [2014/01/01]  Assets:Investments"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_383_2_f12077(ledger_runner):
    """
    Source: 383.test
    Command: bal Assets:Investments --lots --date-format %Y:%m:%d
    """
    journal = """--input-date-format %Y:%m:%d

D 1000.00 GBP

2014:05:12 * Test
    Assets:Investments       100 AA {2.00 GBP} [2014:01:01] @@ 200.00 GBP
    Equity:Opening balance"""

    result = ledger_runner(
        command="bal Assets:Investments --lots --date-format %Y:%m:%d",
        journal=journal,
    )

    expected_stdout = """100 AA {2.00 GBP} [2014:01:01]  Assets:Investments"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_383_3_b46342(ledger_runner):
    """
    Source: 383.test
    Command: bal Assets:Investments --lots --date-format %Y-%m-%d
    """
    journal = """--input-date-format %Y:%m:%d

D 1000.00 GBP

2014:05:12 * Test
    Assets:Investments       100 AA {2.00 GBP} [2014:01:01] @@ 200.00 GBP
    Equity:Opening balance"""

    result = ledger_runner(
        command="bal Assets:Investments --lots --date-format %Y-%m-%d",
        journal=journal,
    )

    expected_stdout = """100 AA {2.00 GBP} [2014-01-01]  Assets:Investments"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_383_4_90d165(ledger_runner):
    """
    Source: 383.test
    Command: bal Assets:Investments --lots --date-format %y-%b-%d
    """
    journal = """--input-date-format %Y:%m:%d

D 1000.00 GBP

2014:05:12 * Test
    Assets:Investments       100 AA {2.00 GBP} [2014:01:01] @@ 200.00 GBP
    Equity:Opening balance"""

    result = ledger_runner(
        command="bal Assets:Investments --lots --date-format %y-%b-%d",
        journal=journal,
    )

    expected_stdout = """100 AA {2.00 GBP} [14-Jan-01]  Assets:Investments"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_3aab00ed_0_360008(ledger_runner):
    """
    Source: 3AAB00ED.test
    Command: --sort d -p "until 2010" reg
    """
    journal = """; Test for: --sort d not working with -p

2009-01-01 Opening Balances
    Assets:Checking    100.00 EUR
    Equity:Opening Balances

2009-03-01 Test
    Expenses:Phone      10.00 EUR
    Assets:Checking

2009-02-01 Test
    Expenses:Phone      10.00 EUR
    Assets:Checking"""

    result = ledger_runner(
        command="--sort d -p \"until 2010\" reg",
        journal=journal,
    )

    expected_stdout = """09-Jan-01 Opening Balances      Assets:Checking          100.00 EUR   100.00 EUR
                                Equit:Opening Balances  -100.00 EUR            0
09-Feb-01 Test                  Expenses:Phone            10.00 EUR    10.00 EUR
                                Assets:Checking          -10.00 EUR            0
09-Mar-01 Test                  Expenses:Phone            10.00 EUR    10.00 EUR
                                Assets:Checking          -10.00 EUR            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_3ab70168_0_ff9c63(ledger_runner):
    """
    Source: 3AB70168.test
    Command: bal
    """
    journal = """i 2007/03/01 23:00:00 A
o 2007/03/02 01:00:00
i 2007/03/11 23:00:00 B
o 2007/03/12 01:00:00"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """               2.00h  A
               2.00h  B
--------------------
               4.00h"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_3fe26304_0_45e576(ledger_runner):
    """
    Source: 3FE26304.test
    Command: bal -X \$ sub1
    """
    journal = """N $
P 2010/09/28 20:43:24 E $3.700
P 2010/09/28 20:43:25 A $5.230
P 2010/09/28 20:43:26 D $34.020
P 2010/09/28 20:43:27 C $12.370
P 2010/09/28 20:43:28 F $39.700
P 2010/09/28 20:43:29 B $39.430
P 2010/09/29 13:50:15 E $3.720
P 2010/09/29 13:50:15 A $5.240
P 2010/09/29 13:50:17 D $33.920
P 2010/09/29 13:50:18 C $12.310
P 2010/09/29 13:50:19 B $39.830

2010/04/04 * Opening Balance
 Assets:Sub1                       100 A @ $0.01
 Equity:Opening Balances

2010/04/04 * Opening Balance
 Assets:Sub1                       100 B @ $32.27
 Equity:Opening Balances

2010/04/04 * Opening Balance
 Assets:Sub1                       100 C @ $11.30
 Equity:Opening Balances

2010/04/04 * Opening Balance
 Assets:Sub1                       100 D @ $20.30
 Equity:Opening Balances

2010/04/04 * Opening Balance
 Assets:Sub1:Leftovers     $6.79
 Equity:Opening Balances

2010/04/04 * Opening Balance
 Assets:Sub1                       11 D
 Equity:Opening Balances

2010/04/04 * Opening Balance
 Assets:Sub1                       100 E @ $2.97
 Equity:Opening Balances

2010/05/18=2010/05/21 * FOO
 Assets:Sub1           200 F @ $27.190
 Expenses:Qux         $29.95
 Assets:Sub2

2010/07/02 * BAR
 Income:D                      -$169.65
 Assets:Sub2        $32.50
 Assets:Sub1                       6 D @ $22.64
 Assets:Sub1:Leftovers"""

    result = ledger_runner(
        command="bal -X \\$ sub1",
        journal=journal,
    )

    expected_stdout = """           $18026.74  Assets:Sub1
               $8.10    Leftovers
--------------------
           $18026.74"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_3fe26304_1_93f93d(ledger_runner):
    """
    Source: 3FE26304.test
    Command: reg -X \$ sub1 --now=2012/03/14
    """
    journal = """N $
P 2010/09/28 20:43:24 E $3.700
P 2010/09/28 20:43:25 A $5.230
P 2010/09/28 20:43:26 D $34.020
P 2010/09/28 20:43:27 C $12.370
P 2010/09/28 20:43:28 F $39.700
P 2010/09/28 20:43:29 B $39.430
P 2010/09/29 13:50:15 E $3.720
P 2010/09/29 13:50:15 A $5.240
P 2010/09/29 13:50:17 D $33.920
P 2010/09/29 13:50:18 C $12.310
P 2010/09/29 13:50:19 B $39.830

2010/04/04 * Opening Balance
 Assets:Sub1                       100 A @ $0.01
 Equity:Opening Balances

2010/04/04 * Opening Balance
 Assets:Sub1                       100 B @ $32.27
 Equity:Opening Balances

2010/04/04 * Opening Balance
 Assets:Sub1                       100 C @ $11.30
 Equity:Opening Balances

2010/04/04 * Opening Balance
 Assets:Sub1                       100 D @ $20.30
 Equity:Opening Balances

2010/04/04 * Opening Balance
 Assets:Sub1:Leftovers     $6.79
 Equity:Opening Balances

2010/04/04 * Opening Balance
 Assets:Sub1                       11 D
 Equity:Opening Balances

2010/04/04 * Opening Balance
 Assets:Sub1                       100 E @ $2.97
 Equity:Opening Balances

2010/05/18=2010/05/21 * FOO
 Assets:Sub1           200 F @ $27.190
 Expenses:Qux         $29.95
 Assets:Sub2

2010/07/02 * BAR
 Income:D                      -$169.65
 Assets:Sub2        $32.50
 Assets:Sub1                       6 D @ $22.64
 Assets:Sub1:Leftovers"""

    result = ledger_runner(
        command="reg -X \\$ sub1 --now=2012/03/14",
        journal=journal,
    )

    expected_stdout = """10-Apr-04 Opening Balance       Assets:Sub1                   $1.00        $1.00
10-Apr-04 Opening Balance       Assets:Sub1                $3227.00     $3228.00
10-Apr-04 Opening Balance       Assets:Sub1                $1130.00     $4358.00
10-Apr-04 Opening Balance       Assets:Sub1                $2030.00     $6388.00
10-Apr-04 Opening Balance       Assets:Sub1:Leftovers         $6.79     $6394.79
10-Apr-04 Opening Balance       Assets:Sub1                 $223.30     $6618.09
10-Apr-04 Opening Balance       Assets:Sub1                 $297.00     $6915.09
10-May-18 FOO                   Assets:Sub1                $5438.00    $12353.09
10-Jul-02 Commodities revalued  <Revalued>                  $259.74    $12612.83
10-Jul-02 BAR                   Assets:Sub1                 $135.84    $12748.67
                                Assets:Sub1:Leftovers         $1.31    $12749.98
10-Sep-29 Commodities revalued  <Revalued>                 $5251.46    $18001.44
12-Mar-14 Commodities revalued  <Revalued>                   $25.30    $18026.74"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_4509f714_0_494500(ledger_runner):
    """
    Source: 4509F714.test
    Command: bal --exchange=€
    """
    journal = """P 2008/01/01 $ €1

2008/01/11 LIAT
   Expenses:Travel:Airfare  $40.00
   Liabilities:MasterCard

2008/02/05 CTX
   Expenses:Travel:Auto  €240.38
   Liabilities:MasterCard"""

    result = ledger_runner(
        command="bal --exchange=€",
        journal=journal,
    )

    expected_stdout = """             €280.38  Expenses:Travel
              €40.00    Airfare
             €240.38    Auto
            €-280.38  Liabilities:MasterCard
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


def test_regress_4509f714_1_1794d7(ledger_runner):
    """
    Source: 4509F714.test
    Command: bal --exchange=€ --percent
    """
    journal = """P 2008/01/01 $ €1

2008/01/11 LIAT
   Expenses:Travel:Airfare  $40.00
   Liabilities:MasterCard

2008/02/05 CTX
   Expenses:Travel:Auto  €240.38
   Liabilities:MasterCard"""

    result = ledger_runner(
        command="bal --exchange=€ --percent",
        journal=journal,
    )

    expected_stdout = """             100.00%  Expenses:Travel
              14.27%    Airfare
              85.73%    Auto
             100.00%  Liabilities:MasterCard"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_461980a1_0_ff9c63(ledger_runner):
    """
    Source: 461980A1.test
    Command: bal
    """
    journal = """2008/01/01 one
  test:a  1
  test:b"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """                   0  test
                   1    a
                  -1    b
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


def test_regress_47c579b8_0_e676f7(ledger_runner):
    """
    Source: 47C579B8.test
    Command: --decimal-comma --percent balance
    """
    journal = """2008/01/11 LIAT
    Expenses:Travel:Airfare                    40,00 €
    Liabilities:MasterCard                      

2008/01/14 cheaptickets.com
    Expenses:Travel:Airfare                   182,19 €
    Liabilities:MasterCard                      

2008/02/05 CTX
    Expenses:Travel:Auto                      240,38 €
    Liabilities:MasterCard                      

2008/02/05 UNITED
    Expenses:Travel:Airfare                   238,80 €
    Liabilities:MasterCard                      

2008/02/05 UNITED
    Expenses:Travel:Airfare                   238,80 €
    Liabilities:MasterCard                      

2008/02/22 BUDGET RENT-A-CAR
    Expenses:Travel:Auto                       40,59 €
    Liabilities:MasterCard                      

2008/03/16 IBERIA
    Expenses:Travel:Airfare                  1231,60 €
    Liabilities:MasterCard                      

2008/03/16 IBERIA
    Expenses:Travel:Airfare                  1231,60 €
    Liabilities:MasterCard                      

2008/04/03 AMERICAN
    Expenses:Travel:Airfare                   155,86 €
    Liabilities:MasterCard                      

2008/04/03 AMERICAN
    Expenses:Travel:Airfare                   155,86 €
    Liabilities:MasterCard                      

2008/04/30 UNITED
    Expenses:Travel:Airfare                   437,21 €
    Liabilities:MasterCard                      

2008/04/30 UNITED
    Expenses:Travel:Airfare                   437,21 €
    Liabilities:MasterCard                      

2008/08/08 BCIS I-131 FILING FEE-
    Expenses:Travel:Passport                  170,00 €
    Liabilities:MasterCard                      

2008/09/06 AMERICAN
    Expenses:Travel:Airfare                   912,60 €
    Liabilities:MasterCard                      

2008/09/06 AMERICAN
    Expenses:Travel:Airfare                   912,60 €
    Liabilities:MasterCard                      

2008/09/22 AGNT FEE
    Expenses:Travel:Airfare                    70,00 €
    Liabilities:MasterCard                      

2008/09/22 DELTA
    Expenses:Travel:Airfare                   806,20 €
    Liabilities:MasterCard                      

2008/09/22 DELTA
    Expenses:Travel:Airfare                   806,20 €
    Liabilities:MasterCard                      

2008/09/22 LIAT 1974 LIMITED
    Expenses:Travel:Airfare                   418,34 €
    Liabilities:MasterCard                      

2008/12/26 U.S. Department of State
    Expenses:Travel:Passport                  127,00 €
    Assets:Checking                             

2008/12/26 U.S. Department of State
    Expenses:Travel:Passport                  127,00 €
    Assets:Checking"""

    result = ledger_runner(
        command="--decimal-comma --percent balance",
        journal=journal,
    )

    expected_stdout = """             100.00%  Assets:Checking
             100.00%  Expenses:Travel
              92.15%    Airfare
               3.13%    Auto
               4.72%    Passport
             100.00%  Liabilities:MasterCard"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_516_0_d4f4d8(ledger_runner):
    """
    Source: 516.test
    Command: cleared --file test/input/parsing.dat --cleared-format "%-30(account) %15(get_at
    """
    journal = """"""

    result = ledger_runner(
        command="cleared --file test/input/parsing.dat --cleared-format \"%-30(account) %15(get_at(total_expr, 0)) %15(get_at(total_expr, 1))\\n%/\"",
        journal=journal,
    )

    expected_stdout = """Assets                                     $30               0
Income                                    $-30               0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_525_0_ff9c63(ledger_runner):
    """
    Source: 525.test
    Command: bal
    """
    journal = """; Test for issue #525
; Fixed by PR #552: Fix auto xact posts not getting applied to account total durring journal parse
; https://github.com/ledger/ledger/issues/525
; Balance assignment not working with automated transaction

= /^Expenses:/
        [Assets:Budget:$account]     -1.0
        [Assets:Checking]             1.0

2018/01/02 * Walmart
    Expenses:Food:Groceries             $18.00
    Assets:Checking

2018/01/02 * Zero-based Budget
    [Assets:Checking]              = $0.00"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """             $-18.00  Assets:Budget:Expenses:Food:Groceries
              $18.00  Expenses:Food:Groceries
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


def test_regress_53bced29_0_1b6a41(ledger_runner):
    """
    Source: 53BCED29.test
    Command: bal -V
    """
    journal = """D $1,000.00

; payroll taxes
= /^Payroll/
  Liabilities:Taxes:CFICA  0.062
  Liabilities:Taxes:CMED   0.0145
  $account:EFICA   -0.062
  $account:EMED    -0.0145

; Hourly rates for each employee, as commodity prices.
P 2010/01/01 EONE $15.00

; Payroll transactions
2010/05/18  Payroll from May 2nd to May 15th for Employee1
  Assets:Checking    20 EONE
  Payroll:Employee1"""

    result = ledger_runner(
        command="bal -V",
        journal=journal,
    )

    expected_stdout = """             $300.00  Assets:Checking
             $-22.95  Liabilities:Taxes
             $-18.60    CFICA
              $-4.35    CMED
            $-277.05  Payroll:Employee1
              $18.60    EFICA
               $4.35    EMED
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


def test_regress_543_a_0_5e74aa(ledger_runner):
    """
    Source: 543_a.test
    Command: bal Assets
    """
    journal = """2018/01/01 * Opening Balance
    Assets:Checking                             $100.00
    Equity:Opening Balances

2018/01/01 * Budget
    [Assets:Checking]                           -$100.00
    [Assets:Budget:Food:Groceries]              $20.00
    [Assets:Budget:Food:Restaurants]            $80.00

2018/01/02 * Assertion
    [Assets:Checking]                           = $0.00

2018/01/02 * Assertion
    Assets:Checking                             = $100.00"""

    result = ledger_runner(
        command="bal Assets",
        journal=journal,
    )

    expected_stdout = """             $100.00  Assets:Budget:Food
              $20.00    Groceries
              $80.00    Restaurants
--------------------
             $100.00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_543_a_1_ef43af(ledger_runner):
    """
    Source: 543_a.test
    Command: bal Assets -R
    """
    journal = """2018/01/01 * Opening Balance
    Assets:Checking                             $100.00
    Equity:Opening Balances

2018/01/01 * Budget
    [Assets:Checking]                           -$100.00
    [Assets:Budget:Food:Groceries]              $20.00
    [Assets:Budget:Food:Restaurants]            $80.00

2018/01/02 * Assertion
    [Assets:Checking]                           = $0.00

2018/01/02 * Assertion
    Assets:Checking                             = $100.00"""

    result = ledger_runner(
        command="bal Assets -R",
        journal=journal,
    )

    expected_stdout = """             $100.00  Assets:Checking"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_543_b_0_5e74aa(ledger_runner):
    """
    Source: 543_b.test
    Command: bal Assets
    """
    journal = """2018/01/01 * Opening Balance
    Assets:Checking                             $100.00
    Equity:Opening Balances

2018/01/01 * Budget
    [Assets:Checking]                           -$100.00
    [Assets:Budget:Food:Groceries]              $20.00
    [Assets:Budget:Food:Restaurants]            $80.00

2018/01/02 * Buy Groceries
    [Assets:Budget:Food:Groceries]              -$20 = $0
    [Assets:Checking]                           $20
    Assets:Checking                             -$20 = $80
    Expenses:Food:Groceries                     $20"""

    result = ledger_runner(
        command="bal Assets",
        journal=journal,
    )

    expected_stdout = """              $80.00  Assets:Budget:Food:Restaurants"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_543_b_1_ef43af(ledger_runner):
    """
    Source: 543_b.test
    Command: bal Assets -R
    """
    journal = """2018/01/01 * Opening Balance
    Assets:Checking                             $100.00
    Equity:Opening Balances

2018/01/01 * Budget
    [Assets:Checking]                           -$100.00
    [Assets:Budget:Food:Groceries]              $20.00
    [Assets:Budget:Food:Restaurants]            $80.00

2018/01/02 * Buy Groceries
    [Assets:Budget:Food:Groceries]              -$20 = $0
    [Assets:Checking]                           $20
    Assets:Checking                             -$20 = $80
    Expenses:Food:Groceries                     $20"""

    result = ledger_runner(
        command="bal Assets -R",
        journal=journal,
    )

    expected_stdout = """              $80.00  Assets:Checking"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_543_c_0_5e74aa(ledger_runner):
    """
    Source: 543_c.test
    Command: bal Assets
    """
    journal = """2018/01/01 * Opening Balance
    Assets:Checking                             $100.00
    Equity:Opening Balances

2018/01/01 * Budget
    [Assets:Checking]                           -$100.00
    [Assets:Budget:Food:Groceries]              $20.00
    [Assets:Budget:Food:Restaurants]            $80.00

2018/01/02 * Budget Groceries
    [Assets:Budget:Food:Groceries]              -$20 = $0
    [Assets:Checking]                           $20

2018/01/02 * Buy Groceries
    Assets:Checking                             -$20 = $80
    Expenses:Food:Groceries                     $20"""

    result = ledger_runner(
        command="bal Assets",
        journal=journal,
    )

    expected_stdout = """              $80.00  Assets:Budget:Food:Restaurants"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_543_c_1_ef43af(ledger_runner):
    """
    Source: 543_c.test
    Command: bal Assets -R
    """
    journal = """2018/01/01 * Opening Balance
    Assets:Checking                             $100.00
    Equity:Opening Balances

2018/01/01 * Budget
    [Assets:Checking]                           -$100.00
    [Assets:Budget:Food:Groceries]              $20.00
    [Assets:Budget:Food:Restaurants]            $80.00

2018/01/02 * Budget Groceries
    [Assets:Budget:Food:Groceries]              -$20 = $0
    [Assets:Checking]                           $20

2018/01/02 * Buy Groceries
    Assets:Checking                             -$20 = $80
    Expenses:Food:Groceries                     $20"""

    result = ledger_runner(
        command="bal Assets -R",
        journal=journal,
    )

    expected_stdout = """              $80.00  Assets:Checking"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_543_d_0_ff9c63(ledger_runner):
    """
    Source: 543_d.test
    Command: bal
    """
    journal = """2018/01/01 * Opening Balance
    Assets:Checking                             $100.00
    Equity:Opening Balances

2018/01/01 * Budget
    [Assets:Checking]                           = 0
    [Assets:Budget:Food:Groceries]              $20.00
    [Assets:Budget:Food:Restaurants]            $80.00

2018/01/02 * Groceries
    Assets:Checking                             = $80.00
    Expenses:Groceries"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """              $80.00  Assets
             $100.00    Budget:Food
              $20.00      Groceries
              $80.00      Restaurants
             $-20.00    Checking
            $-100.00  Equity:Opening Balances
              $20.00  Expenses:Groceries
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


def test_regress_543_d_1_6614e5(ledger_runner):
    """
    Source: 543_d.test
    Command: bal -R
    """
    journal = """2018/01/01 * Opening Balance
    Assets:Checking                             $100.00
    Equity:Opening Balances

2018/01/01 * Budget
    [Assets:Checking]                           = 0
    [Assets:Budget:Food:Groceries]              $20.00
    [Assets:Budget:Food:Restaurants]            $80.00

2018/01/02 * Groceries
    Assets:Checking                             = $80.00
    Expenses:Groceries"""

    result = ledger_runner(
        command="bal -R",
        journal=journal,
    )

    expected_stdout = """              $80.00  Assets:Checking
            $-100.00  Equity:Opening Balances
              $20.00  Expenses:Groceries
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


def test_regress_546_0_6dbded(ledger_runner):
    """
    Source: 546.test
    Command: print --date-format=%d.%m.%Y
    """
    journal = """; Test for issue #546
; Fixed by PR #1653: Fix garbled dates when using --date-format
; https://github.com/ledger/ledger/issues/546
; --date-format option should format dates correctly

2024/01/15 Test Transaction
    Expenses        $100.00
    Assets"""

    result = ledger_runner(
        command="print --date-format=%d.%m.%Y",
        journal=journal,
    )

    expected_stdout = """15.01.2024 Test Transaction
    Expenses                                 $100.00
    Assets"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_550_584_0_4311c3(ledger_runner):
    """
    Source: 550-584.test
    Command: payees
    """
    journal = """; this file contains spaces after the payee and tag values.  Ledger
; should ignore the trailing spaces for the purposes of determining
; unique values
;
; bug 584 and 550 reported trailing spaces being considered
; significant in payee and tag values.
;
; running
;     ledger -f test/spaces.dat payees
; yielded two distinct payees, because utils.h/next_element() didn't
; handle a single space followed by a null correctly.
;
; running 
;     ledger -f test/spaces.dat reg --group-by "tag('test')"
; yielded four groups.

2011/11/28 * test
  ; no space after payee or tag value
  Expenses:misc  $1 ; test: spaces
  Assets:checking

2011/11/28 * test 
  ; single space after payee and tag value
  Expenses:misc  $2 ; test: spaces 
  Assets:checking

2011/11/28 test  
  ; two spaces after payee and tag value
  Expenses:misc  $4 ; test: spaces  
  Assets:checking

2011/11/28 test   
  ; three spaces after payee and tag value
  Expenses:misc  $8 ; test: spaces   
  Assets:checking

2011/11/28 testcommodity
  ; COM commodity has no space after
  Expenses:misc  1 COM
  Assets:checking

2011/11/28 testcommodity
  ; COM commodity has one space after
  Expenses:misc  1 COM 
  Assets:checking

2011/11/28 testcommodity
  ; COM commodity has two spaces after
  Expenses:misc  1 COM  
  Assets:checking

2011/11/28 testcommodity
  ; COM commodity has three spaces after
  Expenses:misc  1 COM   
  Assets:checking"""

    result = ledger_runner(
        command="payees",
        journal=journal,
    )

    expected_stdout = """test
testcommodity"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_550_584_1_11ce69(ledger_runner):
    """
    Source: 550-584.test
    Command: reg --group-by "tag('test')"
    """
    journal = """; this file contains spaces after the payee and tag values.  Ledger
; should ignore the trailing spaces for the purposes of determining
; unique values
;
; bug 584 and 550 reported trailing spaces being considered
; significant in payee and tag values.
;
; running
;     ledger -f test/spaces.dat payees
; yielded two distinct payees, because utils.h/next_element() didn't
; handle a single space followed by a null correctly.
;
; running 
;     ledger -f test/spaces.dat reg --group-by "tag('test')"
; yielded four groups.

2011/11/28 * test
  ; no space after payee or tag value
  Expenses:misc  $1 ; test: spaces
  Assets:checking

2011/11/28 * test 
  ; single space after payee and tag value
  Expenses:misc  $2 ; test: spaces 
  Assets:checking

2011/11/28 test  
  ; two spaces after payee and tag value
  Expenses:misc  $4 ; test: spaces  
  Assets:checking

2011/11/28 test   
  ; three spaces after payee and tag value
  Expenses:misc  $8 ; test: spaces   
  Assets:checking

2011/11/28 testcommodity
  ; COM commodity has no space after
  Expenses:misc  1 COM
  Assets:checking

2011/11/28 testcommodity
  ; COM commodity has one space after
  Expenses:misc  1 COM 
  Assets:checking

2011/11/28 testcommodity
  ; COM commodity has two spaces after
  Expenses:misc  1 COM  
  Assets:checking

2011/11/28 testcommodity
  ; COM commodity has three spaces after
  Expenses:misc  1 COM   
  Assets:checking"""

    result = ledger_runner(
        command="reg --group-by \"tag('test')\"",
        journal=journal,
    )

    expected_stdout = """spaces
11-Nov-28 test                  Expenses:misc                    $1           $1
11-Nov-28 test                  Expenses:misc                    $2           $3
11-Nov-28 test                  Expenses:misc                    $4           $7
11-Nov-28 test                  Expenses:misc                    $8          $15"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_550_584_2_8fe803(ledger_runner):
    """
    Source: 550-584.test
    Command: commodities
    """
    journal = """; this file contains spaces after the payee and tag values.  Ledger
; should ignore the trailing spaces for the purposes of determining
; unique values
;
; bug 584 and 550 reported trailing spaces being considered
; significant in payee and tag values.
;
; running
;     ledger -f test/spaces.dat payees
; yielded two distinct payees, because utils.h/next_element() didn't
; handle a single space followed by a null correctly.
;
; running 
;     ledger -f test/spaces.dat reg --group-by "tag('test')"
; yielded four groups.

2011/11/28 * test
  ; no space after payee or tag value
  Expenses:misc  $1 ; test: spaces
  Assets:checking

2011/11/28 * test 
  ; single space after payee and tag value
  Expenses:misc  $2 ; test: spaces 
  Assets:checking

2011/11/28 test  
  ; two spaces after payee and tag value
  Expenses:misc  $4 ; test: spaces  
  Assets:checking

2011/11/28 test   
  ; three spaces after payee and tag value
  Expenses:misc  $8 ; test: spaces   
  Assets:checking

2011/11/28 testcommodity
  ; COM commodity has no space after
  Expenses:misc  1 COM
  Assets:checking

2011/11/28 testcommodity
  ; COM commodity has one space after
  Expenses:misc  1 COM 
  Assets:checking

2011/11/28 testcommodity
  ; COM commodity has two spaces after
  Expenses:misc  1 COM  
  Assets:checking

2011/11/28 testcommodity
  ; COM commodity has three spaces after
  Expenses:misc  1 COM   
  Assets:checking"""

    result = ledger_runner(
        command="commodities",
        journal=journal,
    )

    expected_stdout = """$
COM"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_551_0_3f4fe8(ledger_runner):
    """
    Source: 551.test
    Command: reg Stuff --budget -W -e 2024/01/15
    """
    journal = """; Test for issue #551
; Multiple PRs address this: #93, #94, #95, #115, #122
; https://github.com/ledger/ledger/issues/551
; Conflicting options --budget and --invert
; The bug was that when using --budget with --invert, the cumulative
; column showed incorrect values

~ Weekly
    Expenses:Stuff          80.00 USD
    Income:Budget

2024/01/01 Test1
    Expenses:Stuff          100.00 USD
    Assets:Checking

2024/01/08 Test2
    Expenses:Stuff          50.00 USD
    Assets:Checking

; Test --budget without --invert (should show over/under budget)"""

    result = ledger_runner(
        command="reg Stuff --budget -W -e 2024/01/15",
        journal=journal,
    )

    expected_stdout = """23-Dec-31 - 24-Jan-06           Expenses:Stuff            20.00 USD    20.00 USD
24-Jan-07 - 24-Jan-13           Expenses:Stuff           -30.00 USD   -10.00 USD
24-Jan-14 - 24-Jan-20           Expenses:Stuff           -80.00 USD   -90.00 USD"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_551_1_5e607c(ledger_runner):
    """
    Source: 551.test
    Command: reg Stuff --budget --invert -W -e 2024/01/15
    """
    journal = """; Test for issue #551
; Multiple PRs address this: #93, #94, #95, #115, #122
; https://github.com/ledger/ledger/issues/551
; Conflicting options --budget and --invert
; The bug was that when using --budget with --invert, the cumulative
; column showed incorrect values

~ Weekly
    Expenses:Stuff          80.00 USD
    Income:Budget

2024/01/01 Test1
    Expenses:Stuff          100.00 USD
    Assets:Checking

2024/01/08 Test2
    Expenses:Stuff          50.00 USD
    Assets:Checking

; Test --budget without --invert (should show over/under budget)"""

    result = ledger_runner(
        command="reg Stuff --budget --invert -W -e 2024/01/15",
        journal=journal,
    )

    expected_stdout = """23-Dec-31 - 24-Jan-06           Expenses:Stuff           -20.00 USD   -20.00 USD
24-Jan-07 - 24-Jan-13           Expenses:Stuff            30.00 USD    10.00 USD
24-Jan-14 - 24-Jan-20           Expenses:Stuff            80.00 USD    90.00 USD"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_553_0_242648(ledger_runner):
    """
    Source: 553.test
    Command: -f - bal
    """
    journal = """# Test for missing arguments
apply account
apply tag
apply fixed
apply rate
apply year"""

    result = ledger_runner(
        command="-f - bal",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 5

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_55831a79_0_6168bd(ledger_runner):
    """
    Source: 55831A79.test
    Command: bal discover
    """
    journal = """2008/01/01 * previous balances
    liabilities:credit cards:discover 4462            $-1094.38
    equity:opening balances

2008/01/18 * DISCOVER FEES
    liabilities:credit cards:discover 4462:interest          $-36.59
    assets:bank:wells fargo:checking

2008/01/18 * DISCOVER FEES
    liabilities:credit cards:discover 4462:fee          $-39
    liabilities:credit cards:discover 4462:interest    $-28.17
    assets:bank:wells fargo:checking

2008/03/01 * discover card payment
    liabilities:credit cards:discover 4462        $1198.14
    assets:bank:wells fargo:checking"""

    result = ledger_runner(
        command="bal discover",
        journal=journal,
    )

    expected_stdout = """                   0  liabilities:credit cards:discover 4462
             $-39.00    fee
             $-64.76    interest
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


def test_regress_56bbe69b_0_ff9c63(ledger_runner):
    """
    Source: 56BBE69B.test
    Command: bal
    """
    journal = """D 1000.00 USD

2010-01-07 * Put money in
    Assets:A                              -20.00 EUR
    Equity:Opening balances

2010-01-11 * Purchase
    Assets:A                               20.00 EUR @@ 25.00 USD
    Expenses:B"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """           20.00 EUR  Equity:Opening balances
          -25.00 USD  Expenses:B
--------------------
           20.00 EUR
          -25.00 USD"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_5a03cfc3_0_1edf34(ledger_runner):
    """
    Source: 5A03CFC3.test
    Command: bal assets
    """
    journal = """= /^Income/
  (Liabilities:Tithe)                    0.12

~ Monthly
  Assets:Checking                     $500.00
  Income:Salary

2003/12/01 * Checking balance
  Assets:Checking                   $1,000.00
  Equity:Opening Balances

2003/12/20 Organic Co-op
  Expenses:Food:Groceries             $ 37.50  ; [=2004/01/01]
  Expenses:Food:Groceries             $ 37.50  ; [=2004/02/01]
  Expenses:Food:Groceries             $ 37.50  ; [=2004/03/01]
  Expenses:Food:Groceries             $ 37.50  ; [=2004/04/01]
  Expenses:Food:Groceries             $ 37.50  ; [=2004/05/01]
  Expenses:Food:Groceries             $ 37.50  ; [=2004/06/01]
  Assets:Checking                   $ -225.00

2003/12/28=2004/01/01 Acme Mortgage
  Liabilities:Mortgage:Principal    $  200.00
  Expenses:Interest:Mortgage        $  500.00
  Expenses:Escrow                   $  300.00
  Assets:Checking                  $ -1000.00

2004/01/02 Grocery Store
  Expenses:Food:Groceries             $ 65.00
  Assets:Checking

2004/01/05 Employer
  Assets:Checking                   $ 2000.00
  Income:Salary

2004/01/14 Bank
  ; Regular monthly savings transfer
  Assets:Savings                     $ 300.00
  Assets:Checking

2004/01/19 Grocery Store
  Expenses:Food:Groceries             $ 44.00
  Assets:Checking

2004/01/25 Bank
  ; Transfer to cover car purchase
  Assets:Checking                  $ 5,500.00
  Assets:Savings
  ; :nobudget:

2004/01/25 Tom's Used Cars
  Expenses:Auto                    $ 5,500.00
  ; :nobudget:
  Assets:Checking

2004/01/27 Book Store
  Expenses:Books                       $20.00
  Liabilities:MasterCard

2004/02/01 Sale
  Assets:Checking:Business            $ 30.00
  Income:Sales"""

    result = ledger_runner(
        command="bal assets",
        journal=journal,
    )

    expected_stdout = """         $ -3,804.00  Assets
          $ 1,396.00    Checking
             $ 30.00      Business
         $ -5,200.00    Savings
--------------------
         $ -3,804.00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_5d92a5eb_0_afc34b(ledger_runner):
    """
    Source: 5D92A5EB.test
    Command: -J reg checking
    """
    journal = """~ Monthly from 2010/7/1
    Expenses:Auto:Gas               $100.00
    Expenses:Auto:Insurance         $100.00
    Expenses:Childcare              $100.00
    Expenses:Entertainment:Blizzard $100.00
    Expenses:Entertainment:Netflix  $100.00
    Expenses:Groceries              $100.00
    Expenses:Utilities:Electric     $100.00
    Expenses:Utilities:Water        $100.00
    Expenses:Utilities:Sewage       $100.00
    Liabilities:Education:ULL       $100.00
    Liabilities:Mortgage            $100.00
    Assets:Bank:Checking"""

    result = ledger_runner(
        command="-J reg checking",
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


def test_regress_5f1baf17_0_46e51c(ledger_runner):
    """
    Source: 5F1BAF17.test
    Command: bal da39 --flat --sort amount --display-total amount
    """
    journal = """2006/02/16 b5f40e96
    da39a3ee:8d437dbf:ee2bf9bd:f61e33bf       $713.35
    Assets

2006/03/27 c7ab1f2d
    da39a3ee:8d437dbf:ee2bf9bd:9b69a35a       $139.62
    Assets

2006/03/30 f32ea1dc
    da39a3ee:8d437dbf:ee2bf9bd:d219c681     $1,600.00
    Assets

2006/04/21 d449d51e
    da39a3ee:8d437dbf:ee2bf9bd:75b04b88       $698.10
    Assets

2006/05/02 b02f8323
    da39a3ee:8d437dbf:ee2bf9bd                $42.22
    Assets

2006/05/05 2a6f6850
    da39a3ee:8d437dbf:ee2bf9bd:75b04b88:b3850e04     $2,468.00
    Assets

2006/05/09 59f92263
    da39a3ee:8d437dbf:ee2bf9bd:071c929a       $132.82
    Assets

2006/05/18 f78a7a51
    da39a3ee:8d437dbf:ee2bf9bd:e97de844       $368.05
    Assets

2006/05/19 f35c594c
    da39a3ee:8d437dbf:ee2bf9bd:d4e7d7d3       $386.62
    Assets

2006/05/22 0233a991
    da39a3ee:8d437dbf:ee2bf9bd:9c6e5a3f       $141.98
    Assets

2006/05/23 56ccae7f
    da39a3ee:8d437dbf:ee2bf9bd:d31d367b        $81.78
    Assets

2006/05/24 d449d51e
    da39a3ee:8d437dbf:ee2bf9bd:75b04b88        $65.00
    Assets

2006/05/25 dc833c91
    da39a3ee:8d437dbf:ee2bf9bd:d31d367b        $34.37
    Assets

2006/05/31 6822b496
    da39a3ee:8d437dbf:ee2bf9bd:e97de844        $41.78
    Assets

2006/06/02 dff8ccb2
    da39a3ee:8d437dbf:ee2bf9bd:14e351e1        $67.36
    Assets

2006/06/02 e1eb3f4b
    da39a3ee:8d437dbf:ee2bf9bd:2c7a078f        $14.00
    Assets

2006/06/04 feec73ea
    da39a3ee:8d437dbf:ee2bf9bd:131260cb       $144.99
    Assets

2006/06/04 e8f65e0a
    da39a3ee:8d437dbf:ee2bf9bd:d219c681        $75.00
    Assets

2006/06/04 3fd43f7b
    da39a3ee:8d437dbf:ee2bf9bd:9c4ba7d0       $239.59
    Assets

2006/06/06 754be754
    da39a3ee:8d437dbf:ee2bf9bd:35b25929     $1,160.14
    Assets

2006/06/06 00c16d44
    da39a3ee:8d437dbf:ee2bf9bd:e97de844        $78.45
    Assets

2006/06/08 e7b0b317
    da39a3ee:8d437dbf:ee2bf9bd               $443.00
    Assets

2006/07/17 a30c4c31
    da39a3ee:8d437dbf:ee2bf9bd               $880.80
    Assets

2006/08/08 e31a0cf9
    da39a3ee:8d437dbf:ee2bf9bd               $104.53
    Assets

2006/08/10 f0c0c688
    da39a3ee:8d437dbf:ee2bf9bd               $196.70
    Assets

2006/09/12 1bc59c63
    da39a3ee:8d437dbf:ee2bf9bd               $217.79
    Assets

2007/07/16 557e3a00
    da39a3ee:8d437dbf:ee2bf9bd:f61e33bf       $117.80
    Assets"""

    result = ledger_runner(
        command="bal da39 --flat --sort amount --display-total amount",
        journal=journal,
    )

    expected_stdout = """              $14.00  da39a3ee:8d437dbf:ee2bf9bd:2c7a078f
              $67.36  da39a3ee:8d437dbf:ee2bf9bd:14e351e1
             $116.15  da39a3ee:8d437dbf:ee2bf9bd:d31d367b
             $132.82  da39a3ee:8d437dbf:ee2bf9bd:071c929a
             $139.62  da39a3ee:8d437dbf:ee2bf9bd:9b69a35a
             $141.98  da39a3ee:8d437dbf:ee2bf9bd:9c6e5a3f
             $144.99  da39a3ee:8d437dbf:ee2bf9bd:131260cb
             $239.59  da39a3ee:8d437dbf:ee2bf9bd:9c4ba7d0
             $386.62  da39a3ee:8d437dbf:ee2bf9bd:d4e7d7d3
             $488.28  da39a3ee:8d437dbf:ee2bf9bd:e97de844
             $763.10  da39a3ee:8d437dbf:ee2bf9bd:75b04b88
             $831.15  da39a3ee:8d437dbf:ee2bf9bd:f61e33bf
           $1,160.14  da39a3ee:8d437dbf:ee2bf9bd:35b25929
           $1,675.00  da39a3ee:8d437dbf:ee2bf9bd:d219c681
           $1,885.04  da39a3ee:8d437dbf:ee2bf9bd
           $2,468.00  da39a3ee:8d437dbf:ee2bf9bd:75b04b88:b3850e04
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


def test_regress_5fbf2ed8_0_880eb7(ledger_runner):
    """
    Source: 5FBF2ED8.test
    Command: bal -B
    """
    journal = """2008/01/01      * Checking balance
        Assets:Bank:Checking                            £0.00
        Equity:Opening Balances

2008/02/02      Salary
        Income:Employer                                         £-334.00
        Assets:Bank:Checking                            $512.85 @@ £334.00

2008/03/02      Salary
        Income:Employer                                         £-248.07
        Assets:Bank:Checking                            $404.82 @@ £248.07"""

    result = ledger_runner(
        command="bal -B",
        journal=journal,
    )

    expected_stdout = """             £582.07  Assets:Bank:Checking
            £-582.07  Income:Employer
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


def test_regress_605a410d_0_33c0ee(ledger_runner):
    """
    Source: 605A410D.test
    Command: reg
    """
    journal = """= expr amount > 500 and account =~ /Employer:One/
    (Virtual)                                      1

2012-01-16 KFC
    Employer:One                           $1,000.00
    Assets:Cash

= expr amount>500 and account =~ /Employer:Two/
    (Virtual)                                     10

2012-02-16 KFC
    Employer:Two                           $1,000.00
    Assets:Cash

= Employer:Three and expr amount>500
    (Virtual)                                    100

2012-03-16 KFC
    Employer:Three                         $1,000.00
    Assets:Cash"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """12-Jan-16 KFC                   Employer:One              $1,000.00    $1,000.00
                                Assets:Cash              $-1,000.00            0
                                (Virtual)                 $1,000.00    $1,000.00
12-Feb-16 KFC                   Employer:Two              $1,000.00    $2,000.00
                                Assets:Cash              $-1,000.00    $1,000.00
                                (Virtual)                $10,000.00   $11,000.00
12-Mar-16 KFC                   Employer:Three            $1,000.00   $12,000.00
                                Assets:Cash              $-1,000.00   $11,000.00
                                (Virtual)               $100,000.00  $111,000.00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_620f0674_0_674834(ledger_runner):
    """
    Source: 620F0674.test
    Command: reg bank --forecast "d<=[next year]" -d "d>=[this month] & d<=[next year]" --sor
    """
    journal = """~ Monthly since 2010/01/01
    Expenses:Bills:Rent                 $873.00
    Expenses:Household                  $200.00
    Income:Salary                       -$2491.60
    Assets:Bank:Checking

~ biweekly from 2010/02/23
    Expenses:Bills:Housecleaning        $85.00
    Assets:Bank:Checking"""

    result = ledger_runner(
        command="reg bank --forecast \"d<=[next year]\" -d \"d>=[this month] & d<=[next year]\" --sort d --now=2010/06/20",
        journal=journal,
    )

    expected_stdout = """10-Jul-01 Forecast transaction  Assets:Bank:Checking       $1418.60     $1418.60
10-Jul-04 Forecast transaction  Assets:Bank:Checking        $-85.00     $1333.60
10-Jul-18 Forecast transaction  Assets:Bank:Checking        $-85.00     $1248.60
10-Aug-01 Forecast transaction  Assets:Bank:Checking       $1418.60     $2667.20
10-Aug-01 Forecast transaction  Assets:Bank:Checking        $-85.00     $2582.20
10-Aug-15 Forecast transaction  Assets:Bank:Checking        $-85.00     $2497.20
10-Aug-29 Forecast transaction  Assets:Bank:Checking        $-85.00     $2412.20
10-Sep-01 Forecast transaction  Assets:Bank:Checking       $1418.60     $3830.80
10-Sep-12 Forecast transaction  Assets:Bank:Checking        $-85.00     $3745.80
10-Sep-26 Forecast transaction  Assets:Bank:Checking        $-85.00     $3660.80
10-Oct-01 Forecast transaction  Assets:Bank:Checking       $1418.60     $5079.40
10-Oct-10 Forecast transaction  Assets:Bank:Checking        $-85.00     $4994.40
10-Oct-24 Forecast transaction  Assets:Bank:Checking        $-85.00     $4909.40
10-Nov-01 Forecast transaction  Assets:Bank:Checking       $1418.60     $6328.00
10-Nov-07 Forecast transaction  Assets:Bank:Checking        $-85.00     $6243.00
10-Nov-21 Forecast transaction  Assets:Bank:Checking        $-85.00     $6158.00
10-Dec-01 Forecast transaction  Assets:Bank:Checking       $1418.60     $7576.60
10-Dec-05 Forecast transaction  Assets:Bank:Checking        $-85.00     $7491.60
10-Dec-19 Forecast transaction  Assets:Bank:Checking        $-85.00     $7406.60
11-Jan-01 Forecast transaction  Assets:Bank:Checking       $1418.60     $8825.20"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_634_0_a6e9da(ledger_runner):
    """
    Source: 634.test
    Command: bal --format "%(floor(amount))\n"
    """
    journal = """; Test for issue #634
; Fixed by PR #96: Corrected behavior of floor, and added ceiling
; https://github.com/ledger/ledger/issues/634
; Correctly implement floor(), ceil() and round()

2024/01/01 Test Transaction
    Expenses        $100.567
    Assets"""

    result = ledger_runner(
        command="bal --format \"%(floor(amount))\\n\"",
        journal=journal,
    )

    expected_stdout = """$-101.000
$100.000
0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_634_1_a61649(ledger_runner):
    """
    Source: 634.test
    Command: bal --format "%(ceiling(amount))\n"
    """
    journal = """; Test for issue #634
; Fixed by PR #96: Corrected behavior of floor, and added ceiling
; https://github.com/ledger/ledger/issues/634
; Correctly implement floor(), ceil() and round()

2024/01/01 Test Transaction
    Expenses        $100.567
    Assets"""

    result = ledger_runner(
        command="bal --format \"%(ceiling(amount))\\n\"",
        journal=journal,
    )

    expected_stdout = """$-100.000
$101.000
0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_634_2_3b09d6(ledger_runner):
    """
    Source: 634.test
    Command: bal --format "%(round(amount))\n"
    """
    journal = """; Test for issue #634
; Fixed by PR #96: Corrected behavior of floor, and added ceiling
; https://github.com/ledger/ledger/issues/634
; Correctly implement floor(), ceil() and round()

2024/01/01 Test Transaction
    Expenses        $100.567
    Assets"""

    result = ledger_runner(
        command="bal --format \"%(round(amount))\\n\"",
        journal=journal,
    )

    expected_stdout = """$-100.567
$100.567
0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_640d3205_0_f7531e(ledger_runner):
    """
    Source: 640D3205.test
    Command: print
    """
    journal = """; Test for: "print" command filters out the "balance assertions"

2008/12/31 * Interest
    Assets:Brokerage                 $800.00
    Income:Somewhere

2008/12/31 * Interest
    Assets:Brokerage                 $200.00 = $1,000.00
    Income:Somewhere"""

    result = ledger_runner(
        command="print",
        journal=journal,
    )

    expected_stdout = """2008/12/31 * Interest
    Assets:Brokerage                         $800.00
    Income:Somewhere

2008/12/31 * Interest
    Assets:Brokerage                         $200.00 = $1,000.00
    Income:Somewhere"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_647d5db9_0_dcae7a(ledger_runner):
    """
    Source: 647D5DB9.test
    Command: bal --end 2008/12/31 -JV Equities
    """
    journal = """2008/01/01 * Purchase Apple shares
       Equities        1000 AAPL @ $2
       Cash

2008/06/30 * Sell some Apple shares
       Equities        -500 AAPL @ $2.5
       Cash

P 2008/10/01 02:18:02 AAPL $3
P 2009/01/31 02:18:02 AAPL $4
P 3000/01/01 02:18:02 APPL $100"""

    result = ledger_runner(
        command="bal --end 2008/12/31 -JV Equities",
        journal=journal,
    )

    expected_stdout = """2008-12-31 1500"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_65feca4d_0_33c0ee(ledger_runner):
    """
    Source: 65FECA4D.test
    Command: reg
    """
    journal = """--now=2012-02-28

Y 2012

2/29 E-trade Bank
    Expenses:Food        $20
    Assets:Cash"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """12-Feb-29 E-trade Bank          Expenses:Food                   $20          $20
                                Assets:Cash                    $-20            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_686_0_fcb245(ledger_runner):
    """
    Source: 686.test
    Command: equity -e 2006
    """
    journal = """2005/01/03 Opening Balances
    Assets:Current:Checking               $-1,000.00
    Liabilities:CredCard                   $1,000.00
    (Virtualaccount)                       $1,000.00

2005/01/10 carfund
    Assets:Savings           $1550.00
    Assets:Checking

2005/01/03 Joe's
    Expenses:Dining                          $46.50   
    Liabilities:CredCard
    (Virtualaccount2)                        $46.50

2005/01/05 Another gift
    Expenses:Gifts                          $30.00
    Liabilities:CredCard

2006/01/03 Gift shop
    Expenses:Gifts                          $46.50   
    Liabilities:CredCard"""

    result = ledger_runner(
        command="equity -e 2006",
        journal=journal,
    )

    expected_stdout = """2005/01/10 Opening Balances
    Assets:Checking                       $-1,550.00
    Assets:Current:Checking               $-1,000.00
    Assets:Savings                         $1,550.00
    Expenses:Dining                           $46.50
    Expenses:Gifts                            $30.00
    Liabilities:CredCard                     $923.50
    (Virtualaccount)                       $1,000.00
    (Virtualaccount2)                         $46.50"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_68917252_0_8566b4(ledger_runner):
    """
    Source: 68917252.test
    Command: -f /dev/null --input-date-format "%m/%d/%Y" convert test/regress/68917252.dat
    """
    journal = """"""

    result = ledger_runner(
        command="-f /dev/null --input-date-format \"%m/%d/%Y\" convert test/regress/68917252.dat",
        journal=journal,
    )

    expected_stdout = """2011/12/12 * 
    Expenses:Unknown                              10
    Equity:Unknown"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_6d9066dd_0_f7531e(ledger_runner):
    """
    Source: 6D9066DD.test
    Command: print
    """
    journal = """2009/09/23 * (EFT) Elec Ext Deposit  AMAZON.COM FZXXOLTQ - Retail dis  payments.amazon.com     
    Assets:Checking                      $39.05
    Assets:Receivable:Amazon     

2007/10/15 * FOO  ; :USA:
     Assets:NRL:Checking                    $1,726.18     
     Assets:Receivable:CEG  ; [2007/10/05]"""

    result = ledger_runner(
        command="print",
        journal=journal,
    )

    expected_stdout = """2009/09/23 * (EFT) Elec Ext Deposit  AMAZON.COM FZXXOLTQ - Retail dis  payments.amazon.com
    Assets:Checking                           $39.05
    Assets:Receivable:Amazon

2007/10/15 * FOO  ; :USA:
    Assets:NRL:Checking                    $1,726.18
    Assets:Receivable:CEG  ; [2007/10/05]"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_6dab9fe3_0_35ed28(ledger_runner):
    """
    Source: 6DAB9FE3.test
    Command: reg -E
    """
    journal = """2009/01/01 Sample
   assets  0 FOO @ $8.88
   equity"""

    result = ledger_runner(
        command="reg -E",
        journal=journal,
    )

    expected_stdout = """09-Jan-01 Sample                assets                            0            0
                                equity                            0            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_6e041c52_0_33c0ee(ledger_runner):
    """
    Source: 6E041C52.test
    Command: reg
    """
    journal = """2012-03-16 KFC
    Expenses:E of March: End of April  $100.00
    Assets:Cash"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """12-Mar-16 KFC                   Ex:E of: End of April       $100.00      $100.00
                                Assets:Cash                $-100.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_6e7c2df9_0_3594f4(ledger_runner):
    """
    Source: 6E7C2DF9.test
    Command: reg --sort date account
    """
    journal = """Y 2010 
10/10 * TwentyTen
    Account:Ten                         $ 10.10
    Assets:Cash

apply year 2011
11/11 * TwentyEleven
    Account:Eleven                      $ 11.11
    Assets:Cash

2012/12/12 * TwentyTwelve
    Account:Twelve                      $ 12.12
    Assets:Cash

11/11 * TwentyEleven Again
    Account:Eleven                      $ 11.11
    Assets:Cash"""

    result = ledger_runner(
        command="reg --sort date account",
        journal=journal,
    )

    expected_stdout = """10-Oct-10 TwentyTen             Account:Ten                 $ 10.10      $ 10.10
11-Nov-11 TwentyEleven          Account:Eleven              $ 11.11      $ 21.21
11-Nov-11 TwentyEleven Again    Account:Eleven              $ 11.11      $ 32.32
12-Dec-12 TwentyTwelve          Account:Twelve              $ 12.12      $ 44.44"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_712_a_0_09745b(ledger_runner):
    """
    Source: 712-a.test
    Command: -X $ -V  reg
    """
    journal = """2012/09/27 PLN Payment
    Accrued                 3,547.65 PLN {=$0.315786}
    Accrued                 5,320.06 PLN {=$0.315786}
    Assets:Checking                          $-2,800.30"""

    result = ledger_runner(
        command="-X $ -V  reg",
        journal=journal,
    )

    expected_stdout = """12-Sep-27 PLN Payment           Accrued                   $1,120.30    $1,120.30
                                Accrued                   $1,680.00    $2,800.30
                                Assets:Checking          $-2,800.30            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_712_b_0_ff9c63(ledger_runner):
    """
    Source: 712-b.test
    Command: bal
    """
    journal = """2011-01-01 * Opening balance
    Assets:Cash                               10.00 GBP
    Equity:Opening balance                   -10.00 GBP

2011-02-01 * Buy 1 AAA for 10.00 GBP
    Assets:Investments                 1 AAA {10.00 GBP}
    Assets:Cash                              -10.00 GBP

2011-12-07 * Sell AAA with a gain
    Assets:Cash                               12.00 GBP
    Assets:Investments  -1 AAA {10.00 GBP} @@ 12.00 GBP
    Income:Capital gains                      -2.00 GBP"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """           12.00 GBP  Assets:Cash
          -10.00 GBP  Equity:Opening balance
           -2.00 GBP  Income:Capital gains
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


def test_regress_713_a_0_6d3b10(ledger_runner):
    """
    Source: 713-a.test
    Command: bal -B Assets:Investments -p "until 2011-02-20"
    """
    journal = """2011-01-01 * Opening balance
    Assets:Cash                               25.00 GBP
    Equity:Opening balance                   -25.00 GBP

2011-02-01 * Buy 1 AAA for 10.00 GBP
    Assets:Investments                 1 AAA {10.00 GBP}
    Assets:Cash                              -10.00 GBP

2011-03-07 * Sell one AAA with a gain
    Assets:Cash                               12.00 GBP
    Assets:Investments  -1 AAA {10.00 GBP} @@ 12.00 GBP
    Income:Capital gains                      -2.00 GBP

2011-04-01 * Buy 1 BBB for 15.00 GBP
    Assets:Investments                 1 BBB {15.00 GBP}
    Assets:Cash                              -15.00 GBP"""

    result = ledger_runner(
        command="bal -B Assets:Investments -p \"until 2011-02-20\"",
        journal=journal,
    )

    expected_stdout = """           10.00 GBP  Assets:Investments"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_713_a_1_f45d55(ledger_runner):
    """
    Source: 713-a.test
    Command: bal -B Assets:Investments -p "until 2011-03-20"
    """
    journal = """2011-01-01 * Opening balance
    Assets:Cash                               25.00 GBP
    Equity:Opening balance                   -25.00 GBP

2011-02-01 * Buy 1 AAA for 10.00 GBP
    Assets:Investments                 1 AAA {10.00 GBP}
    Assets:Cash                              -10.00 GBP

2011-03-07 * Sell one AAA with a gain
    Assets:Cash                               12.00 GBP
    Assets:Investments  -1 AAA {10.00 GBP} @@ 12.00 GBP
    Income:Capital gains                      -2.00 GBP

2011-04-01 * Buy 1 BBB for 15.00 GBP
    Assets:Investments                 1 BBB {15.00 GBP}
    Assets:Cash                              -15.00 GBP"""

    result = ledger_runner(
        command="bal -B Assets:Investments -p \"until 2011-03-20\"",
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


def test_regress_713_a_2_0ba4fc(ledger_runner):
    """
    Source: 713-a.test
    Command: bal -B Assets:Investments -p "until 2011-04-20"
    """
    journal = """2011-01-01 * Opening balance
    Assets:Cash                               25.00 GBP
    Equity:Opening balance                   -25.00 GBP

2011-02-01 * Buy 1 AAA for 10.00 GBP
    Assets:Investments                 1 AAA {10.00 GBP}
    Assets:Cash                              -10.00 GBP

2011-03-07 * Sell one AAA with a gain
    Assets:Cash                               12.00 GBP
    Assets:Investments  -1 AAA {10.00 GBP} @@ 12.00 GBP
    Income:Capital gains                      -2.00 GBP

2011-04-01 * Buy 1 BBB for 15.00 GBP
    Assets:Investments                 1 BBB {15.00 GBP}
    Assets:Cash                              -15.00 GBP"""

    result = ledger_runner(
        command="bal -B Assets:Investments -p \"until 2011-04-20\"",
        journal=journal,
    )

    expected_stdout = """           15.00 GBP  Assets:Investments"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_713_a_3_898138(ledger_runner):
    """
    Source: 713-a.test
    Command: bal Assets:Investments -p "until 2011-02-20"
    """
    journal = """2011-01-01 * Opening balance
    Assets:Cash                               25.00 GBP
    Equity:Opening balance                   -25.00 GBP

2011-02-01 * Buy 1 AAA for 10.00 GBP
    Assets:Investments                 1 AAA {10.00 GBP}
    Assets:Cash                              -10.00 GBP

2011-03-07 * Sell one AAA with a gain
    Assets:Cash                               12.00 GBP
    Assets:Investments  -1 AAA {10.00 GBP} @@ 12.00 GBP
    Income:Capital gains                      -2.00 GBP

2011-04-01 * Buy 1 BBB for 15.00 GBP
    Assets:Investments                 1 BBB {15.00 GBP}
    Assets:Cash                              -15.00 GBP"""

    result = ledger_runner(
        command="bal Assets:Investments -p \"until 2011-02-20\"",
        journal=journal,
    )

    expected_stdout = """               1 AAA  Assets:Investments"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_713_a_4_e11521(ledger_runner):
    """
    Source: 713-a.test
    Command: bal Assets:Investments -p "until 2011-03-20"
    """
    journal = """2011-01-01 * Opening balance
    Assets:Cash                               25.00 GBP
    Equity:Opening balance                   -25.00 GBP

2011-02-01 * Buy 1 AAA for 10.00 GBP
    Assets:Investments                 1 AAA {10.00 GBP}
    Assets:Cash                              -10.00 GBP

2011-03-07 * Sell one AAA with a gain
    Assets:Cash                               12.00 GBP
    Assets:Investments  -1 AAA {10.00 GBP} @@ 12.00 GBP
    Income:Capital gains                      -2.00 GBP

2011-04-01 * Buy 1 BBB for 15.00 GBP
    Assets:Investments                 1 BBB {15.00 GBP}
    Assets:Cash                              -15.00 GBP"""

    result = ledger_runner(
        command="bal Assets:Investments -p \"until 2011-03-20\"",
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


def test_regress_713_a_5_5470e7(ledger_runner):
    """
    Source: 713-a.test
    Command: bal Assets:Investments -p "until 2011-04-20"
    """
    journal = """2011-01-01 * Opening balance
    Assets:Cash                               25.00 GBP
    Equity:Opening balance                   -25.00 GBP

2011-02-01 * Buy 1 AAA for 10.00 GBP
    Assets:Investments                 1 AAA {10.00 GBP}
    Assets:Cash                              -10.00 GBP

2011-03-07 * Sell one AAA with a gain
    Assets:Cash                               12.00 GBP
    Assets:Investments  -1 AAA {10.00 GBP} @@ 12.00 GBP
    Income:Capital gains                      -2.00 GBP

2011-04-01 * Buy 1 BBB for 15.00 GBP
    Assets:Investments                 1 BBB {15.00 GBP}
    Assets:Cash                              -15.00 GBP"""

    result = ledger_runner(
        command="bal Assets:Investments -p \"until 2011-04-20\"",
        journal=journal,
    )

    expected_stdout = """               1 BBB  Assets:Investments"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_713_b_0_38c174(ledger_runner):
    """
    Source: 713-b.test
    Command: bal -B Assets:Investment -p "until 2014-02-20"
    """
    journal = """2014-01-01 * Opening balances
    Assets:Cash                                     100.00 GBP
    Equity:Opening balances

2014-02-01 * Buy 1 AAA for 10 GBP
    Assets:Investments                       1 AAA @ 10.00 GBP
    Assets:Cash                                     -10.00 GBP

2014-03-01 * Buy 1 AAA for 20 GBP
    Assets:Investments                       1 AAA @ 20.00 GBP
    Assets:Cash                                     -20.00 GBP

; Let's say the second purchase attracts an equalisation of 2.00 GBP.
; This means that the purchase price from now on should be 18.00
; rather than 20.00 GBP.  So we add a new share with that price and
; the original date, and remove the existing share at the old price; the
; difference of 2.00 GBP is the equalisation received, which is paid to
; the account.
2014-04-16 * Dividend (Equalisation) from AAA
    Assets:Investments          1 AAA {18.00 GBP} [2014-03-01] @@ 18.00 GBP
    Assets:Investments         -1 AAA {20.00 GBP} [2014-03-01] @@ 20.00 GBP
    Assets:Broker               2.00 GBP"""

    result = ledger_runner(
        command="bal -B Assets:Investment -p \"until 2014-02-20\"",
        journal=journal,
    )

    expected_stdout = """           10.00 GBP  Assets:Investments"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_713_b_1_6485ea(ledger_runner):
    """
    Source: 713-b.test
    Command: bal -B Assets:Investment -p "until 2014-03-20"
    """
    journal = """2014-01-01 * Opening balances
    Assets:Cash                                     100.00 GBP
    Equity:Opening balances

2014-02-01 * Buy 1 AAA for 10 GBP
    Assets:Investments                       1 AAA @ 10.00 GBP
    Assets:Cash                                     -10.00 GBP

2014-03-01 * Buy 1 AAA for 20 GBP
    Assets:Investments                       1 AAA @ 20.00 GBP
    Assets:Cash                                     -20.00 GBP

; Let's say the second purchase attracts an equalisation of 2.00 GBP.
; This means that the purchase price from now on should be 18.00
; rather than 20.00 GBP.  So we add a new share with that price and
; the original date, and remove the existing share at the old price; the
; difference of 2.00 GBP is the equalisation received, which is paid to
; the account.
2014-04-16 * Dividend (Equalisation) from AAA
    Assets:Investments          1 AAA {18.00 GBP} [2014-03-01] @@ 18.00 GBP
    Assets:Investments         -1 AAA {20.00 GBP} [2014-03-01] @@ 20.00 GBP
    Assets:Broker               2.00 GBP"""

    result = ledger_runner(
        command="bal -B Assets:Investment -p \"until 2014-03-20\"",
        journal=journal,
    )

    expected_stdout = """           30.00 GBP  Assets:Investments"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_713_b_2_50a6e5(ledger_runner):
    """
    Source: 713-b.test
    Command: bal -B Assets:Investment -p "until 2014-04-20"
    """
    journal = """2014-01-01 * Opening balances
    Assets:Cash                                     100.00 GBP
    Equity:Opening balances

2014-02-01 * Buy 1 AAA for 10 GBP
    Assets:Investments                       1 AAA @ 10.00 GBP
    Assets:Cash                                     -10.00 GBP

2014-03-01 * Buy 1 AAA for 20 GBP
    Assets:Investments                       1 AAA @ 20.00 GBP
    Assets:Cash                                     -20.00 GBP

; Let's say the second purchase attracts an equalisation of 2.00 GBP.
; This means that the purchase price from now on should be 18.00
; rather than 20.00 GBP.  So we add a new share with that price and
; the original date, and remove the existing share at the old price; the
; difference of 2.00 GBP is the equalisation received, which is paid to
; the account.
2014-04-16 * Dividend (Equalisation) from AAA
    Assets:Investments          1 AAA {18.00 GBP} [2014-03-01] @@ 18.00 GBP
    Assets:Investments         -1 AAA {20.00 GBP} [2014-03-01] @@ 20.00 GBP
    Assets:Broker               2.00 GBP"""

    result = ledger_runner(
        command="bal -B Assets:Investment -p \"until 2014-04-20\"",
        journal=journal,
    )

    expected_stdout = """           28.00 GBP  Assets:Investments"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_713_b_3_a8cbc5(ledger_runner):
    """
    Source: 713-b.test
    Command: bal Assets:Investment -p "until 2014-02-20"
    """
    journal = """2014-01-01 * Opening balances
    Assets:Cash                                     100.00 GBP
    Equity:Opening balances

2014-02-01 * Buy 1 AAA for 10 GBP
    Assets:Investments                       1 AAA @ 10.00 GBP
    Assets:Cash                                     -10.00 GBP

2014-03-01 * Buy 1 AAA for 20 GBP
    Assets:Investments                       1 AAA @ 20.00 GBP
    Assets:Cash                                     -20.00 GBP

; Let's say the second purchase attracts an equalisation of 2.00 GBP.
; This means that the purchase price from now on should be 18.00
; rather than 20.00 GBP.  So we add a new share with that price and
; the original date, and remove the existing share at the old price; the
; difference of 2.00 GBP is the equalisation received, which is paid to
; the account.
2014-04-16 * Dividend (Equalisation) from AAA
    Assets:Investments          1 AAA {18.00 GBP} [2014-03-01] @@ 18.00 GBP
    Assets:Investments         -1 AAA {20.00 GBP} [2014-03-01] @@ 20.00 GBP
    Assets:Broker               2.00 GBP"""

    result = ledger_runner(
        command="bal Assets:Investment -p \"until 2014-02-20\"",
        journal=journal,
    )

    expected_stdout = """               1 AAA  Assets:Investments"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_713_b_4_0103b4(ledger_runner):
    """
    Source: 713-b.test
    Command: bal Assets:Investment -p "until 2014-03-20"
    """
    journal = """2014-01-01 * Opening balances
    Assets:Cash                                     100.00 GBP
    Equity:Opening balances

2014-02-01 * Buy 1 AAA for 10 GBP
    Assets:Investments                       1 AAA @ 10.00 GBP
    Assets:Cash                                     -10.00 GBP

2014-03-01 * Buy 1 AAA for 20 GBP
    Assets:Investments                       1 AAA @ 20.00 GBP
    Assets:Cash                                     -20.00 GBP

; Let's say the second purchase attracts an equalisation of 2.00 GBP.
; This means that the purchase price from now on should be 18.00
; rather than 20.00 GBP.  So we add a new share with that price and
; the original date, and remove the existing share at the old price; the
; difference of 2.00 GBP is the equalisation received, which is paid to
; the account.
2014-04-16 * Dividend (Equalisation) from AAA
    Assets:Investments          1 AAA {18.00 GBP} [2014-03-01] @@ 18.00 GBP
    Assets:Investments         -1 AAA {20.00 GBP} [2014-03-01] @@ 20.00 GBP
    Assets:Broker               2.00 GBP"""

    result = ledger_runner(
        command="bal Assets:Investment -p \"until 2014-03-20\"",
        journal=journal,
    )

    expected_stdout = """               2 AAA  Assets:Investments"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_713_b_5_cc3439(ledger_runner):
    """
    Source: 713-b.test
    Command: bal Assets:Investment -p "until 2014-04-20"
    """
    journal = """2014-01-01 * Opening balances
    Assets:Cash                                     100.00 GBP
    Equity:Opening balances

2014-02-01 * Buy 1 AAA for 10 GBP
    Assets:Investments                       1 AAA @ 10.00 GBP
    Assets:Cash                                     -10.00 GBP

2014-03-01 * Buy 1 AAA for 20 GBP
    Assets:Investments                       1 AAA @ 20.00 GBP
    Assets:Cash                                     -20.00 GBP

; Let's say the second purchase attracts an equalisation of 2.00 GBP.
; This means that the purchase price from now on should be 18.00
; rather than 20.00 GBP.  So we add a new share with that price and
; the original date, and remove the existing share at the old price; the
; difference of 2.00 GBP is the equalisation received, which is paid to
; the account.
2014-04-16 * Dividend (Equalisation) from AAA
    Assets:Investments          1 AAA {18.00 GBP} [2014-03-01] @@ 18.00 GBP
    Assets:Investments         -1 AAA {20.00 GBP} [2014-03-01] @@ 20.00 GBP
    Assets:Broker               2.00 GBP"""

    result = ledger_runner(
        command="bal Assets:Investment -p \"until 2014-04-20\"",
        journal=journal,
    )

    expected_stdout = """               2 AAA  Assets:Investments"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_727b2df8_0_d43693(ledger_runner):
    """
    Source: 727B2DF8.test
    Command: reg --force-color
    """
    journal = """N $

= /^Expenses:Books/
    (Liabilities:Taxes)             -0.10

~ Monthly
    Assets:Bank:Checking          $500.00
    Income:Salary

2004/05/01 * Checking balance
    Assets:Bank:Checking        $1,000.00
    Equity:Opening Balances

2004/05/03=2004/05/01 * Investment balance
    Assets:Brokerage              50 AAPL @ $30.00
    Equity:Opening Balances

2004/05/14 * Páy dày
    Assets:Bank:Checking          500.00€
    Income:Salary

2004/05/14 * Another dày in which there is Páying
    Asséts:Bánk:Chécking:Asséts:Bánk:Chécking          $500.00
    Income:Salary

2004/05/14 * Another dày in which there is Páying
    Русский язык:Русский язык:Русский язык:Русский язык  $1000.00
    Income:Salary

2004/05/27 Book Store
    Expenses:Books                 $20.00
    Expenses:Cards                 $40.00
    Expenses:Docs                  $30.00
    Liabilities:MasterCard

2004/05/27 (100) Credit card company
    ; This is an xact note!
    ; Sample: Value
    Liabilities:MasterCard         $20.00
    ; This is a posting note!
    ; Sample: Another Value
    ; :MyTag:
    Assets:Bank:Checking
    ; :AnotherTag:"""

    result = ledger_runner(
        command="reg --force-color",
        journal=journal,
    )

    expected_stdout = """04-May-01 Checking balance      [34mAssets:Bank:Checking  [0m    $1,000.00    $1,000.00
                                [34mEquit:Opening Balances[0m   [31m$-1,000.00[0m            0
04-May-03 Investment balance    [34mAssets:Brokerage      [0m      50 AAPL      50 AAPL
                                [34mEquit:Opening Balances[0m   [31m$-1,500.00[0m   [31m$-1,500.00[0m
                                                                         50 AAPL
04-May-14 Páy dày               [34mAssets:Bank:Checking  [0m      500.00€   [31m$-1,500.00[0m
                                                                         50 AAPL
                                                                         500.00€
                                [34mIncome:Salary         [0m     [31m-500.00€[0m   [31m$-1,500.00[0m
                                                                         50 AAPL
04-May-14 Another dày in whic.. [34m..Bá:Ch:As:Bá:Chécking[0m      $500.00   [31m$-1,000.00[0m
                                                                         50 AAPL
                                [34mIncome:Salary         [0m     [31m$-500.00[0m   [31m$-1,500.00[0m
                                                                         50 AAPL
04-May-14 Another dày in whic.. [34mРу:Ру:Рус:Русский язык[0m    $1,000.00     [31m$-500.00[0m
                                                                         50 AAPL
                                [34mIncome:Salary         [0m   [31m$-1,000.00[0m   [31m$-1,500.00[0m
                                                                         50 AAPL
04-May-27 [1mBook Store           [0m [34mExpenses:Books        [0m       $20.00   [31m$-1,480.00[0m
                                                                         50 AAPL
                                [34mExpenses:Cards        [0m       $40.00   [31m$-1,440.00[0m
                                                                         50 AAPL
                                [34mExpenses:Docs         [0m       $30.00   [31m$-1,410.00[0m
                                                                         50 AAPL
                                [34mLiabilities:MasterCard[0m      [31m$-90.00[0m   [31m$-1,500.00[0m
                                                                         50 AAPL
                                [34m(Liabilities:Taxes)   [0m       [31m$-2.00[0m   [31m$-1,502.00[0m
                                                                         50 AAPL
04-May-27 [1mCredit card company  [0m [34mLiabilities:MasterCard[0m       $20.00   [31m$-1,482.00[0m
                                                                         50 AAPL
                                [34mAssets:Bank:Checking  [0m      [31m$-20.00[0m   [31m$-1,502.00[0m
                                                                         50 AAPL"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_730_0_7b3bbc(ledger_runner):
    """
    Source: 730.test
    Command: -f /dev/null -M reg
    """
    journal = """; Using -M in combination with an empty result causes a segmentation fault
; therefore this test case does not have or need any test data"""

    result = ledger_runner(
        command="-f /dev/null -M reg",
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


def test_regress_730_1_f337d6(ledger_runner):
    """
    Source: 730.test
    Command: reg -M
    """
    journal = """; Using -M in combination with an empty result causes a segmentation fault
; therefore this test case does not have or need any test data"""

    result = ledger_runner(
        command="reg -M",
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


def test_regress_730_2_c28f21(ledger_runner):
    """
    Source: 730.test
    Command: reg -M .foo
    """
    journal = """; Using -M in combination with an empty result causes a segmentation fault
; therefore this test case does not have or need any test data"""

    result = ledger_runner(
        command="reg -M .foo",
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


def test_regress_730_3_0a058e(ledger_runner):
    """
    Source: 730.test
    Command: reg -M -e 2012/01
    """
    journal = """; Using -M in combination with an empty result causes a segmentation fault
; therefore this test case does not have or need any test data"""

    result = ledger_runner(
        command="reg -M -e 2012/01",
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


def test_regress_730_4_d0f70e(ledger_runner):
    """
    Source: 730.test
    Command: reg '^Expenses' and expr 'any(account =~ /^Assets:Cash/)' --period 'every week t
    """
    journal = """; Using -M in combination with an empty result causes a segmentation fault
; therefore this test case does not have or need any test data"""

    result = ledger_runner(
        command="reg '^Expenses' and expr 'any(account =~ /^Assets:Cash/)' --period 'every week this month'",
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


def test_regress_730_5_3bbf2d(ledger_runner):
    """
    Source: 730.test
    Command: bal '^Expenses' and expr 'any(account =~ /^Assets:Cash/)' --period 'every week t
    """
    journal = """; Using -M in combination with an empty result causes a segmentation fault
; therefore this test case does not have or need any test data"""

    result = ledger_runner(
        command="bal '^Expenses' and expr 'any(account =~ /^Assets:Cash/)' --period 'every week this month'",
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


def test_regress_730_6_011f9a(ledger_runner):
    """
    Source: 730.test
    Command: bal reg foo and  expr 'any(account =~ /bar/)' --period 'every week'
    """
    journal = """; Using -M in combination with an empty result causes a segmentation fault
; therefore this test case does not have or need any test data"""

    result = ledger_runner(
        command="bal reg foo and  expr 'any(account =~ /bar/)' --period 'every week'",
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


def test_regress_730_7_024582(ledger_runner):
    """
    Source: 730.test
    Command: b abc -M
    """
    journal = """; Using -M in combination with an empty result causes a segmentation fault
; therefore this test case does not have or need any test data"""

    result = ledger_runner(
        command="b abc -M",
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


def test_regress_730_8_b04c42(ledger_runner):
    """
    Source: 730.test
    Command: reg foo -M
    """
    journal = """; Using -M in combination with an empty result causes a segmentation fault
; therefore this test case does not have or need any test data"""

    result = ledger_runner(
        command="reg foo -M",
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


def test_regress_730_9_206162(ledger_runner):
    """
    Source: 730.test
    Command: bal foo -M
    """
    journal = """; Using -M in combination with an empty result causes a segmentation fault
; therefore this test case does not have or need any test data"""

    result = ledger_runner(
        command="bal foo -M",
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


def test_regress_751_0_ff9c63(ledger_runner):
    """
    Source: 751.test
    Command: bal
    """
    journal = """account food
account Assets:Cash
commodity $

account Assets:Cash
    check abs(amount) <= 20
    check commodity == '$'
    default

2012-02-29 KFC
    food                                      $25.00
    Assets:Cash

; This xact has a default account to balance the expense, it shoud also be
; checked even if not explicitly written down
2012-02-29 KFC
    food                                      $25.00"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """             $-50.00  Assets:Cash
              $50.00  food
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


def test_regress_751b2357_0_3067d3(ledger_runner):
    """
    Source: 751B2357.test
    Command: print --date-format=%d.%m.%Y --input-date-format=%d.%m.%Y
    """
    journal = """01.10.2011 4b4e2a89
    ef9d9585:efa1fb7b:22845e93:0e3763f0       2,00 A
    2c166ff7:d34e3aa1:8a5075b3:56f3c726

01.10.2011 15983995
    eb78b6c0:a2857de3:d6d8ea07:6688fc4e       2,58 A
    ba3ffe56:c3ba36a5:aa63399f:e9e1d043"""

    result = ledger_runner(
        command="print --date-format=%d.%m.%Y --input-date-format=%d.%m.%Y",
        journal=journal,
    )

    expected_stdout = """01.10.2011 4b4e2a89
    ef9d9585:efa1fb7b:22845e93:0e3763f0       2,00 A
    2c166ff7:d34e3aa1:8a5075b3:56f3c726

01.10.2011 15983995
    eb78b6c0:a2857de3:d6d8ea07:6688fc4e       2,58 A
    ba3ffe56:c3ba36a5:aa63399f:e9e1d043"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_755_0_bd6244(ledger_runner):
    """
    Source: 755.test
    Command: -F "%a\n" reg
    """
    journal = """; Test backwards compatibility with ledger2

--date-format %Y/%m/%d

2009-04-17 * Test 1
    A                     10.00 EUR
    B

2009-04-18=2010-04-20 (110) Test 2
    * C                   20.00 EUR ;foo
    * B"""

    result = ledger_runner(
        command="-F \"%a\\n\" reg",
        journal=journal,
    )

    expected_stdout = """A
B
C
B"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_755_1_04adf0(ledger_runner):
    """
    Source: 755.test
    Command: -F "%A\n" reg
    """
    journal = """; Test backwards compatibility with ledger2

--date-format %Y/%m/%d

2009-04-17 * Test 1
    A                     10.00 EUR
    B

2009-04-18=2010-04-20 (110) Test 2
    * C                   20.00 EUR ;foo
    * B"""

    result = ledger_runner(
        command="-F \"%A\\n\" reg",
        journal=journal,
    )

    expected_stdout = """A
B
C
B"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_755_2_49d1bd(ledger_runner):
    """
    Source: 755.test
    Command: -F "%d\n" reg
    """
    journal = """; Test backwards compatibility with ledger2

--date-format %Y/%m/%d

2009-04-17 * Test 1
    A                     10.00 EUR
    B

2009-04-18=2010-04-20 (110) Test 2
    * C                   20.00 EUR ;foo
    * B"""

    result = ledger_runner(
        command="-F \"%d\\n\" reg",
        journal=journal,
    )

    expected_stdout = """2009/04/17
2009/04/17
2009/04/18=2010/04/20
2009/04/18=2010/04/20"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_755_3_969d5d(ledger_runner):
    """
    Source: 755.test
    Command: -F "%D\n" reg
    """
    journal = """; Test backwards compatibility with ledger2

--date-format %Y/%m/%d

2009-04-17 * Test 1
    A                     10.00 EUR
    B

2009-04-18=2010-04-20 (110) Test 2
    * C                   20.00 EUR ;foo
    * B"""

    result = ledger_runner(
        command="-F \"%D\\n\" reg",
        journal=journal,
    )

    expected_stdout = """2009/04/17
2009/04/17
2009/04/18
2009/04/18"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_755_4_b55de8(ledger_runner):
    """
    Source: 755.test
    Command: -F "%S\n" reg
    """
    journal = """; Test backwards compatibility with ledger2

--date-format %Y/%m/%d

2009-04-17 * Test 1
    A                     10.00 EUR
    B

2009-04-18=2010-04-20 (110) Test 2
    * C                   20.00 EUR ;foo
    * B"""

    result = ledger_runner(
        command="-F \"%S\\n\" reg",
        journal=journal,
    )

    expected_stdout = """$FILE
$FILE
$FILE
$FILE"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_755_5_1e24ab(ledger_runner):
    """
    Source: 755.test
    Command: -F "%b\n" reg
    """
    journal = """; Test backwards compatibility with ledger2

--date-format %Y/%m/%d

2009-04-17 * Test 1
    A                     10.00 EUR
    B

2009-04-18=2010-04-20 (110) Test 2
    * C                   20.00 EUR ;foo
    * B"""

    result = ledger_runner(
        command="-F \"%b\\n\" reg",
        journal=journal,
    )

    expected_stdout = """7
8
11
12"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_755_6_f0fde7(ledger_runner):
    """
    Source: 755.test
    Command: -F "%B\n" reg
    """
    journal = """; Test backwards compatibility with ledger2

--date-format %Y/%m/%d

2009-04-17 * Test 1
    A                     10.00 EUR
    B

2009-04-18=2010-04-20 (110) Test 2
    * C                   20.00 EUR ;foo
    * B"""

    result = ledger_runner(
        command="-F \"%B\\n\" reg",
        journal=journal,
    )

    expected_stdout = """90
126
168
209"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_755_7_c8be94(ledger_runner):
    """
    Source: 755.test
    Command: -F "%X%P\n" reg
    """
    journal = """; Test backwards compatibility with ledger2

--date-format %Y/%m/%d

2009-04-17 * Test 1
    A                     10.00 EUR
    B

2009-04-18=2010-04-20 (110) Test 2
    * C                   20.00 EUR ;foo
    * B"""

    result = ledger_runner(
        command="-F \"%X%P\\n\" reg",
        journal=journal,
    )

    expected_stdout = """* Test 1
* Test 1
* Test 2
* Test 2"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_755_8_eeae62(ledger_runner):
    """
    Source: 755.test
    Command: -F "%Y%P\n" reg
    """
    journal = """; Test backwards compatibility with ledger2

--date-format %Y/%m/%d

2009-04-17 * Test 1
    A                     10.00 EUR
    B

2009-04-18=2010-04-20 (110) Test 2
    * C                   20.00 EUR ;foo
    * B"""

    result = ledger_runner(
        command="-F \"%Y%P\\n\" reg",
        journal=journal,
    )

    expected_stdout = """* Test 1
* Test 1
Test 2
Test 2"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_755_9_50aff4(ledger_runner):
    """
    Source: 755.test
    Command: -F "%C%P\n" reg
    """
    journal = """; Test backwards compatibility with ledger2

--date-format %Y/%m/%d

2009-04-17 * Test 1
    A                     10.00 EUR
    B

2009-04-18=2010-04-20 (110) Test 2
    * C                   20.00 EUR ;foo
    * B"""

    result = ledger_runner(
        command="-F \"%C%P\\n\" reg",
        journal=journal,
    )

    expected_stdout = """Test 1
Test 1
(110) Test 2
(110) Test 2"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_755_10_4f020b(ledger_runner):
    """
    Source: 755.test
    Command: -F "%N\n" reg
    """
    journal = """; Test backwards compatibility with ledger2

--date-format %Y/%m/%d

2009-04-17 * Test 1
    A                     10.00 EUR
    B

2009-04-18=2010-04-20 (110) Test 2
    * C                   20.00 EUR ;foo
    * B"""

    result = ledger_runner(
        command="-F \"%N\\n\" reg",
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


def test_regress_777_0_ff9c63(ledger_runner):
    """
    Source: 777.test
    Command: bal
    """
    journal = """2012-07-01 * Test
   A      (1/9 FOO) @ 200.00 EUR
   B                  -22.22 EUR"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """          -22.22 EUR  B"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_783_0_95aa0a(ledger_runner):
    """
    Source: 783.test
    Command: bal 'expenses:'
    """
    journal = """= %class = Booga
    (Expenses:Electronics)    (amount)

= %class=Education
    (Expenses:Education)    (amount)

2025/12/15 * Electronics
    Assets                                   $100.00
    Expenses
    ; class: Booga


2025/12/15 * Textbooks
    Assets                                    $10.00
    Expenses
    ; class: Education"""

    result = ledger_runner(
        command="bal 'expenses:'",
        journal=journal,
    )

    expected_stdout = """            $-110.00  Expenses
             $-10.00    Education
            $-100.00    Electronics
--------------------
            $-110.00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_785_0_36cd38(ledger_runner):
    """
    Source: 785.test
    Command: source
    """
    journal = """account AA
    alias

account BB
    default

account CC
    note

account DD
    payee

account EE
    value

account FF
    assert

account GG
    check

account HH
    eval

account II
    expr

commodity AAA
    alias

commodity BBB
    default

commodity CCC
    nomarket

commodity DDD
    value

commodity EEE
    format

commodity FFF
    note

payee FOO
    alias
    uuid fooo

payee BAR
    uuid"""

    result = ledger_runner(
        command="source",
        journal=journal,
    )

    expected_stdout = """"""
    expected_exit_code = 14

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_786a3dd0_0_a6836b(ledger_runner):
    """
    Source: 786A3DD0.test
    Command: pricedb --sort date
    """
    journal = """D 1000.00 EUR

2011-02-27 * Australia
    A    -100.00 AUD @ 0.746 EUR
    B

2012-03-12 * Withdrawal
    Assets:Cash                           USD 200.00 
    Expenses:Banking:Fees                   USD 2.50
    Assets:Chequing                      CAD -203.42
    Epenses:Banking:Fees                    CAD 2.00
    Assets:Chequing                        CAD -2.00"""

    result = ledger_runner(
        command="pricedb --sort date",
        journal=journal,
    )

    expected_stdout = """P 2011/02/27 00:00:00 AUD 0.746 EUR
P 2012/03/12 00:00:00 USD CAD 1.00454320987654321"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_793f6bf0_0_ce7151(ledger_runner):
    """
    Source: 793F6BF0.test
    Command: entry 2009/03/15 book 10
    """
    journal = """N $

= /^Expenses:Books/
    (Liabilities:Taxes)             -0.10

~ Monthly
    Assets:Bank:Checking          $500.00
    Income:Salary

2004/05/01 * Checking balance
    Assets:Bank:Checking        $1,000.00
    Equity:Opening Balances

2004/05/03=2004/05/01 * Investment balance
    Assets:Brokerage              50 AAPL @ $30.00
    Equity:Opening Balances

2004/05/14 * Páy dày
    Assets:Bank:Checking          500.00€
    Income:Salary

2004/05/14 * Another dày in which there is Páying
    Asséts:Bánk:Chécking:Asséts:Bánk:Chécking          $500.00
    Income:Salary

2004/05/14 * Another dày in which there is Páying
    Русский язык:Русский язык:Русский язык:Русский язык  $1000.00
    Income:Salary

2004/05/27 Book Store
    Expenses:Books                 $20.00
    Expenses:Cards                 $40.00
    Expenses:Docs                  $30.00
    Liabilities:MasterCard

2004/05/27 (100) Credit card company
    ; This is an xact note!
    ; Sample: Value
    Liabilities:MasterCard         $20.00
    ; This is a posting note!
    ; Sample: Another Value
    ; :MyTag:
    Assets:Bank:Checking
    ; :AnotherTag:"""

    result = ledger_runner(
        command="entry 2009/03/15 book 10",
        journal=journal,
    )

    expected_stdout = """2009/03/15 Book Store
    Expenses:Books                            $10.00
    Liabilities:MasterCard"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_7c44010b_0_fd6ed5(ledger_runner):
    """
    Source: 7C44010B.test
    Command: reg -X F -J Assets
    """
    journal = """D 1000,00 €

1994/1/1 Company
 Assets:Checking  10000 F
 Income:Salary

1998/1/1 Transfer
 Assets:US account  200 $
 Assets:Checking  -1000 F

P 1998/12/31 $ 6 F

1999/1/1 Books
 Expenses:Books  200 $
 Assets:US account

P 2002/1/1 € 6,55957 F

2002/1/1 Company
 Assets:Checking  2000 €
 Income:Salary"""

    result = ledger_runner(
        command="reg -X F -J Assets",
        journal=journal,
    )

    expected_stdout = """1994-01-01 10000
1998-01-01 11000
1998-01-01 10000
1998-12-31 10200
1999-01-01 9000
2002-01-01 22119.14"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_7f3650fd_0_5ad9f5(ledger_runner):
    """
    Source: 7F3650FD.test
    Command: period --now=2010/11/01 12/01
    """
    journal = """"""

    result = ledger_runner(
        command="period --now=2010/11/01 12/01",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_DATE:  month Dec day 1
END_REACHED: <EOF>

--- Before stabilization ---
   range: in month Dec day 1

--- After stabilization ---
   range: in month Dec day 1
   start: 10-Dec-01
  finish: 10-Dec-02

--- Sample dates in range (max. 20) ---
 1: 10-Dec-01"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_7f3650fd_1_5dc9b7(ledger_runner):
    """
    Source: 7F3650FD.test
    Command: period --now=2010/11/01 10/01
    """
    journal = """"""

    result = ledger_runner(
        command="period --now=2010/11/01 10/01",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_DATE:  month Oct day 1
END_REACHED: <EOF>

--- Before stabilization ---
   range: in month Oct day 1

--- After stabilization ---
   range: in month Oct day 1
   start: 10-Oct-01
  finish: 10-Oct-02

--- Sample dates in range (max. 20) ---
 1: 10-Oct-01"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_7f3650fd_2_e85e00(ledger_runner):
    """
    Source: 7F3650FD.test
    Command: period --now=2010/11/01 2009/10
    """
    journal = """"""

    result = ledger_runner(
        command="period --now=2010/11/01 2009/10",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_DATE:  year 2009 month Oct
END_REACHED: <EOF>

--- Before stabilization ---
   range: in year 2009 month Oct

--- After stabilization ---
   range: in year 2009 month Oct
   start: 09-Oct-01
  finish: 09-Nov-01

--- Sample dates in range (max. 20) ---
 1: 09-Oct-01"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_7f3650fd_3_3b4cb1(ledger_runner):
    """
    Source: 7F3650FD.test
    Command: period --now=2010/11/01 2009/10/01
    """
    journal = """"""

    result = ledger_runner(
        command="period --now=2010/11/01 2009/10/01",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_DATE:  year 2009 month Oct day 1
END_REACHED: <EOF>

--- Before stabilization ---
   range: in year 2009 month Oct day 1

--- After stabilization ---
   range: in year 2009 month Oct day 1
   start: 09-Oct-01
  finish: 09-Oct-02

--- Sample dates in range (max. 20) ---
 1: 09-Oct-01"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_7f3650fd_4_dacb8e(ledger_runner):
    """
    Source: 7F3650FD.test
    Command: period --now=2010/11/01 2009
    """
    journal = """"""

    result = ledger_runner(
        command="period --now=2010/11/01 2009",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_INT: 2009
END_REACHED: <EOF>

--- Before stabilization ---
   range: in year 2009

--- After stabilization ---
   range: in year 2009
   start: 09-Jan-01
  finish: 10-Jan-01

--- Sample dates in range (max. 20) ---
 1: 09-Jan-01"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_8254755e_0_8ed297(ledger_runner):
    """
    Source: 8254755E.test
    Command: bal --flat food:out --now=2009/12/31
    """
    journal = """~ Monthly
  Expenses:Auto:Fuel           $120.00
  Expenses:Food:Out            $100.00
  Expenses:Food:Groceries      $350.00
  Assets

2009/11/01
  Expenses:Food:Out             $50.00
  Assets"""

    result = ledger_runner(
        command="bal --flat food:out --now=2009/12/31",
        journal=journal,
    )

    expected_stdout = """              $50.00  Expenses:Food:Out"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_8254755e_1_4535f3(ledger_runner):
    """
    Source: 8254755E.test
    Command: bal --flat --budget food:out --now=2009/12/31
    """
    journal = """~ Monthly
  Expenses:Auto:Fuel           $120.00
  Expenses:Food:Out            $100.00
  Expenses:Food:Groceries      $350.00
  Assets

2009/11/01
  Expenses:Food:Out             $50.00
  Assets"""

    result = ledger_runner(
        command="bal --flat --budget food:out --now=2009/12/31",
        journal=journal,
    )

    expected_stdout = """            $-150.00  Expenses:Food:Out"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_82763d86_0_0be7d3(ledger_runner):
    """
    Source: 82763D86.test
    Command: -s reg liabilities
    """
    journal = """; Test for: 'ledger -f doc/sample.dat reg -s -n liab' elides too much
; It collapses the account down to "<Total>", even though there was
; only one account!

= /^Expenses:Books/
  (Liabilities:Taxes)             -0.10

~ Monthly
  Assets:Bank:Checking          $500.00
  Income:Salary

2004/05/01 * Checking balance
  Assets:Bank:Checking        $1,000.00
  Equity:Opening Balances

2004/05/01 * Investment balance
  Assets:Brokerage              50 AAPL @ $30.00
  Equity:Opening Balances

2004/05/14 * Pay day
  Assets:Bank:Checking          $500.00
  Income:Salary

2004/05/27 Book Store
  Expenses:Books                 $20.00
  Liabilities:MasterCard

2004/05/27 (100) Credit card company
  Liabilities:MasterCard         $20.00
  Assets:Bank:Checking"""

    result = ledger_runner(
        command="-s reg liabilities",
        journal=journal,
    )

    expected_stdout = """04-May-27 - 04-May-27           (Liabilities:Taxes)          $-2.00       $-2.00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_83b4a0e5_0_e2946e(ledger_runner):
    """
    Source: 83B4A0E5.test
    Command: reg food
    """
    journal = """P 2012-03-01 EUR $2
P 2012-03-01 GBP $2

2012-03-05 KFC
    Expenses:Food                10 EUR
    Assets:Cash

2012-03-10 KFC
    Expenses:Food                10 GBP
    Assets:Cash"""

    result = ledger_runner(
        command="reg food",
        journal=journal,
    )

    expected_stdout = """12-Mar-05 KFC                   Expenses:Food                10 EUR       10 EUR
12-Mar-10 KFC                   Expenses:Food                10 GBP       10 EUR
                                                                          10 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_83b4a0e5_1_dab1ae(ledger_runner):
    """
    Source: 83B4A0E5.test
    Command: reg food -V
    """
    journal = """P 2012-03-01 EUR $2
P 2012-03-01 GBP $2

2012-03-05 KFC
    Expenses:Food                10 EUR
    Assets:Cash

2012-03-10 KFC
    Expenses:Food                10 GBP
    Assets:Cash"""

    result = ledger_runner(
        command="reg food -V",
        journal=journal,
    )

    expected_stdout = """12-Mar-05 KFC                   Expenses:Food                   $20          $20
12-Mar-10 KFC                   Expenses:Food                   $20          $40"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_83b4a0e5_2_4f5a71(ledger_runner):
    """
    Source: 83B4A0E5.test
    Command: reg food -X '$'
    """
    journal = """P 2012-03-01 EUR $2
P 2012-03-01 GBP $2

2012-03-05 KFC
    Expenses:Food                10 EUR
    Assets:Cash

2012-03-10 KFC
    Expenses:Food                10 GBP
    Assets:Cash"""

    result = ledger_runner(
        command="reg food -X '$'",
        journal=journal,
    )

    expected_stdout = """12-Mar-05 KFC                   Expenses:Food                   $20          $20
12-Mar-10 KFC                   Expenses:Food                   $20          $40"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_83b4a0e5_3_94f9d3(ledger_runner):
    """
    Source: 83B4A0E5.test
    Command: reg food -X '$,GBP'
    """
    journal = """P 2012-03-01 EUR $2
P 2012-03-01 GBP $2

2012-03-05 KFC
    Expenses:Food                10 EUR
    Assets:Cash

2012-03-10 KFC
    Expenses:Food                10 GBP
    Assets:Cash"""

    result = ledger_runner(
        command="reg food -X '$,GBP'",
        journal=journal,
    )

    expected_stdout = """12-Mar-05 KFC                   Expenses:Food                   $20          $20
12-Mar-10 KFC                   Expenses:Food                10 GBP          $20
                                                                          10 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_83b4a0e5_4_ac301d(ledger_runner):
    """
    Source: 83B4A0E5.test
    Command: reg food -X '$!,GBP'
    """
    journal = """P 2012-03-01 EUR $2
P 2012-03-01 GBP $2

2012-03-05 KFC
    Expenses:Food                10 EUR
    Assets:Cash

2012-03-10 KFC
    Expenses:Food                10 GBP
    Assets:Cash"""

    result = ledger_runner(
        command="reg food -X '$!,GBP'",
        journal=journal,
    )

    expected_stdout = """12-Mar-05 KFC                   Expenses:Food                   $20          $20
12-Mar-10 KFC                   Expenses:Food                   $20          $40"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_83b4a0e5_5_5c1d1d(ledger_runner):
    """
    Source: 83B4A0E5.test
    Command: reg food -X '$,EUR'
    """
    journal = """P 2012-03-01 EUR $2
P 2012-03-01 GBP $2

2012-03-05 KFC
    Expenses:Food                10 EUR
    Assets:Cash

2012-03-10 KFC
    Expenses:Food                10 GBP
    Assets:Cash"""

    result = ledger_runner(
        command="reg food -X '$,EUR'",
        journal=journal,
    )

    expected_stdout = """12-Mar-05 KFC                   Expenses:Food                10 EUR       10 EUR
12-Mar-10 KFC                   Expenses:Food                   $20          $20
                                                                          10 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_854150df_0_416ae7(ledger_runner):
    """
    Source: 854150DF.test
    Command: bal --flat -d "depth>=2"
    """
    journal = """2011-11-10 * test
    A:B:C                                   12.50 GBP
    A:C"""

    result = ledger_runner(
        command="bal --flat -d \"depth>=2\"",
        journal=journal,
    )

    expected_stdout = """           12.50 GBP  A:B:C
          -12.50 GBP  A:C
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


def test_regress_854150df_1_6e7d5e(ledger_runner):
    """
    Source: 854150DF.test
    Command: bal --flat -d "depth>1"
    """
    journal = """2011-11-10 * test
    A:B:C                                   12.50 GBP
    A:C"""

    result = ledger_runner(
        command="bal --flat -d \"depth>1\"",
        journal=journal,
    )

    expected_stdout = """           12.50 GBP  A:B:C
          -12.50 GBP  A:C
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


def test_regress_854150df_2_8ac60c(ledger_runner):
    """
    Source: 854150DF.test
    Command: bal --flat -d "depth>2"
    """
    journal = """2011-11-10 * test
    A:B:C                                   12.50 GBP
    A:C"""

    result = ledger_runner(
        command="bal --flat -d \"depth>2\"",
        journal=journal,
    )

    expected_stdout = """           12.50 GBP  A:B:C"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_854150df_3_3e5637(ledger_runner):
    """
    Source: 854150DF.test
    Command: bal --flat -d "depth==2"
    """
    journal = """2011-11-10 * test
    A:B:C                                   12.50 GBP
    A:C"""

    result = ledger_runner(
        command="bal --flat -d \"depth==2\"",
        journal=journal,
    )

    expected_stdout = """          -12.50 GBP  A:C"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_86d2bdc4_0_6c2608(ledger_runner):
    """
    Source: 86D2BDC4.test
    Command: reg -B
    """
    journal = """2009/06/03 Westjet
   Expenses:Transportation:Air             C$429.80 @ 1.572865
   Expenses:Bank:Fees                           2.73
   Liabilities:Mastercard"""

    result = ledger_runner(
        command="reg -B",
        journal=journal,
    )

    expected_stdout = """09-Jun-03 Westjet               Expe:Transportatio:Air   676.017377   676.017377
                                Expenses:Bank:Fees             2.73   678.747377
                                Liabilities:Mastercard  -678.747377            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_889bb167_0_e7cf8d(ledger_runner):
    """
    Source: 889BB167.test
    Command: reg income:adse -X GBP -H
    """
    journal = """D 1000.00 GBP

P 2011-01-01 EUR 0.8604 GBP
P 2011-02-01 EUR 0.8576 GBP

2011-01-31 * AdSense earnings
    Assets:Receivable:AdSense              11.00 EUR
    Income:AdSense

2011-02-28 * AdSense earnings
    Assets:Receivable:AdSense              10.00 EUR
    Income:AdSense"""

    result = ledger_runner(
        command="reg income:adse -X GBP -H",
        journal=journal,
    )

    expected_stdout = """11-Jan-31 AdSense earnings      Income:AdSense            -9.46 GBP    -9.46 GBP
11-Feb-28 AdSense earnings      Income:AdSense            -8.58 GBP   -18.04 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_8ce88db4_0_31efff(ledger_runner):
    """
    Source: 8CE88DB4.test
    Command: pricedb
    """
    journal = """2010-01-01 * Test
    Expenses:Food                         100.00 EUR
    Assets:Cash                          -100.00 EUR

2011-07-30 * Exchange EUR to BAM
    Assets:Cash                           -22.00 EUR
    Assets:Cash                            44.00 BAM"""

    result = ledger_runner(
        command="pricedb",
        journal=journal,
    )

    expected_stdout = """P 2011/07/30 00:00:00 EUR 2.00 BAM"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_8eaf77c0_0_33c0ee(ledger_runner):
    """
    Source: 8EAF77C0.test
    Command: reg
    """
    journal = """2011/08/05 Rehab Donation
    Asset:Bank:Boi:Current:Dk                10
    Expenses:Misc:Charity

 2011/08/07 Net Salary
    Asset:Bank:Boi:Savings:Dk           -3016.24
    Income:NetSalary:Dk

2011/08/30 Net Salary
    Asset:Bank:Boi:Savings:Dk           -3016.24
    Income:NetSalary:Dk"""

    result = ledger_runner(
        command="reg",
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


def test_regress_95350193_0_31efff(ledger_runner):
    """
    Source: 95350193.test
    Command: pricedb
    """
    journal = """2011-11-08 * Test
    Assets:Voucher:Amazon                 137.87 GBP (48H5)
    Assets:Cash                          -137.87 GBP"""

    result = ledger_runner(
        command="pricedb",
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


def test_regress_96a8e4a1_0_5d2a6a(ledger_runner):
    """
    Source: 96A8E4A1.test
    Command: -X EUR -H bal
    """
    journal = """2011-01-31 * Test
    Expenses:Travel        1 "Spr MegaBonus"
    Assets:Voucher"""

    result = ledger_runner(
        command="-X EUR -H bal",
        journal=journal,
    )

    expected_stdout = """  -1 "Spr MegaBonus"  Assets:Voucher
   1 "Spr MegaBonus"  Expenses:Travel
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


def test_regress_981_0_ff9c63(ledger_runner):
    """
    Source: 981.test
    Command: bal
    """
    journal = """; Test a regex longer than 255 char

tag Project
    check value =~ /^(0ad|ankur|aptosid|archlinux|chakra|debian|debconf14|debconf15|debconf16|drizzle|ffmpeg|ffmpeg|fluxbox|freedesktop|freedombox|gallery|texmacs|haskell|jenkins|libreoffice|madwifi|mingw|openvas|openwrt|openbioinformatics|openembedded|openvoting|osunix|path64|plan9|postgresql|privoxy|smc|helios|tidesdk|tux4kids|yafaray|spi)$/

2016-01-01 * Test - correct tag
    Expenses:Hosting                    20.00 USD
        ; Project: debian
    Assets:Cash                        -20.00 USD

2016-02-01 * Test - wrong tag
    Expenses:Hosting                    20.00 USD
        ; Project: foo
    Assets:Cash                        -20.00 USD"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """          -40.00 USD  Assets:Cash
           40.00 USD  Expenses:Hosting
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


def test_regress_981_1_a3e49a(ledger_runner):
    """
    Source: 981.test
    Command: reg --limit 'payee =~ /XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
    """
    journal = """; Test a regex longer than 255 char

tag Project
    check value =~ /^(0ad|ankur|aptosid|archlinux|chakra|debian|debconf14|debconf15|debconf16|drizzle|ffmpeg|ffmpeg|fluxbox|freedesktop|freedombox|gallery|texmacs|haskell|jenkins|libreoffice|madwifi|mingw|openvas|openwrt|openbioinformatics|openembedded|openvoting|osunix|path64|plan9|postgresql|privoxy|smc|helios|tidesdk|tux4kids|yafaray|spi)$/

2016-01-01 * Test - correct tag
    Expenses:Hosting                    20.00 USD
        ; Project: debian
    Assets:Cash                        -20.00 USD

2016-02-01 * Test - wrong tag
    Expenses:Hosting                    20.00 USD
        ; Project: foo
    Assets:Cash                        -20.00 USD"""

    result = ledger_runner(
        command="reg --limit 'payee =~ /XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX/'",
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


def test_regress_982_0_33c0ee(ledger_runner):
    """
    Source: 982.test
    Command: reg
    """
    journal = """2025/12/27 * Foo
    Foo::Bar                                     $10
    Expenses"""

    result = ledger_runner(
        command="reg",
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


def test_regress_989_0_3e5dd5(ledger_runner):
    """
    Source: 989.test
    Command: bal --time-colon
    """
    journal = """; Test for issue #989
; Fixed by PR #207: Apply --time-colon option only to time commodities
; https://github.com/ledger/ledger/issues/989
; --time-colon option should not affect non-time values

2024/01/01 Test
    Expenses        $1,234.56
    Assets

; Verify --time-colon doesn't affect regular currency formatting"""

    result = ledger_runner(
        command="bal --time-colon",
        journal=journal,
    )

    expected_stdout = """          $-1,234.56  Assets
           $1,234.56  Expenses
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


def test_regress_999_a_0_afae32(ledger_runner):
    """
    Source: 999-a.test
    Command: prices
    """
    journal = """2012-03-10 My Brother
         Assets:Brokerage            1000 AAPL (@) $1
         Income:Gifts Received"""

    result = ledger_runner(
        command="prices",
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


def test_regress_999_b_0_31efff(ledger_runner):
    """
    Source: 999-b.test
    Command: pricedb
    """
    journal = """2014-01-01 * Test
    Assets:Cash                   10.00 GBP
    Equity:Opening balance       -10.00 GBP

2014-02-01 * Exchange rate 1.10
    Assets:Cash        -1.00 GBP @ 1.10 EUR
    Assets:Cash                    1.10 EUR

2014-03-01 * Exchange rate 1.20
    Assets:Cash      -1.00 GBP (@) 1.20 EUR
    Assets:Cash                    1.20 EUR"""

    result = ledger_runner(
        command="pricedb",
        journal=journal,
    )

    expected_stdout = """P 2014/02/01 00:00:00 GBP 1.10 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_999_b_1_64931a(ledger_runner):
    """
    Source: 999-b.test
    Command: reg Equity:Opening -X EUR
    """
    journal = """2014-01-01 * Test
    Assets:Cash                   10.00 GBP
    Equity:Opening balance       -10.00 GBP

2014-02-01 * Exchange rate 1.10
    Assets:Cash        -1.00 GBP @ 1.10 EUR
    Assets:Cash                    1.10 EUR

2014-03-01 * Exchange rate 1.20
    Assets:Cash      -1.00 GBP (@) 1.20 EUR
    Assets:Cash                    1.20 EUR"""

    result = ledger_runner(
        command="reg Equity:Opening -X EUR",
        journal=journal,
    )

    expected_stdout = """14-Jan-01 Test                  Equity:Opening balance   -10.00 GBP   -10.00 GBP
14-Feb-01 Commodities revalued  <Revalued>                        0   -11.00 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_9e0e606d_0_825cf4(ledger_runner):
    """
    Source: 9E0E606D.test
    Command: reg income:ad -X GBP -H
    """
    journal = """D 1000.00 GBP

P 2011-02-01 EUR 0.8576 GBP
P 2011-03-01 EUR 0.8612 GBP
P 2011-04-01 EUR 0.8510 GBP

2011-01-31 * AdSense earnings
    Assets:Receivable:AdSense              11.00 EUR
    Income:AdSense

2011-02-28 * AdSense earnings
    Assets:Receivable:AdSense              10.00 EUR
    Income:AdSense"""

    result = ledger_runner(
        command="reg income:ad -X GBP -H",
        journal=journal,
    )

    expected_stdout = """11-Jan-31 AdSense earnings      Income:AdSense           -11.00 EUR   -11.00 EUR
11-Feb-28 Commodities revalued  <Revalued>                -9.43 GBP    -9.43 GBP
11-Feb-28 AdSense earnings      Income:AdSense            -8.58 GBP   -18.01 GBP"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_9eb10714_0_fa5cb2(ledger_runner):
    """
    Source: 9EB10714.test
    Command: reg -J -V ^Actif
    """
    journal = """1994/01/01 Achat Rialto
   Actif:Fixe:Rialto       2 Rialto
       Actif:BNP              -120000 €
   Actif:BNP        120000 €
   Revenu:Salaire           -120000 €

P 1995/01/01 Rialto 70000 €
P 1996/01/01 Rialto 90000 €
P 1997/01/01 Rialto 90000 €
P 1998/01/01 Rialto 105000 €
P 1999/01/01 Rialto 110000 €
P 2000/01/01 Rialto 120000 €
P 2001/01/01 Rialto 130000 €
P 2002/01/01 Rialto 140000 €
P 2003/01/01 Rialto 150000 €
P 2004/01/01 Rialto 160000 €
P 2005/01/01 Rialto 170000 €
P 2006/01/01 Rialto 180000 €
P 2007/01/01 Rialto 190000 €
P 2008/01/01 Rialto 200000 €
P 2009/01/01 Rialto 210000 €
P 2010/01/01 Rialto 211000 €"""

    result = ledger_runner(
        command="reg -J -V ^Actif",
        journal=journal,
    )

    expected_stdout = """1994-01-01 120000
1994-01-01 0
1994-01-01 120000
1995-01-01 140000
1996-01-01 180000
1998-01-01 210000
1999-01-01 220000
2000-01-01 240000
2001-01-01 260000
2002-01-01 280000
2003-01-01 300000
2004-01-01 320000
2005-01-01 340000
2006-01-01 360000
2007-01-01 380000
2008-01-01 400000
2009-01-01 420000
2010-01-01 422000"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_a013a73b_0_33c0ee(ledger_runner):
    """
    Source: A013A73B.test
    Command: reg
    """
    journal = """2014-01-01 c  ; x
  a    1
  b"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """14-Jan-01 c                     a                                 1            1
                                b                                -1            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_a28cf697_0_f7531e(ledger_runner):
    """
    Source: A28CF697.test
    Command: print
    """
    journal = """2010-02-05 * Flight SN2094
    Assets:Rewards:Airmiles                        125 "M&M"
    Income:Rewards"""

    result = ledger_runner(
        command="print",
        journal=journal,
    )

    expected_stdout = """2010/02/05 * Flight SN2094
    Assets:Rewards:Airmiles                125 "M&M"
    Income:Rewards"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_a3fa7601_0_9da50e(ledger_runner):
    """
    Source: A3FA7601.test
    Command: -f /dev/null --input-date-format '%m/%d/%Y' convert test/regress/A3FA7601.dat
    """
    journal = """"""

    result = ledger_runner(
        command="-f /dev/null --input-date-format '%m/%d/%Y' convert test/regress/A3FA7601.dat",
        journal=journal,
    )

    expected_stdout = """2011/12/12=2011/12/13 * (100) Test  ;test
    Expenses:Unknown                             $10
    Equity:Unknown                              $-10 = $20

2011/12/12=2011/12/12 * 
    Expenses:Unknown                             $10
    Equity:Unknown                              $-10 = $20"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_a560fdad_0_a30e6b(ledger_runner):
    """
    Source: A560FDAD.test
    Command: reg -X EUR -H
    """
    journal = """2012-01-01 * Opening balance
    Assets:Current                         17.43 EUR
    Assets:Investments                200 "LU02" @ 24.77 EUR
    Assets:Investments                 58 "LU02" @ 24.79900855 EUR
    Equity:Opening balance

2012-01-01 * Opening balance
    Assets:Pension                        785.44 GBP
    Assets:Pension               97.0017 "H2" @ 5.342999720204 GBP
    Assets:Pension                4.3441 "H1" @ 5.289999915108 GBP
    Equity:Opening balance

2012-01-01 * Opening balance: misc
    Assets:Piggy bank                       3.51 GBP
    Equity:Opening balance

2012-01-01 * Opening balance
    Assets:Rewards                   9836 AAdvantage
    Equity:Opening balance

2012-01-03 * Receivable
    Assets:Current
    Assets:Receivable                    -161.06 EUR
    Assets:Receivable                      -9.99 GBP @@ 11.65 EUR

2012-01-27 * Test
    Income:Test                         -2759.50 GBP
    Income:Test                          -110.76 GBP
    Assets:Foo                            345.57 GBP
    Expenses:Test                          16.47 GBP
    Expenses:Test                           6.33 GBP
    Expenses:Test                         261.39 GBP
    Assets:Current"""

    result = ledger_runner(
        command="reg -X EUR -H",
        journal=journal,
    )

    expected_stdout = """12-Jan-01 Opening balance       Assets:Current            17.43 EUR    17.43 EUR
                                Assets:Investments      4959.80 EUR  4977.23 EUR
                                Assets:Investments      1438.34 EUR  6415.57 EUR
                                Equity:Opening balance -6409.77 EUR     5.80 EUR
12-Jan-01 Opening balance       Assets:Pension           785.44 GBP     5.80 EUR
                                                                      785.44 GBP
                                Assets:Pension           97.0017 H2     5.80 EUR
                                                                      785.44 GBP
                                                                      97.0017 H2
                                Assets:Pension            4.3441 H1     5.80 EUR
                                                                      785.44 GBP
                                                                       4.3441 H1
                                                                      97.0017 H2
                                Equity:Opening balance -1326.70 GBP     5.80 EUR
                                                                     -541.26 GBP
                                                                       4.3441 H1
                                                                      97.0017 H2
12-Jan-01 Opening balance: misc Assets:Piggy bank          3.51 GBP     5.80 EUR
                                                                     -537.75 GBP
                                                                       4.3441 H1
                                                                      97.0017 H2
                                Equity:Opening balance    -3.51 GBP     5.80 EUR
                                                                     -541.26 GBP
                                                                       4.3441 H1
                                                                      97.0017 H2
12-Jan-01 Opening balance       Assets:Rewards         9836 AAdvantage 9836 AAdvantage
                                                                        5.80 EUR
                                                                     -541.26 GBP
                                                                       4.3441 H1
                                                                      97.0017 H2
                                Equity:Opening balance -9836 AAdvantage     5.80 EUR
                                                                     -541.26 GBP
                                                                       4.3441 H1
                                                                      97.0017 H2
12-Jan-03 Commodities revalued  <Revalued>                        0     5.80 EUR
12-Jan-03 Receivable            Assets:Current           172.71 EUR   178.51 EUR
                                Assets:Receivable       -161.06 EUR    17.45 EUR
                                Assets:Receivable        -11.65 EUR     5.80 EUR
12-Jan-27 Test                  <Adjustment>               0.01 EUR     5.81 EUR
                                Income:Test            -3218.04 EUR -3212.23 EUR
                                <Adjustment>              -0.01 EUR -3212.24 EUR
                                Income:Test             -129.16 EUR -3341.40 EUR
                                Assets:Foo               402.99 EUR -2938.41 EUR
                                Expenses:Test             19.21 EUR -2919.20 EUR
                                Expenses:Test              7.38 EUR -2911.82 EUR
                                <Adjustment>               0.01 EUR -2911.81 EUR
                                Expenses:Test            304.82 EUR -2606.99 EUR
                                <Adjustment>              -0.01 EUR -2607.00 EUR
                                Assets:Current          2612.80 EUR     5.80 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_a8fcc765_0_7d3bde(ledger_runner):
    """
    Source: A8FCC765.test
    Command: pricedb --price-db test/regress/A8FCC765.dat
    """
    journal = """2012-03-17 KFC
    Expenses:Food                20 CAD
    Assets:Cash"""

    result = ledger_runner(
        command="pricedb --price-db test/regress/A8FCC765.dat",
        journal=journal,
    )

    expected_stdout = """P 2012/03/16 06:47:12 CAD $2.50
P 2012/03/17 06:47:12 CAD $3.50"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_aa2ff2b_0_0fee41(ledger_runner):
    """
    Source: AA2FF2B.test
    Command: --args-only --decimal-comma bal
    """
    journal = """2008/01/20 * La Poste
    Revenu:Invest:Exonéré
    Actif:Courant:LaPosteLivretA         25,24 € = 25,24 €"""

    result = ledger_runner(
        command="--args-only --decimal-comma bal",
        journal=journal,
    )

    expected_stdout = """             25,24 €  Actif:Courant:LaPosteLivretA
            -25,24 €  Revenu:Invest:Exonéré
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


def test_regress_ace05ece_0_ff9ddf(ledger_runner):
    """
    Source: ACE05ECE.test
    Command: reg Hello
    """
    journal = """i 2011/07/20 17:00:00 Hello  Work project
o 2011/07/21 01:00:00 Hello"""

    result = ledger_runner(
        command="reg Hello",
        journal=journal,
    )

    expected_stdout = """11-Jul-20 Work project          Hello                         8.00h        8.00h"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_aede9734_0_1f2dee(ledger_runner):
    """
    Source: AEDE9734.test
    Command: bal --group-by "tag('trip')"
    """
    journal = """2011-02-23   Rocket Fuel
    Expenses:Travel   $100000000.00 ; trip: Moon 
    Asset:NASA

2011-02-23   Liquid Oxygen
    Expenses:Travel  $232233223.00  ; trip: Moon
    Asset:NASA"""

    result = ledger_runner(
        command="bal --group-by \"tag('trip')\"",
        journal=journal,
    )

    expected_stdout = """Moon
       $332233223.00  Expenses:Travel"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_afafb804_0_78815e(ledger_runner):
    """
    Source: AFAFB804.test
    Command: reg -S date,payee
    """
    journal = """; Test for: ledger should allow sorting by multiple criteria, like:
; -S date,payee

2010-02-09 * Z
    A         $10
    B

2010-02-09 * Y
    B         $10
    C

2010-02-09 * X
    C         $10
    D

2010-02-10 * Z
    A         $15
    B

2010-02-10 * Y
    B         $15
    C

2010-02-10 * X
    C         $15
    D"""

    result = ledger_runner(
        command="reg -S date,payee",
        journal=journal,
    )

    expected_stdout = """10-Feb-09 X                     C                               $10          $10
                                D                              $-10            0
10-Feb-09 Y                     B                               $10          $10
                                C                              $-10            0
10-Feb-09 Z                     A                               $10          $10
                                B                              $-10            0
10-Feb-10 X                     C                               $15          $15
                                D                              $-15            0
10-Feb-10 Y                     B                               $15          $15
                                C                              $-15            0
10-Feb-10 Z                     A                               $15          $15
                                B                              $-15            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_afafb804_1_f3a25d(ledger_runner):
    """
    Source: AFAFB804.test
    Command: reg -S payee,date
    """
    journal = """; Test for: ledger should allow sorting by multiple criteria, like:
; -S date,payee

2010-02-09 * Z
    A         $10
    B

2010-02-09 * Y
    B         $10
    C

2010-02-09 * X
    C         $10
    D

2010-02-10 * Z
    A         $15
    B

2010-02-10 * Y
    B         $15
    C

2010-02-10 * X
    C         $15
    D"""

    result = ledger_runner(
        command="reg -S payee,date",
        journal=journal,
    )

    expected_stdout = """10-Feb-09 X                     C                               $10          $10
                                D                              $-10            0
10-Feb-10 X                     C                               $15          $15
                                D                              $-15            0
10-Feb-09 Y                     B                               $10          $10
                                C                              $-10            0
10-Feb-10 Y                     B                               $15          $15
                                C                              $-15            0
10-Feb-09 Z                     A                               $10          $10
                                B                              $-10            0
10-Feb-10 Z                     A                               $15          $15
                                B                              $-15            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_align_amounts_0_f7531e(ledger_runner):
    """
    Source: align-amounts.test
    Command: print
    """
    journal = """; Amounts should still align even though the account names are much longer than
; the default --account-width.

2023/01/01 Transaction with short account names
    Assets:Short  -10 ABC
    Assets:Short  -10 ABC
    Expenses:Short  20 ABC

2023/01/01 Transaction with long account names
    Assets:Very:Long:Account:Name:That:Will:Push:The:Amount   -10 ABC
    Assets:Another:Long:Account:Name:That:Will:Push:The:Amount   -10 ABC
    Expenses:Short  20 ABC"""

    result = ledger_runner(
        command="print",
        journal=journal,
    )

    expected_stdout = """2023/01/01 Transaction with short account names
    Assets:Short                             -10 ABC
    Assets:Short                             -10 ABC
    Expenses:Short                            20 ABC

2023/01/01 Transaction with long account names
    Assets:Very:Long:Account:Name:That:Will:Push:The:Amount        -10 ABC
    Assets:Another:Long:Account:Name:That:Will:Push:The:Amount     -10 ABC
    Expenses:Short                                                  20 ABC"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_auto_pedantic_0_eac767(ledger_runner):
    """
    Source: auto_pedantic.test
    Command: --pedantic reg
    """
    journal = """commodity €
payee Apple
tag TVA

account Assets:Bank
account Expenses:Accessories
account TVA:$account

= /Expenses:?/ & %/TVA/
    (TVA:$account)                           (tag("TVA"))

2025/04/10 * Apple  ; TVA:: 0.2
    Assets:Bank
    Expenses:Accessories                     €100.00"""

    result = ledger_runner(
        command="--pedantic reg",
        journal=journal,
    )

    expected_stdout = """25-Apr-10 Apple                 Assets:Bank                €-100.00     €-100.00
                                Expenses:Accessories        €100.00            0
                                (T:Expens:Accessories)       €20.00       €20.00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_auto_pedantic_1_eeef5a(ledger_runner):
    """
    Source: auto_pedantic.test
    Command: --pedantic bal
    """
    journal = """commodity €
payee Apple
tag TVA

account Assets:Bank
account Expenses:Accessories
account TVA:$account

= /Expenses:?/ & %/TVA/
    (TVA:$account)                           (tag("TVA"))

2025/04/10 * Apple  ; TVA:: 0.2
    Assets:Bank
    Expenses:Accessories                     €100.00"""

    result = ledger_runner(
        command="--pedantic bal",
        journal=journal,
    )

    expected_stdout = """            €-100.00  Assets:Bank
             €100.00  Expenses:Accessories
              €20.00  TVA:Expenses:Accessories
--------------------
              €20.00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_b68ffb0d_0_f7531e(ledger_runner):
    """
    Source: B68FFB0D.test
    Command: print
    """
    journal = """D $1,000.00

2009/01/01 Sample
   assets  134.123 FOO @ $8.88
   assets  100 BAR @ $8.88
   equity"""

    result = ledger_runner(
        command="print",
        journal=journal,
    )

    expected_stdout = """2009/01/01 Sample
    assets                               134.123 FOO @ $8.88
    assets                                   100 BAR @ $8.88
    equity"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_bbfa1759_0_470d7d(ledger_runner):
    """
    Source: BBFA1759.test
    Command: period june 2008
    """
    journal = """"""

    result = ledger_runner(
        command="period june 2008",
        journal=journal,
    )

    expected_stdout = """--- Period expression tokens ---
TOK_A_MONTH: Jun
TOK_INT: 2008
END_REACHED: <EOF>

--- Before stabilization ---
   range: in year 2008 month Jun

--- After stabilization ---
   range: in year 2008 month Jun
   start: 08-Jun-01
  finish: 08-Jul-01

--- Sample dates in range (max. 20) ---
 1: 08-Jun-01"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_bf3c1f82_0_7e2637(ledger_runner):
    """
    Source: BF3C1F82.test
    Command: -f - reg
    """
    journal = """; Check that error reporting works for "-f -"

2012/02/30 * Test
  a  1
  b"""

    result = ledger_runner(
        command="-f - reg",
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


def test_regress_bf3c1f82_1_4b5d4e(ledger_runner):
    """
    Source: BF3C1F82.test
    Command: -f /dev/stdin reg
    """
    journal = """; Check that error reporting works for "-f -"

2012/02/30 * Test
  a  1
  b"""

    result = ledger_runner(
        command="-f /dev/stdin reg",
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


def test_regress_bfd3fbe1_0_a30e6b(ledger_runner):
    """
    Source: BFD3FBE1.test
    Command: reg -X EUR -H
    """
    journal = """2011-01-01 * Opening balance
    Assets:Investment                  100 "AAA" @ 16.58900489 EUR
    Assets:Investments                   5 "BBB" @ 24.79900855 EUR
    Equity:Opening balance

2011-02-10 * Reimbursement: Taxi / Subway / Bus / Train
    Assets:A                                              1.59 GBP
    Assets:B                  -1.80 EUR @ 0.884955752212389381 GBP"""

    result = ledger_runner(
        command="reg -X EUR -H",
        journal=journal,
    )

    expected_stdout = """11-Jan-01 Opening balance       Assets:Investment       1658.90 EUR  1658.90 EUR
                                Assets:Investments       124.00 EUR  1782.90 EUR
                                Equity:Opening balance -1782.90 EUR            0
11-Feb-10 Reimbursement: Taxi.. Assets:A                   1.80 EUR     1.80 EUR
                                Assets:B                  -1.80 EUR            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_c0212eac_0_33c0ee(ledger_runner):
    """
    Source: C0212EAC.test
    Command: reg
    """
    journal = """2007-01-01 Opening balances
  Assets:Cash         10.00 EUR
  Equity:Opening balances

2008-01-01 Buy 5.00 GBP
  Assets:Cash               5.00 GBP @ 1.4 EUR
  Assets:Checking

2009-01-01 Sell 5.00 GBP for 7.50 EUR that I bought for 7.00 EUR
 Assets:Cash                       -5.00 GBP {=1.4 EUR} @ 1.5 EUR
 Assets:Checking                     7.50 EUR
 Income:Gain

P 2009-02-01 00:00:00 GBP 1.5 EUR"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """07-Jan-01 Opening balances      Assets:Cash               10.00 EUR    10.00 EUR
                                Equit:Opening balances   -10.00 EUR            0
08-Jan-01 Buy 5.00 GBP          Assets:Cash                5.00 GBP     5.00 GBP
                                Assets:Checking           -7.00 EUR    -7.00 EUR
                                                                        5.00 GBP
09-Jan-01 Sell 5.00 GBP for 7.. Assets:Cash            -5.00 GBP {=1.40 EUR}    -7.00 EUR
                                                                        5.00 GBP
                                                           -5.00 GBP {=1.40 EUR}
                                Assets:Checking            7.50 EUR     0.50 EUR
                                                                        5.00 GBP
                                                           -5.00 GBP {=1.40 EUR}
                                Income:Gain               -0.50 EUR     5.00 GBP
                                                           -5.00 GBP {=1.40 EUR}"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_c19e4e9b_0_19759e(ledger_runner):
    """
    Source: C19E4E9B.test
    Command: reg --format "%S: %D %P %t %T\n"
    """
    journal = """2012-01-01=2012-01-02 * Buy AAA
    A         1 AAA @ 1.00 EUR
    B                -1.00 EUR

2012-02-01 * Buy AAA
    A         1 AAA @ 2.00 EUR
    B                -2.00 EUR"""

    result = ledger_runner(
        command="reg --format \"%S: %D %P %t %T\\n\"",
        journal=journal,
    )

    expected_stdout = """$FILE: 2012/01/01 Buy AAA 1 AAA 1 AAA
$FILE: 2012/01/01 Buy AAA -1.00 EUR 1 AAA
-1.00 EUR
$FILE: 2012/02/01 Buy AAA 1 AAA 2 AAA
-1.00 EUR
$FILE: 2012/02/01 Buy AAA -2.00 EUR 2 AAA
-3.00 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_c523e23f_0_ff9c63(ledger_runner):
    """
    Source: C523E23F.test
    Command: bal
    """
    journal = """D 1.000,00€

2009/03/16 * denn's
  ; Kauf: Yogi-Tee 
  Aufwand:Einkauf:Lebensmittel            17,94€
  Aktiva:Bank:Girokonto

2009/03/24 Ansparen
  Aktiva:Bank:Sparkonto                  800,00€
  Aktiva:Bank:Girokonto"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """             -17,94€  Aktiva:Bank
            -817,94€    Girokonto
             800,00€    Sparkonto
              17,94€  Aufwand:Einkauf:Lebensmittel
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


def test_regress_c927cffe_0_33c0ee(ledger_runner):
    """
    Source: C927CFFE.test
    Command: reg
    """
    journal = """2010/02/09 * Test 1
    A         $10
    B

2010/02/10 * Test 2
    B         $10
    C

2010/02/11 * Test 3
    C         $10
    D"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """test -l "date>=[2010/02/10]" reg
10-Feb-10 Test 2                B                               $10          $10
                                C                              $-10            0
10-Feb-11 Test 3                C                               $10          $10
                                D                              $-10            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_c927cffe_1_ade149(ledger_runner):
    """
    Source: C927CFFE.test
    Command: -l "date<=[2010/02/10]" reg
    """
    journal = """2010/02/09 * Test 1
    A         $10
    B

2010/02/10 * Test 2
    B         $10
    C

2010/02/11 * Test 3
    C         $10
    D"""

    result = ledger_runner(
        command="-l \"date<=[2010/02/10]\" reg",
        journal=journal,
    )

    expected_stdout = """10-Feb-09 Test 1                A                               $10          $10
                                B                              $-10            0
10-Feb-10 Test 2                B                               $10          $10
                                C                              $-10            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_c927cffe_2_c8aada(ledger_runner):
    """
    Source: C927CFFE.test
    Command: -l "date==[2010/02/10]" reg
    """
    journal = """2010/02/09 * Test 1
    A         $10
    B

2010/02/10 * Test 2
    B         $10
    C

2010/02/11 * Test 3
    C         $10
    D"""

    result = ledger_runner(
        command="-l \"date==[2010/02/10]\" reg",
        journal=journal,
    )

    expected_stdout = """10-Feb-10 Test 2                B                               $10          $10
                                C                              $-10            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_c927cffe_3_3721b0(ledger_runner):
    """
    Source: C927CFFE.test
    Command: -l "date>[2010/02/10]" reg
    """
    journal = """2010/02/09 * Test 1
    A         $10
    B

2010/02/10 * Test 2
    B         $10
    C

2010/02/11 * Test 3
    C         $10
    D"""

    result = ledger_runner(
        command="-l \"date>[2010/02/10]\" reg",
        journal=journal,
    )

    expected_stdout = """10-Feb-11 Test 3                C                               $10          $10
                                D                              $-10            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_c927cffe_4_269266(ledger_runner):
    """
    Source: C927CFFE.test
    Command: -l "date<[2010/02/10]" reg
    """
    journal = """2010/02/09 * Test 1
    A         $10
    B

2010/02/10 * Test 2
    B         $10
    C

2010/02/11 * Test 3
    C         $10
    D"""

    result = ledger_runner(
        command="-l \"date<[2010/02/10]\" reg",
        journal=journal,
    )

    expected_stdout = """10-Feb-09 Test 1                A                               $10          $10
                                B                              $-10            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_c9d593b3_0_4311c3(ledger_runner):
    """
    Source: C9D593B3.test
    Command: payees
    """
    journal = """2012-03-16 KFC
    Expenses:Food                $20
    Assets:Cash

2012-03-16 KFC 
    Expenses:Food                $20
    Assets:Cash

2012-03-16 KFC  
    Expenses:Food                $20
    Assets:Cash

2012-03-16 KFC   
    Expenses:Food                $20
    Assets:Cash

2012-03-16 KFC	
    Expenses:Food                $20
    Assets:Cash"""

    result = ledger_runner(
        command="payees",
        journal=journal,
    )

    expected_stdout = """KFC"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_cae63f5c_a_0_08541f(ledger_runner):
    """
    Source: CAE63F5C-a.test
    Command: reg a
    """
    journal = """2011/03/01 test1
    a                       4.00 €
    b

2011/03/02 test2
    a                       4.00 €
    b

2011/03/03 test2
    a                       4.00 €
    b"""

    result = ledger_runner(
        command="reg a",
        journal=journal,
    )

    expected_stdout = """11-Mar-01 test1                 a                            4.00 €       4.00 €
11-Mar-02 test2                 a                            4.00 €       8.00 €
11-Mar-03 test2                 a                            4.00 €      12.00 €"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_cae63f5c_b_0_4f8ace(ledger_runner):
    """
    Source: CAE63F5C-b.test
    Command: bal -X $
    """
    journal = """2012/08/22 Payment
    Accrued                       €208.00  {=$1.3109}     @ $1.2799
    Expenses                        €4.16  {=$1.2798689}  @ $1.2799
    Assets                       $-271.54
    Income:Currency Conversion     $-6.45"""

    result = ledger_runner(
        command="bal -X $",
        journal=journal,
    )

    expected_stdout = """             $272.67  Accrued
            $-271.54  Assets
               $5.32  Expenses
              $-6.45  Income:Currency Conversion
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


def test_regress_cae63f5c_c_0_4f8ace(ledger_runner):
    """
    Source: CAE63F5C-c.test
    Command: bal -X $
    """
    journal = """2012/08/22 Payment
    Accrued                       €208.00  {=$1.3109}     @ $1.2798689
    Expenses                      €4.16    {=$1.2798689}  @ $1.2798689
    Assets                        $-271.54
    Income:Currency Conversion    $-6.45"""

    result = ledger_runner(
        command="bal -X $",
        journal=journal,
    )

    expected_stdout = """             $272.67  Accrued
            $-271.54  Assets
               $5.32  Expenses
              $-6.45  Income:Currency Conversion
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


def test_regress_ceecc0b0_0_c05f85(ledger_runner):
    """
    Source: CEECC0B0.test
    Command: equity
    """
    journal = """2012-01-01 * Opening Balances
    Assets:Cash                           100.00 EUR
    Equity:Opening balances              -100.00 EUR

2012-01-02 * Buy AAA
    Assets:Investments             1 AAA @ 10.00 EUR
    Assets:Cash                           -10.00 EUR

2012-01-03 * Sell AAA
    Assets:Investments            -1 AAA @ 10.00 EUR
    Assets:Cash                            10.00 EUR"""

    result = ledger_runner(
        command="equity",
        journal=journal,
    )

    expected_stdout = """2012/01/03 Opening Balances
    Assets:Cash                           100.00 EUR
    Equity:Opening balances"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_cfe5d8aa_0_33c0ee(ledger_runner):
    """
    Source: CFE5D8AA.test
    Command: reg
    """
    journal = """~ monthly
  assets:checking  $1,000.00
  income:work:salary  $-1,000.00

~ monthly
  ; note
  assets:checking  $1,000.00
  income:work:salary  $-1,000.00

~ monthly
  assets:checking  $1,000.00
  income:work:salary

~ monthly
  ; note
  assets:checking  $1,000.00
  income:work:salary"""

    result = ledger_runner(
        command="reg",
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


def test_regress_cmd_balance_parent_has_transaction_0_ff9c63(ledger_runner):
    """
    Source: cmd-balance-parent-has-transaction.test
    Command: bal
    """
    journal = """2021/01/01 Test
	Left Column:Account A:Sub-Account    100
	Right Column:Account 1:Sub-Account  -100

2021/01/02 Test
	Left Column:Account A               -100
	Right Column:Account 2               100"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """                   0  Left Column:Account A
                 100    Sub-Account
                   0  Right Column
                -100    Account 1:Sub-Account
                 100    Account 2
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


def test_regress_commodity_equivalency_0_ff9c63(ledger_runner):
    """
    Source: commodity_equivalency.test
    Command: bal
    """
    journal = """C 1.00000000 BTC = 100000000 sat

2022/10/01 Sell
    Bank                                                $20000
    Wallet                                                  -1 BTC"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """              $20000  Bank
     -1.00000000 BTC  Wallet
--------------------
              $20000
     -1.00000000 BTC"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_commodity_equivalency_2_0_ff9c63(ledger_runner):
    """
    Source: commodity_equivalency_2.test
    Command: bal
    """
    journal = """C 1.00000000 BTC = 100000000 sat

2022/10/01 Sell
    Wallet                                                  -1 BTC
    Bank                                                $20000"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """              $20000  Bank
     -1.00000000 BTC  Wallet
--------------------
              $20000
     -1.00000000 BTC"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_copy_details_0_02c159(ledger_runner):
    """
    Source: copy-details.test
    Command: reg %bar
    """
    journal = """2024-10-10 foo
    expenses  ; :bar:
    assets:first   -5 USD
    assets:second  -3 USD
    assets:third  -10 EUR"""

    result = ledger_runner(
        command="reg %bar",
        journal=journal,
    )

    expected_stdout = """24-Oct-10 foo                   expenses                     10 EUR       10 EUR
                                expenses                      8 USD       10 EUR
                                                                           8 USD"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_d060256a_0_2d454c(ledger_runner):
    """
    Source: D060256A.test
    Command: budget --now=2009/11/01 --end=2009/11/30
    """
    journal = """~ Monthly
  Expenses:Food                $500.00
  Assets

2009/11/01 Sample
  Expenses:Food:Dining          $20.00
  Assets"""

    result = ledger_runner(
        command="budget --now=2009/11/01 --end=2009/11/30",
        journal=journal,
    )

    expected_stdout = """     $-20.00     $-500.00      $480.00    4%  Assets
      $20.00      $500.00     $-480.00    4%  Expenses:Food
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


def test_regress_d2829fc4_0_492f55(ledger_runner):
    """
    Source: D2829FC4.test
    Command: reg --forecast 'date<[2011]' --now=2010/06/20
    """
    journal = """~ Monthly since 2010/01/01
    Expenses:Bills:Rent                 $873.00
    Expenses:Household                  $200.00
    Income:Salary                       -$2491.60
    Assets:Bank:Checking

~ biweekly from 2010/02/23
    Expenses:Bills:Housecleaning        $85.00
    Assets:Bank:Checking"""

    result = ledger_runner(
        command="reg --forecast 'date<[2011]' --now=2010/06/20",
        journal=journal,
    )

    expected_stdout = """10-Jul-01 Forecast transaction  Expenses:Bills:Rent         $873.00      $873.00
10-Jul-01 Forecast transaction  Expenses:Household          $200.00     $1073.00
10-Jul-01 Forecast transaction  Income:Salary             $-2491.60    $-1418.60
10-Jul-01 Forecast transaction  Assets:Bank:Checking       $1418.60            0
10-Jul-04 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Jul-04 Forecast transaction  Assets:Bank:Checking        $-85.00            0
10-Aug-01 Forecast transaction  Expenses:Bills:Rent         $873.00      $873.00
10-Aug-01 Forecast transaction  Expenses:Household          $200.00     $1073.00
10-Aug-01 Forecast transaction  Income:Salary             $-2491.60    $-1418.60
10-Aug-01 Forecast transaction  Assets:Bank:Checking       $1418.60            0
10-Jul-18 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Jul-18 Forecast transaction  Assets:Bank:Checking        $-85.00            0
10-Aug-01 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Aug-01 Forecast transaction  Assets:Bank:Checking        $-85.00            0
10-Sep-01 Forecast transaction  Expenses:Bills:Rent         $873.00      $873.00
10-Sep-01 Forecast transaction  Expenses:Household          $200.00     $1073.00
10-Sep-01 Forecast transaction  Income:Salary             $-2491.60    $-1418.60
10-Sep-01 Forecast transaction  Assets:Bank:Checking       $1418.60            0
10-Aug-15 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Aug-15 Forecast transaction  Assets:Bank:Checking        $-85.00            0
10-Aug-29 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Aug-29 Forecast transaction  Assets:Bank:Checking        $-85.00            0
10-Sep-12 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Sep-12 Forecast transaction  Assets:Bank:Checking        $-85.00            0
10-Oct-01 Forecast transaction  Expenses:Bills:Rent         $873.00      $873.00
10-Oct-01 Forecast transaction  Expenses:Household          $200.00     $1073.00
10-Oct-01 Forecast transaction  Income:Salary             $-2491.60    $-1418.60
10-Oct-01 Forecast transaction  Assets:Bank:Checking       $1418.60            0
10-Sep-26 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Sep-26 Forecast transaction  Assets:Bank:Checking        $-85.00            0
10-Oct-10 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Oct-10 Forecast transaction  Assets:Bank:Checking        $-85.00            0
10-Nov-01 Forecast transaction  Expenses:Bills:Rent         $873.00      $873.00
10-Nov-01 Forecast transaction  Expenses:Household          $200.00     $1073.00
10-Nov-01 Forecast transaction  Income:Salary             $-2491.60    $-1418.60
10-Nov-01 Forecast transaction  Assets:Bank:Checking       $1418.60            0
10-Oct-24 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Oct-24 Forecast transaction  Assets:Bank:Checking        $-85.00            0
10-Nov-07 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Nov-07 Forecast transaction  Assets:Bank:Checking        $-85.00            0
10-Dec-01 Forecast transaction  Expenses:Bills:Rent         $873.00      $873.00
10-Dec-01 Forecast transaction  Expenses:Household          $200.00     $1073.00
10-Dec-01 Forecast transaction  Income:Salary             $-2491.60    $-1418.60
10-Dec-01 Forecast transaction  Assets:Bank:Checking       $1418.60            0
10-Nov-21 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Nov-21 Forecast transaction  Assets:Bank:Checking        $-85.00            0
10-Dec-05 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Dec-05 Forecast transaction  Assets:Bank:Checking        $-85.00            0
10-Dec-19 Forecast transaction  Ex:Bills:Housecleaning       $85.00       $85.00
10-Dec-19 Forecast transaction  Assets:Bank:Checking        $-85.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_d51bff74_0_33c0ee(ledger_runner):
    """
    Source: D51BFF74.test
    Command: reg
    """
    journal = """2012-03-16 KFC
    Expenses:Food                               $-20
    Assets:Cash

2012-03-16 KFC
    Expenses:Food                              $- 20
    Assets:Cash

2012-03-16 KFC
    Expenses:Food                               -$20
    Assets:Cash

2012-03-16 KFC
    Expenses:Food                              - $20
    Assets:Cash"""

    result = ledger_runner(
        command="reg",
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


def test_regress_d943ae0f_0_f0ca84(ledger_runner):
    """
    Source: D943AE0F.test
    Command: reg -V --now=2008/04/20
    """
    journal = """D 1000.00 EUR

2008/04/15 * Paid expenses back from cie.
   Expenses:Cie-Reimbursements    2000 CAD @ 1.10 EUR
   Assets:Checking

P 2008/04/20 00:00:00 CAD 1.20 EUR"""

    result = ledger_runner(
        command="reg -V --now=2008/04/20",
        journal=journal,
    )

    expected_stdout = """08-Apr-15 Paid expenses back .. Exp:Cie-Reimbursements  2200.00 EUR  2200.00 EUR
                                Assets:Checking        -2200.00 EUR            0
08-Apr-20 Commodities revalued  <Revalued>               200.00 EUR   200.00 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_d9c8eb08_0_ff9c63(ledger_runner):
    """
    Source: D9C8EB08.test
    Command: bal
    """
    journal = """; Test for: Using ! erroneously in a data file causes a segfault

! Assets:Cash

2008/01/01 January
    Expenses:Books          $10.00
    Assets:Cash

!end"""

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


def test_regress_db490507_0_c262d7(ledger_runner):
    """
    Source: DB490507.test
    Command: print --decimal-comma --columns=999
    """
    journal = """2001/11/07=2001/11/04 * Autoroutes du Sud de la France
    Dépense:Vacances:Voyage  ;          14F Tlse-Montauban, 8F Montauban-Caussade, 8F Caussade-Montauban, 14F Montauban-Tlse
    Actif:Courant:BnpCc                        -6,71 €

2008/01/20 * La Poste
    Equity
    Actif:Courant:LaPosteLivretA         10,00 €

2008/01/20 * La Poste
    Revenu:Invest:Exonéré
    Actif:Courant:LaPosteLivretA         25,24 € = 35,24 €"""

    result = ledger_runner(
        command="print --decimal-comma --columns=999",
        journal=journal,
    )

    expected_stdout = """2001/11/07=2001/11/04 * Autoroutes du Sud de la France
    Dépense:Vacances:Voyage  ;          14F Tlse-Montauban, 8F Montauban-Caussade, 8F Caussade-Montauban, 14F Montauban-Tlse
    Actif:Courant:BnpCc                      -6,71 €

2008/01/20 * La Poste
    Equity
    Actif:Courant:LaPosteLivretA             10,00 €

2008/01/20 * La Poste
    Revenu:Invest:Exonéré
    Actif:Courant:LaPosteLivretA             25,24 € = 35,24 €"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_ddb54bb8_0_ff9c63(ledger_runner):
    """
    Source: DDB54BB8.test
    Command: bal
    """
    journal = """~ Monthly
    Aufwand:Bargeld    0,30€
    Aktiva:Bank:Girokonto  -0,40€"""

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


def test_regress_de17ccf1_0_eaf032(ledger_runner):
    """
    Source: DE17CCF1.test
    Command: reg u: --uncleared
    """
    journal = """--date-format %Y-%m-%d

2014-06-30 Uncleared
    U:U       10.00 EUR
  ! U:P       10.00 EUR
  * U:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 ! Pending
    P:U       10.00 EUR
  ! P:P       10.00 EUR
  * P:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 * Cleared
    C:C       10.00 EUR
  ! C:P       10.00 EUR
  * C:P       10.00 EUR
    Equity   -30.00 EUR"""

    result = ledger_runner(
        command="reg u: --uncleared",
        journal=journal,
    )

    expected_stdout = """2014-06-30 Uncleared            U:U                       10.00 EUR    10.00 EUR
                                U:P                       10.00 EUR    20.00 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_de17ccf1_1_4921e0(ledger_runner):
    """
    Source: DE17CCF1.test
    Command: reg u: --pending
    """
    journal = """--date-format %Y-%m-%d

2014-06-30 Uncleared
    U:U       10.00 EUR
  ! U:P       10.00 EUR
  * U:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 ! Pending
    P:U       10.00 EUR
  ! P:P       10.00 EUR
  * P:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 * Cleared
    C:C       10.00 EUR
  ! C:P       10.00 EUR
  * C:P       10.00 EUR
    Equity   -30.00 EUR"""

    result = ledger_runner(
        command="reg u: --pending",
        journal=journal,
    )

    expected_stdout = """2014-06-30 Uncleared            U:P                       10.00 EUR    10.00 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_de17ccf1_2_0b0812(ledger_runner):
    """
    Source: DE17CCF1.test
    Command: reg u: --cleared
    """
    journal = """--date-format %Y-%m-%d

2014-06-30 Uncleared
    U:U       10.00 EUR
  ! U:P       10.00 EUR
  * U:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 ! Pending
    P:U       10.00 EUR
  ! P:P       10.00 EUR
  * P:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 * Cleared
    C:C       10.00 EUR
  ! C:P       10.00 EUR
  * C:P       10.00 EUR
    Equity   -30.00 EUR"""

    result = ledger_runner(
        command="reg u: --cleared",
        journal=journal,
    )

    expected_stdout = """2014-06-30 Uncleared            U:C                       10.00 EUR    10.00 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_de17ccf1_3_a5ac85(ledger_runner):
    """
    Source: DE17CCF1.test
    Command: reg p: --uncleared
    """
    journal = """--date-format %Y-%m-%d

2014-06-30 Uncleared
    U:U       10.00 EUR
  ! U:P       10.00 EUR
  * U:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 ! Pending
    P:U       10.00 EUR
  ! P:P       10.00 EUR
  * P:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 * Cleared
    C:C       10.00 EUR
  ! C:P       10.00 EUR
  * C:P       10.00 EUR
    Equity   -30.00 EUR"""

    result = ledger_runner(
        command="reg p: --uncleared",
        journal=journal,
    )

    expected_stdout = """2014-06-30 Pending              P:U                       10.00 EUR    10.00 EUR
                                P:P                       10.00 EUR    20.00 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_de17ccf1_4_4d1ff6(ledger_runner):
    """
    Source: DE17CCF1.test
    Command: reg p: --pending
    """
    journal = """--date-format %Y-%m-%d

2014-06-30 Uncleared
    U:U       10.00 EUR
  ! U:P       10.00 EUR
  * U:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 ! Pending
    P:U       10.00 EUR
  ! P:P       10.00 EUR
  * P:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 * Cleared
    C:C       10.00 EUR
  ! C:P       10.00 EUR
  * C:P       10.00 EUR
    Equity   -30.00 EUR"""

    result = ledger_runner(
        command="reg p: --pending",
        journal=journal,
    )

    expected_stdout = """2014-06-30 Pending              P:U                       10.00 EUR    10.00 EUR
                                P:P                       10.00 EUR    20.00 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_de17ccf1_5_1e6b86(ledger_runner):
    """
    Source: DE17CCF1.test
    Command: reg p: --cleared
    """
    journal = """--date-format %Y-%m-%d

2014-06-30 Uncleared
    U:U       10.00 EUR
  ! U:P       10.00 EUR
  * U:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 ! Pending
    P:U       10.00 EUR
  ! P:P       10.00 EUR
  * P:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 * Cleared
    C:C       10.00 EUR
  ! C:P       10.00 EUR
  * C:P       10.00 EUR
    Equity   -30.00 EUR"""

    result = ledger_runner(
        command="reg p: --cleared",
        journal=journal,
    )

    expected_stdout = """2014-06-30 Pending              P:C                       10.00 EUR    10.00 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_de17ccf1_6_33e303(ledger_runner):
    """
    Source: DE17CCF1.test
    Command: reg c: --uncleared
    """
    journal = """--date-format %Y-%m-%d

2014-06-30 Uncleared
    U:U       10.00 EUR
  ! U:P       10.00 EUR
  * U:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 ! Pending
    P:U       10.00 EUR
  ! P:P       10.00 EUR
  * P:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 * Cleared
    C:C       10.00 EUR
  ! C:P       10.00 EUR
  * C:P       10.00 EUR
    Equity   -30.00 EUR"""

    result = ledger_runner(
        command="reg c: --uncleared",
        journal=journal,
    )

    expected_stdout = """2014-06-30 Cleared              C:P                       10.00 EUR    10.00 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_de17ccf1_7_12eae8(ledger_runner):
    """
    Source: DE17CCF1.test
    Command: reg c: --pending
    """
    journal = """--date-format %Y-%m-%d

2014-06-30 Uncleared
    U:U       10.00 EUR
  ! U:P       10.00 EUR
  * U:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 ! Pending
    P:U       10.00 EUR
  ! P:P       10.00 EUR
  * P:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 * Cleared
    C:C       10.00 EUR
  ! C:P       10.00 EUR
  * C:P       10.00 EUR
    Equity   -30.00 EUR"""

    result = ledger_runner(
        command="reg c: --pending",
        journal=journal,
    )

    expected_stdout = """2014-06-30 Cleared              C:P                       10.00 EUR    10.00 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_de17ccf1_8_a78219(ledger_runner):
    """
    Source: DE17CCF1.test
    Command: reg c: --cleared
    """
    journal = """--date-format %Y-%m-%d

2014-06-30 Uncleared
    U:U       10.00 EUR
  ! U:P       10.00 EUR
  * U:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 ! Pending
    P:U       10.00 EUR
  ! P:P       10.00 EUR
  * P:C       10.00 EUR
    Equity   -30.00 EUR

2014-06-30 * Cleared
    C:C       10.00 EUR
  ! C:P       10.00 EUR
  * C:P       10.00 EUR
    Equity   -30.00 EUR"""

    result = ledger_runner(
        command="reg c: --cleared",
        journal=journal,
    )

    expected_stdout = """2014-06-30 Cleared              C:C                       10.00 EUR    10.00 EUR
                                C:P                       10.00 EUR    20.00 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_e2e479bc_0_f7531e(ledger_runner):
    """
    Source: E2E479BC.test
    Command: print
    """
    journal = """; Test for: ledger used to show multiple "Income:Unknown" in this
; case in the past, which it shouldn't.

2009/01/01 Sample
    Expenses:Alpha       10 A
    Expenses:Beta        10 B
    Expenses:Gamma       10 C
    Income:Unknown"""

    result = ledger_runner(
        command="print",
        journal=journal,
    )

    expected_stdout = """2009/01/01 Sample
    Expenses:Alpha                              10 A
    Expenses:Beta                               10 B
    Expenses:Gamma                              10 C
    Income:Unknown"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_e4c9a8ea_0_33c0ee(ledger_runner):
    """
    Source: E4C9A8EA.test
    Command: reg
    """
    journal = """2007/12/31 * Cost basis for: RED HAT INC RHT
  Assets:Investments:RBC-Broker:Account-RSP                    4 RHT
  Equity:Opening-Balances:Cost                           -689.87 CAD

2008/01/03=2007/12/28 * Sell -- RHT -- RED HAT INC CA TAUX DE CHANGE    .96590
  Assets:Investments:RBC-Broker:Account-RSP              -4.00 RHT @      21.14 CAD
  Expenses:Financial:Commissions                          9.95 USD @    0.96590 CAD
  Assets:Investments:RBC-Broker:Account-RSP              72.06 CAD
  Expenses:Financial:Fees"""

    result = ledger_runner(
        command="reg",
        journal=journal,
    )

    expected_stdout = """07-Dec-31 Cost basis for: RED.. As:In:RBC-:Account-RSP     4.00 RHT     4.00 RHT
                                Eq:Opening-Balanc:Cost  -689.87 CAD  -689.87 CAD
                                                                        4.00 RHT
08-Jan-03 Sell -- RHT -- RED .. As:In:RBC-:Account-RSP    -4.00 RHT  -689.87 CAD
                                Ex:Financi:Commissions     9.95 USD  -689.87 CAD
                                                                        9.95 USD
                                As:In:RBC-:Account-RSP    72.06 CAD  -617.81 CAD
                                                                        9.95 USD
                                Expense:Financial:Fees     2.89 CAD  -614.92 CAD
                                                                        9.95 USD"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_e627c594_0_b3368c(ledger_runner):
    """
    Source: E627C594.test
    Command: reg --forecast-while="d<[2010/03/01]" --now=2009/11/01
    """
    journal = """~ Monthly
  Expenses:Food                $500.00
  Assets

2009/11/01 Sample
  Expenses:Food:Dining          $20.00
  Assets"""

    result = ledger_runner(
        command="reg --forecast-while=\"d<[2010/03/01]\" --now=2009/11/01",
        journal=journal,
    )

    expected_stdout = """09-Nov-01 Sample                Expenses:Food:Dining         $20.00       $20.00
                                Assets                      $-20.00            0
09-Dec-01 Forecast transaction  Expenses:Food               $500.00      $500.00
09-Dec-01 Forecast transaction  Assets                     $-500.00            0
10-Jan-01 Forecast transaction  Expenses:Food               $500.00      $500.00
10-Jan-01 Forecast transaction  Assets                     $-500.00            0
10-Feb-01 Forecast transaction  Expenses:Food               $500.00      $500.00
10-Feb-01 Forecast transaction  Assets                     $-500.00            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_e9f130c5_0_9efec8(ledger_runner):
    """
    Source: E9F130C5.test
    Command: bal as
    """
    journal = """2008/01/01 income
    assets:bank:checking  $1
    income:salary

2008/06/01 gift
    assets:bank:checking  $1
    income:gifts

2008/06/02 save
    assets:bank:saving  $1
    assets:bank:checking

2008/06/03 * eat & shop
    expenses:food      $1
    expenses:supplies  $1
    assets:cash

2008/12/31 * pay off
    liabilities:debts  $1
    assets:bank:checking"""

    result = ledger_runner(
        command="bal as",
        journal=journal,
    )

    expected_stdout = """                 $-1  assets
                  $1    bank:saving
                 $-2    cash
--------------------
                 $-1"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_ea18d948_0_b35c83(ledger_runner):
    """
    Source: EA18D948.test
    Command: reg A -V -A
    """
    journal = """2012-01-01 * Buy AAA
    A         1 AAA @ 1.00 EUR
    B                -1.00 EUR

2012-02-01 * Buy AAA
    A         1 AAA @ 2.00 EUR
    B                -2.00 EUR"""

    result = ledger_runner(
        command="reg A -V -A",
        journal=journal,
    )

    expected_stdout = """12-Jan-01 Buy AAA               A                          1.00 EUR     1.00 EUR
12-Feb-01 Commodities revalued  <Revalued>                 1.00 EUR            0
12-Feb-01 Buy AAA               A                          2.00 EUR     2.00 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_equity_unround_0_0ab4c7(ledger_runner):
    """
    Source: equity-unround.test
    Command: equity ^Assets: --unround
    """
    journal = """commodity EUR
    note Euro
    format 1,000.00 EUR

2022/05/04 * Test 1
   Assets:Foo  1.0001 EUR
   Income

2022/05/04 * Test 2
   Assets:Bar  0.0002 EUR
   Income

2022/05/04 * Test 3
   Assets:Baz  3 EUR
   Income"""

    result = ledger_runner(
        command="equity ^Assets: --unround",
        journal=journal,
    )

    expected_stdout = """2022/05/04 Opening Balances
    Assets:Bar                            0.0002 EUR
    Assets:Baz                              3.00 EUR
    Assets:Foo                            1.0001 EUR
    Equity:Opening Balances              -4.0003 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_equity_unround_1_45cbd8(ledger_runner):
    """
    Source: equity-unround.test
    Command: reg --equity ^Assets: --unround
    """
    journal = """commodity EUR
    note Euro
    format 1,000.00 EUR

2022/05/04 * Test 1
   Assets:Foo  1.0001 EUR
   Income

2022/05/04 * Test 2
   Assets:Bar  0.0002 EUR
   Income

2022/05/04 * Test 3
   Assets:Baz  3 EUR
   Income"""

    result = ledger_runner(
        command="reg --equity ^Assets: --unround",
        journal=journal,
    )

    expected_stdout = """22-May-04 Opening Balances      Assets:Bar               0.0002 EUR   0.0002 EUR
                                Assets:Baz                 3.00 EUR   3.0002 EUR
                                Assets:Foo               1.0001 EUR   4.0003 EUR
                                Equit:Opening Balances  -4.0003 EUR            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_f06d5554_0_97c6b0(ledger_runner):
    """
    Source: F06D5554.test
    Command: reg -p "apr 2011" Expenses
    """
    journal = """2011/04/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/04/05 Pennsylvania toll booth
    Expenses:Auto:Fees                        $13.00
    Expenses:Cash

2011/04/05 iTunes
    Expenses:Music                             $1.29
    Expenses:Taxes:Sales                       $0.09
    Liabilities:MasterCard                    $-1.38

2011/04/19 iTunes
    Expenses:Computer:Software                 $4.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.34

2011/04/24 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $2.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.33

2011/04/29 iTunes
    Expenses:Computer:Movies                   $0.99
    Expenses:Taxes:Sales                       $0.07
    Liabilities:MasterCard                    $-1.06

2011/05/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/05/18 iTunes
    Expenses:Computer:Software                 $6.99
    Expenses:Taxes:Sales                       $0.49
    Liabilities:MasterCard                    $-7.48

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/27 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Taxes:Sales                       $0.42
    Liabilities:MasterCard                    $-6.39

2011/05/26 Valero
    Expenses:Auto:Gas                         $26.79
    Liabilities:MasterCard

2011/05/26 Starbucks
    Expenses:Food                              $2.20
    Expenses:Taxes:Sales                       $0.15
    Liabilities:MasterCard                    $-2.35

2011/05/26 La Mex
    Expenses:Food                             $17.70
    Expenses:Taxes:Sales                       $1.11
    Expenses:Tips                              $3.00
    Liabilities:MasterCard                   $-21.81

2011/05/27 Leaves N Beans
    Expenses:Food:Dining                      $20.98
    Expenses:Taxes:Sales                       $1.63
    Expenses:Tips                              $2.00
    Liabilities:MasterCard                   $-24.61

2011/05/27 Wal*Mart
    Expenses:Home:Supplies                     $7.97
    Expenses:Food:Grocery                      $3.25
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $1.98
    Expenses:Food:Grocery                      $3.98
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $1.58
    Expenses:Food:Grocery                      $1.88
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $1.26
    Expenses:Food:Grocery                      $2.62
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.37
    Expenses:Home:Supplies                     $2.92
    Expenses:Beauty                            $3.38
    Expenses:Beauty                            $0.97
    Expenses:Beauty                            $4.64
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $5.98
    Expenses:Home:Supplies                     $9.98
    Expenses:Bedding                           $4.00
    Expenses:Bedding                           $4.00
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Clothing                          $2.96
    Expenses:Supplies                          $0.84
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $2.32
    Expenses:Food:Grocery                      $2.00
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $3.00
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.17
    Expenses:Supplies                          $3.00
    Expenses:Bedding                          $34.88
    Expenses:Home                              $6.00
    Expenses:Home                              $6.00
    Expenses:Home:Supplies                     $3.97
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Home                              $4.00
    Expenses:Home                              $4.00
    Expenses:Home                             $10.87
    Expenses:Home                              $4.00
    Expenses:Bedding                          $65.96
    Expenses:Taxes:Sales                      $16.89
    Expenses:Taxes:Sales                       $0.65
    Liabilities:MasterCard                  $-293.83

2011/05/27 Asia Grill
    Expenses:Food:Dining                      $28.63
    Expenses:Tips                              $4.00
    Liabilities:MasterCard                   $-32.63

2011/05/28 Shell
    Expenses:Auto:Gas                         $43.41
    Liabilities:MasterCard

2011/05/28 Sears
    Expenses:Home                          $1,728.96
    Expenses:Taxes:Sales                     $136.87
    Liabilities:MasterCard                $-1,865.83

2011/05/28 Sears
    Expenses:Home                             $99.61
    Expenses:Taxes:Sales                       $8.22
    Liabilities:MasterCard                  $-107.83

2011/05/28 Buffalo Wild Wings
    Expenses:Food:Dining                      $22.98
    Expenses:Tips                              $2.35
    Expenses:Taxes:Sales                       $3.50
    Liabilities:MasterCard                   $-28.83

2011/05/28 Cold Stone Creamery
    Expenses:Food:Dining                       $5.73
    Expenses:Tips                              $0.50
    Liabilities:MasterCard                    $-6.23

2011/05/29 Hy Vee
    Expenses:Supplies                          $2.00
    Expenses:Supplies                          $7.99
    Expenses:Supplies                          $7.99
    Expenses:Food:Grocery                    $157.64
    Expenses:Taxes:Sales                       $5.74
    Liabilities:MasterCard                  $-181.36

2011/05/30 Allied movers, Fidel & Manny
    Expenses:Tips                             $97.00
    Expenses:Cash

2011/05/30 Starbucks
    Expenses:Food:Dining                       $6.90
    Expenses:Taxes:Sales                       $0.71
    Liabilities:MasterCard                    $-7.61

2011/05/31 Wal*Mart
    Expenses:Home                            $108.13
    Expenses:Taxes:Sales                       $8.65
    Liabilities:MasterCard                  $-116.78"""

    result = ledger_runner(
        command="reg -p \"apr 2011\" Expenses",
        journal=journal,
    )

    expected_stdout = """11-Apr-01 serveraxis.com        Expe:Computer:Internet       $15.00       $15.00
                                Expe:Computer:Internet        $1.10       $16.10
11-Apr-05 Pennsylvania toll b.. Expenses:Auto:Fees           $13.00       $29.10
                                Expenses:Cash               $-13.00       $16.10
11-Apr-05 iTunes                Expenses:Music                $1.29       $17.39
                                Expenses:Taxes:Sales          $0.09       $17.48
11-Apr-19 iTunes                Expe:Computer:Software        $4.99       $22.47
                                Expenses:Taxes:Sales          $0.35       $22.82
11-Apr-24 iTunes                Expenses:Movies               $1.99       $24.81
                                Expenses:Movies               $2.99       $27.80
                                Expenses:Taxes:Sales          $0.35       $28.15
11-Apr-29 iTunes                Expens:Computer:Movies        $0.99       $29.14
                                Expenses:Taxes:Sales          $0.07       $29.21"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_f06d5554_1_70a399(ledger_runner):
    """
    Source: F06D5554.test
    Command: reg -p "apr 2011" Expenses --monthly
    """
    journal = """2011/04/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/04/05 Pennsylvania toll booth
    Expenses:Auto:Fees                        $13.00
    Expenses:Cash

2011/04/05 iTunes
    Expenses:Music                             $1.29
    Expenses:Taxes:Sales                       $0.09
    Liabilities:MasterCard                    $-1.38

2011/04/19 iTunes
    Expenses:Computer:Software                 $4.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.34

2011/04/24 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $2.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.33

2011/04/29 iTunes
    Expenses:Computer:Movies                   $0.99
    Expenses:Taxes:Sales                       $0.07
    Liabilities:MasterCard                    $-1.06

2011/05/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/05/18 iTunes
    Expenses:Computer:Software                 $6.99
    Expenses:Taxes:Sales                       $0.49
    Liabilities:MasterCard                    $-7.48

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/27 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Taxes:Sales                       $0.42
    Liabilities:MasterCard                    $-6.39

2011/05/26 Valero
    Expenses:Auto:Gas                         $26.79
    Liabilities:MasterCard

2011/05/26 Starbucks
    Expenses:Food                              $2.20
    Expenses:Taxes:Sales                       $0.15
    Liabilities:MasterCard                    $-2.35

2011/05/26 La Mex
    Expenses:Food                             $17.70
    Expenses:Taxes:Sales                       $1.11
    Expenses:Tips                              $3.00
    Liabilities:MasterCard                   $-21.81

2011/05/27 Leaves N Beans
    Expenses:Food:Dining                      $20.98
    Expenses:Taxes:Sales                       $1.63
    Expenses:Tips                              $2.00
    Liabilities:MasterCard                   $-24.61

2011/05/27 Wal*Mart
    Expenses:Home:Supplies                     $7.97
    Expenses:Food:Grocery                      $3.25
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $1.98
    Expenses:Food:Grocery                      $3.98
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $1.58
    Expenses:Food:Grocery                      $1.88
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $1.26
    Expenses:Food:Grocery                      $2.62
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.37
    Expenses:Home:Supplies                     $2.92
    Expenses:Beauty                            $3.38
    Expenses:Beauty                            $0.97
    Expenses:Beauty                            $4.64
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $5.98
    Expenses:Home:Supplies                     $9.98
    Expenses:Bedding                           $4.00
    Expenses:Bedding                           $4.00
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Clothing                          $2.96
    Expenses:Supplies                          $0.84
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $2.32
    Expenses:Food:Grocery                      $2.00
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $3.00
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.17
    Expenses:Supplies                          $3.00
    Expenses:Bedding                          $34.88
    Expenses:Home                              $6.00
    Expenses:Home                              $6.00
    Expenses:Home:Supplies                     $3.97
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Home                              $4.00
    Expenses:Home                              $4.00
    Expenses:Home                             $10.87
    Expenses:Home                              $4.00
    Expenses:Bedding                          $65.96
    Expenses:Taxes:Sales                      $16.89
    Expenses:Taxes:Sales                       $0.65
    Liabilities:MasterCard                  $-293.83

2011/05/27 Asia Grill
    Expenses:Food:Dining                      $28.63
    Expenses:Tips                              $4.00
    Liabilities:MasterCard                   $-32.63

2011/05/28 Shell
    Expenses:Auto:Gas                         $43.41
    Liabilities:MasterCard

2011/05/28 Sears
    Expenses:Home                          $1,728.96
    Expenses:Taxes:Sales                     $136.87
    Liabilities:MasterCard                $-1,865.83

2011/05/28 Sears
    Expenses:Home                             $99.61
    Expenses:Taxes:Sales                       $8.22
    Liabilities:MasterCard                  $-107.83

2011/05/28 Buffalo Wild Wings
    Expenses:Food:Dining                      $22.98
    Expenses:Tips                              $2.35
    Expenses:Taxes:Sales                       $3.50
    Liabilities:MasterCard                   $-28.83

2011/05/28 Cold Stone Creamery
    Expenses:Food:Dining                       $5.73
    Expenses:Tips                              $0.50
    Liabilities:MasterCard                    $-6.23

2011/05/29 Hy Vee
    Expenses:Supplies                          $2.00
    Expenses:Supplies                          $7.99
    Expenses:Supplies                          $7.99
    Expenses:Food:Grocery                    $157.64
    Expenses:Taxes:Sales                       $5.74
    Liabilities:MasterCard                  $-181.36

2011/05/30 Allied movers, Fidel & Manny
    Expenses:Tips                             $97.00
    Expenses:Cash

2011/05/30 Starbucks
    Expenses:Food:Dining                       $6.90
    Expenses:Taxes:Sales                       $0.71
    Liabilities:MasterCard                    $-7.61

2011/05/31 Wal*Mart
    Expenses:Home                            $108.13
    Expenses:Taxes:Sales                       $8.65
    Liabilities:MasterCard                  $-116.78"""

    result = ledger_runner(
        command="reg -p \"apr 2011\" Expenses --monthly",
        journal=journal,
    )

    expected_stdout = """11-Apr-01 - 11-Apr-30           Expenses:Auto:Fees           $13.00       $13.00
                                Expenses:Cash               $-13.00            0
                                Expe:Computer:Internet       $16.10       $16.10
                                Expens:Computer:Movies        $0.99       $17.09
                                Expe:Computer:Software        $4.99       $22.08
                                Expenses:Movies               $4.98       $27.06
                                Expenses:Music                $1.29       $28.35
                                Expenses:Taxes:Sales          $0.86       $29.21"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_f06d5554_2_22375f(ledger_runner):
    """
    Source: F06D5554.test
    Command: reg -p "apr 2011" Expenses --monthly --exact
    """
    journal = """2011/04/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/04/05 Pennsylvania toll booth
    Expenses:Auto:Fees                        $13.00
    Expenses:Cash

2011/04/05 iTunes
    Expenses:Music                             $1.29
    Expenses:Taxes:Sales                       $0.09
    Liabilities:MasterCard                    $-1.38

2011/04/19 iTunes
    Expenses:Computer:Software                 $4.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.34

2011/04/24 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $2.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.33

2011/04/29 iTunes
    Expenses:Computer:Movies                   $0.99
    Expenses:Taxes:Sales                       $0.07
    Liabilities:MasterCard                    $-1.06

2011/05/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/05/18 iTunes
    Expenses:Computer:Software                 $6.99
    Expenses:Taxes:Sales                       $0.49
    Liabilities:MasterCard                    $-7.48

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/27 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Taxes:Sales                       $0.42
    Liabilities:MasterCard                    $-6.39

2011/05/26 Valero
    Expenses:Auto:Gas                         $26.79
    Liabilities:MasterCard

2011/05/26 Starbucks
    Expenses:Food                              $2.20
    Expenses:Taxes:Sales                       $0.15
    Liabilities:MasterCard                    $-2.35

2011/05/26 La Mex
    Expenses:Food                             $17.70
    Expenses:Taxes:Sales                       $1.11
    Expenses:Tips                              $3.00
    Liabilities:MasterCard                   $-21.81

2011/05/27 Leaves N Beans
    Expenses:Food:Dining                      $20.98
    Expenses:Taxes:Sales                       $1.63
    Expenses:Tips                              $2.00
    Liabilities:MasterCard                   $-24.61

2011/05/27 Wal*Mart
    Expenses:Home:Supplies                     $7.97
    Expenses:Food:Grocery                      $3.25
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $1.98
    Expenses:Food:Grocery                      $3.98
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $1.58
    Expenses:Food:Grocery                      $1.88
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $1.26
    Expenses:Food:Grocery                      $2.62
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.37
    Expenses:Home:Supplies                     $2.92
    Expenses:Beauty                            $3.38
    Expenses:Beauty                            $0.97
    Expenses:Beauty                            $4.64
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $5.98
    Expenses:Home:Supplies                     $9.98
    Expenses:Bedding                           $4.00
    Expenses:Bedding                           $4.00
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Clothing                          $2.96
    Expenses:Supplies                          $0.84
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $2.32
    Expenses:Food:Grocery                      $2.00
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $3.00
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.17
    Expenses:Supplies                          $3.00
    Expenses:Bedding                          $34.88
    Expenses:Home                              $6.00
    Expenses:Home                              $6.00
    Expenses:Home:Supplies                     $3.97
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Home                              $4.00
    Expenses:Home                              $4.00
    Expenses:Home                             $10.87
    Expenses:Home                              $4.00
    Expenses:Bedding                          $65.96
    Expenses:Taxes:Sales                      $16.89
    Expenses:Taxes:Sales                       $0.65
    Liabilities:MasterCard                  $-293.83

2011/05/27 Asia Grill
    Expenses:Food:Dining                      $28.63
    Expenses:Tips                              $4.00
    Liabilities:MasterCard                   $-32.63

2011/05/28 Shell
    Expenses:Auto:Gas                         $43.41
    Liabilities:MasterCard

2011/05/28 Sears
    Expenses:Home                          $1,728.96
    Expenses:Taxes:Sales                     $136.87
    Liabilities:MasterCard                $-1,865.83

2011/05/28 Sears
    Expenses:Home                             $99.61
    Expenses:Taxes:Sales                       $8.22
    Liabilities:MasterCard                  $-107.83

2011/05/28 Buffalo Wild Wings
    Expenses:Food:Dining                      $22.98
    Expenses:Tips                              $2.35
    Expenses:Taxes:Sales                       $3.50
    Liabilities:MasterCard                   $-28.83

2011/05/28 Cold Stone Creamery
    Expenses:Food:Dining                       $5.73
    Expenses:Tips                              $0.50
    Liabilities:MasterCard                    $-6.23

2011/05/29 Hy Vee
    Expenses:Supplies                          $2.00
    Expenses:Supplies                          $7.99
    Expenses:Supplies                          $7.99
    Expenses:Food:Grocery                    $157.64
    Expenses:Taxes:Sales                       $5.74
    Liabilities:MasterCard                  $-181.36

2011/05/30 Allied movers, Fidel & Manny
    Expenses:Tips                             $97.00
    Expenses:Cash

2011/05/30 Starbucks
    Expenses:Food:Dining                       $6.90
    Expenses:Taxes:Sales                       $0.71
    Liabilities:MasterCard                    $-7.61

2011/05/31 Wal*Mart
    Expenses:Home                            $108.13
    Expenses:Taxes:Sales                       $8.65
    Liabilities:MasterCard                  $-116.78"""

    result = ledger_runner(
        command="reg -p \"apr 2011\" Expenses --monthly --exact",
        journal=journal,
    )

    expected_stdout = """11-Apr-01 - 11-Apr-29           Expenses:Auto:Fees           $13.00       $13.00
                                Expenses:Cash               $-13.00            0
                                Expe:Computer:Internet       $16.10       $16.10
                                Expens:Computer:Movies        $0.99       $17.09
                                Expe:Computer:Software        $4.99       $22.08
                                Expenses:Movies               $4.98       $27.06
                                Expenses:Music                $1.29       $28.35
                                Expenses:Taxes:Sales          $0.86       $29.21"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_f06d5554_3_8d198f(ledger_runner):
    """
    Source: F06D5554.test
    Command: reg -p "apr 2011" Expenses --weekly
    """
    journal = """2011/04/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/04/05 Pennsylvania toll booth
    Expenses:Auto:Fees                        $13.00
    Expenses:Cash

2011/04/05 iTunes
    Expenses:Music                             $1.29
    Expenses:Taxes:Sales                       $0.09
    Liabilities:MasterCard                    $-1.38

2011/04/19 iTunes
    Expenses:Computer:Software                 $4.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.34

2011/04/24 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $2.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.33

2011/04/29 iTunes
    Expenses:Computer:Movies                   $0.99
    Expenses:Taxes:Sales                       $0.07
    Liabilities:MasterCard                    $-1.06

2011/05/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/05/18 iTunes
    Expenses:Computer:Software                 $6.99
    Expenses:Taxes:Sales                       $0.49
    Liabilities:MasterCard                    $-7.48

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/27 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Taxes:Sales                       $0.42
    Liabilities:MasterCard                    $-6.39

2011/05/26 Valero
    Expenses:Auto:Gas                         $26.79
    Liabilities:MasterCard

2011/05/26 Starbucks
    Expenses:Food                              $2.20
    Expenses:Taxes:Sales                       $0.15
    Liabilities:MasterCard                    $-2.35

2011/05/26 La Mex
    Expenses:Food                             $17.70
    Expenses:Taxes:Sales                       $1.11
    Expenses:Tips                              $3.00
    Liabilities:MasterCard                   $-21.81

2011/05/27 Leaves N Beans
    Expenses:Food:Dining                      $20.98
    Expenses:Taxes:Sales                       $1.63
    Expenses:Tips                              $2.00
    Liabilities:MasterCard                   $-24.61

2011/05/27 Wal*Mart
    Expenses:Home:Supplies                     $7.97
    Expenses:Food:Grocery                      $3.25
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $1.98
    Expenses:Food:Grocery                      $3.98
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $1.58
    Expenses:Food:Grocery                      $1.88
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $1.26
    Expenses:Food:Grocery                      $2.62
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.37
    Expenses:Home:Supplies                     $2.92
    Expenses:Beauty                            $3.38
    Expenses:Beauty                            $0.97
    Expenses:Beauty                            $4.64
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $5.98
    Expenses:Home:Supplies                     $9.98
    Expenses:Bedding                           $4.00
    Expenses:Bedding                           $4.00
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Clothing                          $2.96
    Expenses:Supplies                          $0.84
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $2.32
    Expenses:Food:Grocery                      $2.00
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $3.00
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.17
    Expenses:Supplies                          $3.00
    Expenses:Bedding                          $34.88
    Expenses:Home                              $6.00
    Expenses:Home                              $6.00
    Expenses:Home:Supplies                     $3.97
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Home                              $4.00
    Expenses:Home                              $4.00
    Expenses:Home                             $10.87
    Expenses:Home                              $4.00
    Expenses:Bedding                          $65.96
    Expenses:Taxes:Sales                      $16.89
    Expenses:Taxes:Sales                       $0.65
    Liabilities:MasterCard                  $-293.83

2011/05/27 Asia Grill
    Expenses:Food:Dining                      $28.63
    Expenses:Tips                              $4.00
    Liabilities:MasterCard                   $-32.63

2011/05/28 Shell
    Expenses:Auto:Gas                         $43.41
    Liabilities:MasterCard

2011/05/28 Sears
    Expenses:Home                          $1,728.96
    Expenses:Taxes:Sales                     $136.87
    Liabilities:MasterCard                $-1,865.83

2011/05/28 Sears
    Expenses:Home                             $99.61
    Expenses:Taxes:Sales                       $8.22
    Liabilities:MasterCard                  $-107.83

2011/05/28 Buffalo Wild Wings
    Expenses:Food:Dining                      $22.98
    Expenses:Tips                              $2.35
    Expenses:Taxes:Sales                       $3.50
    Liabilities:MasterCard                   $-28.83

2011/05/28 Cold Stone Creamery
    Expenses:Food:Dining                       $5.73
    Expenses:Tips                              $0.50
    Liabilities:MasterCard                    $-6.23

2011/05/29 Hy Vee
    Expenses:Supplies                          $2.00
    Expenses:Supplies                          $7.99
    Expenses:Supplies                          $7.99
    Expenses:Food:Grocery                    $157.64
    Expenses:Taxes:Sales                       $5.74
    Liabilities:MasterCard                  $-181.36

2011/05/30 Allied movers, Fidel & Manny
    Expenses:Tips                             $97.00
    Expenses:Cash

2011/05/30 Starbucks
    Expenses:Food:Dining                       $6.90
    Expenses:Taxes:Sales                       $0.71
    Liabilities:MasterCard                    $-7.61

2011/05/31 Wal*Mart
    Expenses:Home                            $108.13
    Expenses:Taxes:Sales                       $8.65
    Liabilities:MasterCard                  $-116.78"""

    result = ledger_runner(
        command="reg -p \"apr 2011\" Expenses --weekly",
        journal=journal,
    )

    expected_stdout = """11-Apr-01 - 11-Apr-02           Expe:Computer:Internet       $16.10       $16.10
11-Apr-03 - 11-Apr-09           Expenses:Auto:Fees           $13.00       $29.10
                                Expenses:Cash               $-13.00       $16.10
                                Expenses:Music                $1.29       $17.39
                                Expenses:Taxes:Sales          $0.09       $17.48
11-Apr-17 - 11-Apr-23           Expe:Computer:Software        $4.99       $22.47
                                Expenses:Taxes:Sales          $0.35       $22.82
11-Apr-24 - 11-Apr-30           Expens:Computer:Movies        $0.99       $23.81
                                Expenses:Movies               $4.98       $28.79
                                Expenses:Taxes:Sales          $0.42       $29.21"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_f06d5554_4_561a3a(ledger_runner):
    """
    Source: F06D5554.test
    Command: reg -p "apr 2011" Expenses --weekly --exact
    """
    journal = """2011/04/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/04/05 Pennsylvania toll booth
    Expenses:Auto:Fees                        $13.00
    Expenses:Cash

2011/04/05 iTunes
    Expenses:Music                             $1.29
    Expenses:Taxes:Sales                       $0.09
    Liabilities:MasterCard                    $-1.38

2011/04/19 iTunes
    Expenses:Computer:Software                 $4.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.34

2011/04/24 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $2.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.33

2011/04/29 iTunes
    Expenses:Computer:Movies                   $0.99
    Expenses:Taxes:Sales                       $0.07
    Liabilities:MasterCard                    $-1.06

2011/05/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/05/18 iTunes
    Expenses:Computer:Software                 $6.99
    Expenses:Taxes:Sales                       $0.49
    Liabilities:MasterCard                    $-7.48

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/27 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Taxes:Sales                       $0.42
    Liabilities:MasterCard                    $-6.39

2011/05/26 Valero
    Expenses:Auto:Gas                         $26.79
    Liabilities:MasterCard

2011/05/26 Starbucks
    Expenses:Food                              $2.20
    Expenses:Taxes:Sales                       $0.15
    Liabilities:MasterCard                    $-2.35

2011/05/26 La Mex
    Expenses:Food                             $17.70
    Expenses:Taxes:Sales                       $1.11
    Expenses:Tips                              $3.00
    Liabilities:MasterCard                   $-21.81

2011/05/27 Leaves N Beans
    Expenses:Food:Dining                      $20.98
    Expenses:Taxes:Sales                       $1.63
    Expenses:Tips                              $2.00
    Liabilities:MasterCard                   $-24.61

2011/05/27 Wal*Mart
    Expenses:Home:Supplies                     $7.97
    Expenses:Food:Grocery                      $3.25
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $1.98
    Expenses:Food:Grocery                      $3.98
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $1.58
    Expenses:Food:Grocery                      $1.88
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $1.26
    Expenses:Food:Grocery                      $2.62
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.37
    Expenses:Home:Supplies                     $2.92
    Expenses:Beauty                            $3.38
    Expenses:Beauty                            $0.97
    Expenses:Beauty                            $4.64
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $5.98
    Expenses:Home:Supplies                     $9.98
    Expenses:Bedding                           $4.00
    Expenses:Bedding                           $4.00
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Clothing                          $2.96
    Expenses:Supplies                          $0.84
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $2.32
    Expenses:Food:Grocery                      $2.00
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $3.00
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.17
    Expenses:Supplies                          $3.00
    Expenses:Bedding                          $34.88
    Expenses:Home                              $6.00
    Expenses:Home                              $6.00
    Expenses:Home:Supplies                     $3.97
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Home                              $4.00
    Expenses:Home                              $4.00
    Expenses:Home                             $10.87
    Expenses:Home                              $4.00
    Expenses:Bedding                          $65.96
    Expenses:Taxes:Sales                      $16.89
    Expenses:Taxes:Sales                       $0.65
    Liabilities:MasterCard                  $-293.83

2011/05/27 Asia Grill
    Expenses:Food:Dining                      $28.63
    Expenses:Tips                              $4.00
    Liabilities:MasterCard                   $-32.63

2011/05/28 Shell
    Expenses:Auto:Gas                         $43.41
    Liabilities:MasterCard

2011/05/28 Sears
    Expenses:Home                          $1,728.96
    Expenses:Taxes:Sales                     $136.87
    Liabilities:MasterCard                $-1,865.83

2011/05/28 Sears
    Expenses:Home                             $99.61
    Expenses:Taxes:Sales                       $8.22
    Liabilities:MasterCard                  $-107.83

2011/05/28 Buffalo Wild Wings
    Expenses:Food:Dining                      $22.98
    Expenses:Tips                              $2.35
    Expenses:Taxes:Sales                       $3.50
    Liabilities:MasterCard                   $-28.83

2011/05/28 Cold Stone Creamery
    Expenses:Food:Dining                       $5.73
    Expenses:Tips                              $0.50
    Liabilities:MasterCard                    $-6.23

2011/05/29 Hy Vee
    Expenses:Supplies                          $2.00
    Expenses:Supplies                          $7.99
    Expenses:Supplies                          $7.99
    Expenses:Food:Grocery                    $157.64
    Expenses:Taxes:Sales                       $5.74
    Liabilities:MasterCard                  $-181.36

2011/05/30 Allied movers, Fidel & Manny
    Expenses:Tips                             $97.00
    Expenses:Cash

2011/05/30 Starbucks
    Expenses:Food:Dining                       $6.90
    Expenses:Taxes:Sales                       $0.71
    Liabilities:MasterCard                    $-7.61

2011/05/31 Wal*Mart
    Expenses:Home                            $108.13
    Expenses:Taxes:Sales                       $8.65
    Liabilities:MasterCard                  $-116.78"""

    result = ledger_runner(
        command="reg -p \"apr 2011\" Expenses --weekly --exact",
        journal=journal,
    )

    expected_stdout = """11-Apr-01 - 11-Apr-01           Expe:Computer:Internet       $16.10       $16.10
11-Apr-05 - 11-Apr-05           Expenses:Auto:Fees           $13.00       $29.10
                                Expenses:Cash               $-13.00       $16.10
                                Expenses:Music                $1.29       $17.39
                                Expenses:Taxes:Sales          $0.09       $17.48
11-Apr-19 - 11-Apr-19           Expe:Computer:Software        $4.99       $22.47
                                Expenses:Taxes:Sales          $0.35       $22.82
11-Apr-24 - 11-Apr-29           Expens:Computer:Movies        $0.99       $23.81
                                Expenses:Movies               $4.98       $28.79
                                Expenses:Taxes:Sales          $0.42       $29.21"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_f06d5554_5_7f90a6(ledger_runner):
    """
    Source: F06D5554.test
    Command: reg -p "apr 2011" Expenses --weekly --empty
    """
    journal = """2011/04/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/04/05 Pennsylvania toll booth
    Expenses:Auto:Fees                        $13.00
    Expenses:Cash

2011/04/05 iTunes
    Expenses:Music                             $1.29
    Expenses:Taxes:Sales                       $0.09
    Liabilities:MasterCard                    $-1.38

2011/04/19 iTunes
    Expenses:Computer:Software                 $4.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.34

2011/04/24 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $2.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.33

2011/04/29 iTunes
    Expenses:Computer:Movies                   $0.99
    Expenses:Taxes:Sales                       $0.07
    Liabilities:MasterCard                    $-1.06

2011/05/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/05/18 iTunes
    Expenses:Computer:Software                 $6.99
    Expenses:Taxes:Sales                       $0.49
    Liabilities:MasterCard                    $-7.48

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/27 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Taxes:Sales                       $0.42
    Liabilities:MasterCard                    $-6.39

2011/05/26 Valero
    Expenses:Auto:Gas                         $26.79
    Liabilities:MasterCard

2011/05/26 Starbucks
    Expenses:Food                              $2.20
    Expenses:Taxes:Sales                       $0.15
    Liabilities:MasterCard                    $-2.35

2011/05/26 La Mex
    Expenses:Food                             $17.70
    Expenses:Taxes:Sales                       $1.11
    Expenses:Tips                              $3.00
    Liabilities:MasterCard                   $-21.81

2011/05/27 Leaves N Beans
    Expenses:Food:Dining                      $20.98
    Expenses:Taxes:Sales                       $1.63
    Expenses:Tips                              $2.00
    Liabilities:MasterCard                   $-24.61

2011/05/27 Wal*Mart
    Expenses:Home:Supplies                     $7.97
    Expenses:Food:Grocery                      $3.25
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $1.98
    Expenses:Food:Grocery                      $3.98
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $1.58
    Expenses:Food:Grocery                      $1.88
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $1.26
    Expenses:Food:Grocery                      $2.62
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.37
    Expenses:Home:Supplies                     $2.92
    Expenses:Beauty                            $3.38
    Expenses:Beauty                            $0.97
    Expenses:Beauty                            $4.64
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $5.98
    Expenses:Home:Supplies                     $9.98
    Expenses:Bedding                           $4.00
    Expenses:Bedding                           $4.00
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Clothing                          $2.96
    Expenses:Supplies                          $0.84
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $2.32
    Expenses:Food:Grocery                      $2.00
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $3.00
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.17
    Expenses:Supplies                          $3.00
    Expenses:Bedding                          $34.88
    Expenses:Home                              $6.00
    Expenses:Home                              $6.00
    Expenses:Home:Supplies                     $3.97
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Home                              $4.00
    Expenses:Home                              $4.00
    Expenses:Home                             $10.87
    Expenses:Home                              $4.00
    Expenses:Bedding                          $65.96
    Expenses:Taxes:Sales                      $16.89
    Expenses:Taxes:Sales                       $0.65
    Liabilities:MasterCard                  $-293.83

2011/05/27 Asia Grill
    Expenses:Food:Dining                      $28.63
    Expenses:Tips                              $4.00
    Liabilities:MasterCard                   $-32.63

2011/05/28 Shell
    Expenses:Auto:Gas                         $43.41
    Liabilities:MasterCard

2011/05/28 Sears
    Expenses:Home                          $1,728.96
    Expenses:Taxes:Sales                     $136.87
    Liabilities:MasterCard                $-1,865.83

2011/05/28 Sears
    Expenses:Home                             $99.61
    Expenses:Taxes:Sales                       $8.22
    Liabilities:MasterCard                  $-107.83

2011/05/28 Buffalo Wild Wings
    Expenses:Food:Dining                      $22.98
    Expenses:Tips                              $2.35
    Expenses:Taxes:Sales                       $3.50
    Liabilities:MasterCard                   $-28.83

2011/05/28 Cold Stone Creamery
    Expenses:Food:Dining                       $5.73
    Expenses:Tips                              $0.50
    Liabilities:MasterCard                    $-6.23

2011/05/29 Hy Vee
    Expenses:Supplies                          $2.00
    Expenses:Supplies                          $7.99
    Expenses:Supplies                          $7.99
    Expenses:Food:Grocery                    $157.64
    Expenses:Taxes:Sales                       $5.74
    Liabilities:MasterCard                  $-181.36

2011/05/30 Allied movers, Fidel & Manny
    Expenses:Tips                             $97.00
    Expenses:Cash

2011/05/30 Starbucks
    Expenses:Food:Dining                       $6.90
    Expenses:Taxes:Sales                       $0.71
    Liabilities:MasterCard                    $-7.61

2011/05/31 Wal*Mart
    Expenses:Home                            $108.13
    Expenses:Taxes:Sales                       $8.65
    Liabilities:MasterCard                  $-116.78"""

    result = ledger_runner(
        command="reg -p \"apr 2011\" Expenses --weekly --empty",
        journal=journal,
    )

    expected_stdout = """11-Apr-01 - 11-Apr-02           Expe:Computer:Internet       $16.10       $16.10
11-Apr-03 - 11-Apr-09           Expenses:Auto:Fees           $13.00       $29.10
                                Expenses:Cash               $-13.00       $16.10
                                Expenses:Music                $1.29       $17.39
                                Expenses:Taxes:Sales          $0.09       $17.48
11-Apr-10 - 11-Apr-16           <None>                            0       $17.48
11-Apr-17 - 11-Apr-23           Expe:Computer:Software        $4.99       $22.47
                                Expenses:Taxes:Sales          $0.35       $22.82
11-Apr-24 - 11-Apr-30           Expens:Computer:Movies        $0.99       $23.81
                                Expenses:Movies               $4.98       $28.79
                                Expenses:Taxes:Sales          $0.42       $29.21"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_f06d5554_6_c2b287(ledger_runner):
    """
    Source: F06D5554.test
    Command: reg -p "apr 2011" Expenses --weekly --empty --exact
    """
    journal = """2011/04/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/04/05 Pennsylvania toll booth
    Expenses:Auto:Fees                        $13.00
    Expenses:Cash

2011/04/05 iTunes
    Expenses:Music                             $1.29
    Expenses:Taxes:Sales                       $0.09
    Liabilities:MasterCard                    $-1.38

2011/04/19 iTunes
    Expenses:Computer:Software                 $4.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.34

2011/04/24 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $2.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.33

2011/04/29 iTunes
    Expenses:Computer:Movies                   $0.99
    Expenses:Taxes:Sales                       $0.07
    Liabilities:MasterCard                    $-1.06

2011/05/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/05/18 iTunes
    Expenses:Computer:Software                 $6.99
    Expenses:Taxes:Sales                       $0.49
    Liabilities:MasterCard                    $-7.48

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/27 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Taxes:Sales                       $0.42
    Liabilities:MasterCard                    $-6.39

2011/05/26 Valero
    Expenses:Auto:Gas                         $26.79
    Liabilities:MasterCard

2011/05/26 Starbucks
    Expenses:Food                              $2.20
    Expenses:Taxes:Sales                       $0.15
    Liabilities:MasterCard                    $-2.35

2011/05/26 La Mex
    Expenses:Food                             $17.70
    Expenses:Taxes:Sales                       $1.11
    Expenses:Tips                              $3.00
    Liabilities:MasterCard                   $-21.81

2011/05/27 Leaves N Beans
    Expenses:Food:Dining                      $20.98
    Expenses:Taxes:Sales                       $1.63
    Expenses:Tips                              $2.00
    Liabilities:MasterCard                   $-24.61

2011/05/27 Wal*Mart
    Expenses:Home:Supplies                     $7.97
    Expenses:Food:Grocery                      $3.25
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $1.98
    Expenses:Food:Grocery                      $3.98
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $1.58
    Expenses:Food:Grocery                      $1.88
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $1.26
    Expenses:Food:Grocery                      $2.62
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.37
    Expenses:Home:Supplies                     $2.92
    Expenses:Beauty                            $3.38
    Expenses:Beauty                            $0.97
    Expenses:Beauty                            $4.64
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $5.98
    Expenses:Home:Supplies                     $9.98
    Expenses:Bedding                           $4.00
    Expenses:Bedding                           $4.00
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Clothing                          $2.96
    Expenses:Supplies                          $0.84
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $2.32
    Expenses:Food:Grocery                      $2.00
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $3.00
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.17
    Expenses:Supplies                          $3.00
    Expenses:Bedding                          $34.88
    Expenses:Home                              $6.00
    Expenses:Home                              $6.00
    Expenses:Home:Supplies                     $3.97
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Home                              $4.00
    Expenses:Home                              $4.00
    Expenses:Home                             $10.87
    Expenses:Home                              $4.00
    Expenses:Bedding                          $65.96
    Expenses:Taxes:Sales                      $16.89
    Expenses:Taxes:Sales                       $0.65
    Liabilities:MasterCard                  $-293.83

2011/05/27 Asia Grill
    Expenses:Food:Dining                      $28.63
    Expenses:Tips                              $4.00
    Liabilities:MasterCard                   $-32.63

2011/05/28 Shell
    Expenses:Auto:Gas                         $43.41
    Liabilities:MasterCard

2011/05/28 Sears
    Expenses:Home                          $1,728.96
    Expenses:Taxes:Sales                     $136.87
    Liabilities:MasterCard                $-1,865.83

2011/05/28 Sears
    Expenses:Home                             $99.61
    Expenses:Taxes:Sales                       $8.22
    Liabilities:MasterCard                  $-107.83

2011/05/28 Buffalo Wild Wings
    Expenses:Food:Dining                      $22.98
    Expenses:Tips                              $2.35
    Expenses:Taxes:Sales                       $3.50
    Liabilities:MasterCard                   $-28.83

2011/05/28 Cold Stone Creamery
    Expenses:Food:Dining                       $5.73
    Expenses:Tips                              $0.50
    Liabilities:MasterCard                    $-6.23

2011/05/29 Hy Vee
    Expenses:Supplies                          $2.00
    Expenses:Supplies                          $7.99
    Expenses:Supplies                          $7.99
    Expenses:Food:Grocery                    $157.64
    Expenses:Taxes:Sales                       $5.74
    Liabilities:MasterCard                  $-181.36

2011/05/30 Allied movers, Fidel & Manny
    Expenses:Tips                             $97.00
    Expenses:Cash

2011/05/30 Starbucks
    Expenses:Food:Dining                       $6.90
    Expenses:Taxes:Sales                       $0.71
    Liabilities:MasterCard                    $-7.61

2011/05/31 Wal*Mart
    Expenses:Home                            $108.13
    Expenses:Taxes:Sales                       $8.65
    Liabilities:MasterCard                  $-116.78"""

    result = ledger_runner(
        command="reg -p \"apr 2011\" Expenses --weekly --empty --exact",
        journal=journal,
    )

    expected_stdout = """11-Apr-01 - 11-Apr-01           Expe:Computer:Internet       $16.10       $16.10
11-Apr-05 - 11-Apr-05           Expenses:Auto:Fees           $13.00       $29.10
                                Expenses:Cash               $-13.00       $16.10
                                Expenses:Music                $1.29       $17.39
                                Expenses:Taxes:Sales          $0.09       $17.48
11-Apr-16 - 11-Apr-16           <None>                            0       $17.48
11-Apr-19 - 11-Apr-19           Expe:Computer:Software        $4.99       $22.47
                                Expenses:Taxes:Sales          $0.35       $22.82
11-Apr-24 - 11-Apr-29           Expens:Computer:Movies        $0.99       $23.81
                                Expenses:Movies               $4.98       $28.79
                                Expenses:Taxes:Sales          $0.42       $29.21"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_f06d5554_7_197346(ledger_runner):
    """
    Source: F06D5554.test
    Command: reg -p "may 2011"
    """
    journal = """2011/04/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/04/05 Pennsylvania toll booth
    Expenses:Auto:Fees                        $13.00
    Expenses:Cash

2011/04/05 iTunes
    Expenses:Music                             $1.29
    Expenses:Taxes:Sales                       $0.09
    Liabilities:MasterCard                    $-1.38

2011/04/19 iTunes
    Expenses:Computer:Software                 $4.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.34

2011/04/24 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $2.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.33

2011/04/29 iTunes
    Expenses:Computer:Movies                   $0.99
    Expenses:Taxes:Sales                       $0.07
    Liabilities:MasterCard                    $-1.06

2011/05/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/05/18 iTunes
    Expenses:Computer:Software                 $6.99
    Expenses:Taxes:Sales                       $0.49
    Liabilities:MasterCard                    $-7.48

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/27 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Taxes:Sales                       $0.42
    Liabilities:MasterCard                    $-6.39

2011/05/26 Valero
    Expenses:Auto:Gas                         $26.79
    Liabilities:MasterCard

2011/05/26 Starbucks
    Expenses:Food                              $2.20
    Expenses:Taxes:Sales                       $0.15
    Liabilities:MasterCard                    $-2.35

2011/05/26 La Mex
    Expenses:Food                             $17.70
    Expenses:Taxes:Sales                       $1.11
    Expenses:Tips                              $3.00
    Liabilities:MasterCard                   $-21.81

2011/05/27 Leaves N Beans
    Expenses:Food:Dining                      $20.98
    Expenses:Taxes:Sales                       $1.63
    Expenses:Tips                              $2.00
    Liabilities:MasterCard                   $-24.61

2011/05/27 Wal*Mart
    Expenses:Home:Supplies                     $7.97
    Expenses:Food:Grocery                      $3.25
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $1.98
    Expenses:Food:Grocery                      $3.98
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $1.58
    Expenses:Food:Grocery                      $1.88
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $1.26
    Expenses:Food:Grocery                      $2.62
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.37
    Expenses:Home:Supplies                     $2.92
    Expenses:Beauty                            $3.38
    Expenses:Beauty                            $0.97
    Expenses:Beauty                            $4.64
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $5.98
    Expenses:Home:Supplies                     $9.98
    Expenses:Bedding                           $4.00
    Expenses:Bedding                           $4.00
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Clothing                          $2.96
    Expenses:Supplies                          $0.84
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $2.32
    Expenses:Food:Grocery                      $2.00
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $3.00
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.17
    Expenses:Supplies                          $3.00
    Expenses:Bedding                          $34.88
    Expenses:Home                              $6.00
    Expenses:Home                              $6.00
    Expenses:Home:Supplies                     $3.97
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Home                              $4.00
    Expenses:Home                              $4.00
    Expenses:Home                             $10.87
    Expenses:Home                              $4.00
    Expenses:Bedding                          $65.96
    Expenses:Taxes:Sales                      $16.89
    Expenses:Taxes:Sales                       $0.65
    Liabilities:MasterCard                  $-293.83

2011/05/27 Asia Grill
    Expenses:Food:Dining                      $28.63
    Expenses:Tips                              $4.00
    Liabilities:MasterCard                   $-32.63

2011/05/28 Shell
    Expenses:Auto:Gas                         $43.41
    Liabilities:MasterCard

2011/05/28 Sears
    Expenses:Home                          $1,728.96
    Expenses:Taxes:Sales                     $136.87
    Liabilities:MasterCard                $-1,865.83

2011/05/28 Sears
    Expenses:Home                             $99.61
    Expenses:Taxes:Sales                       $8.22
    Liabilities:MasterCard                  $-107.83

2011/05/28 Buffalo Wild Wings
    Expenses:Food:Dining                      $22.98
    Expenses:Tips                              $2.35
    Expenses:Taxes:Sales                       $3.50
    Liabilities:MasterCard                   $-28.83

2011/05/28 Cold Stone Creamery
    Expenses:Food:Dining                       $5.73
    Expenses:Tips                              $0.50
    Liabilities:MasterCard                    $-6.23

2011/05/29 Hy Vee
    Expenses:Supplies                          $2.00
    Expenses:Supplies                          $7.99
    Expenses:Supplies                          $7.99
    Expenses:Food:Grocery                    $157.64
    Expenses:Taxes:Sales                       $5.74
    Liabilities:MasterCard                  $-181.36

2011/05/30 Allied movers, Fidel & Manny
    Expenses:Tips                             $97.00
    Expenses:Cash

2011/05/30 Starbucks
    Expenses:Food:Dining                       $6.90
    Expenses:Taxes:Sales                       $0.71
    Liabilities:MasterCard                    $-7.61

2011/05/31 Wal*Mart
    Expenses:Home                            $108.13
    Expenses:Taxes:Sales                       $8.65
    Liabilities:MasterCard                  $-116.78"""

    result = ledger_runner(
        command="reg -p \"may 2011\"",
        journal=journal,
    )

    expected_stdout = """11-May-01 serveraxis.com        Expe:Computer:Internet       $15.00       $15.00
                                Expe:Computer:Internet        $1.10       $16.10
                                Liabilities:MasterCard      $-16.10            0
11-May-18 iTunes                Expe:Computer:Software        $6.99        $6.99
                                Expenses:Taxes:Sales          $0.49        $7.48
                                Liabilities:MasterCard       $-7.48            0
11-May-20 DynDNS.com            Expe:Computer:Internet       $15.00       $15.00
                                Liabilities:MasterCard      $-15.00            0
11-May-20 DynDNS.com            Expe:Computer:Internet       $15.00       $15.00
                                Liabilities:MasterCard      $-15.00            0
11-May-27 iTunes                Expenses:Movies               $1.99        $1.99
                                Expenses:Movies               $1.99        $3.98
                                Expenses:Movies               $1.99        $5.97
                                Expenses:Taxes:Sales          $0.42        $6.39
                                Liabilities:MasterCard       $-6.39            0
11-May-26 Valero                Expenses:Auto:Gas            $26.79       $26.79
                                Liabilities:MasterCard      $-26.79            0
11-May-26 Starbucks             Expenses:Food                 $2.20        $2.20
                                Expenses:Taxes:Sales          $0.15        $2.35
                                Liabilities:MasterCard       $-2.35            0
11-May-26 La Mex                Expenses:Food                $17.70       $17.70
                                Expenses:Taxes:Sales          $1.11       $18.81
                                Expenses:Tips                 $3.00       $21.81
                                Liabilities:MasterCard      $-21.81            0
11-May-27 Leaves N Beans        Expenses:Food:Dining         $20.98       $20.98
                                Expenses:Taxes:Sales          $1.63       $22.61
                                Expenses:Tips                 $2.00       $24.61
                                Liabilities:MasterCard      $-24.61            0
11-May-27 Wal*Mart              Expenses:Home:Supplies        $7.97        $7.97
                                Expenses:Food:Grocery         $3.25       $11.22
                                Expenses:Food:Grocery         $3.18       $14.40
                                Expenses:Food:Grocery         $3.18       $17.58
                                Expenses:Food:Grocery         $2.98       $20.56
                                Expenses:Food:Grocery         $1.98       $22.54
                                Expenses:Food:Grocery         $3.98       $26.52
                                Expenses:Food:Grocery         $3.58       $30.10
                                Expenses:Food:Grocery         $3.58       $33.68
                                Expenses:Food:Grocery         $1.58       $35.26
                                Expenses:Food:Grocery         $1.88       $37.14
                                Expenses:Food:Grocery         $2.50       $39.64
                                Expenses:Food:Grocery         $1.26       $40.90
                                Expenses:Food:Grocery         $2.62       $43.52
                                Expenses:Food:Grocery         $3.48       $47.00
                                Expenses:Home:Supplies        $1.37       $48.37
                                Expenses:Home:Supplies        $2.92       $51.29
                                Expenses:Beauty               $3.38       $54.67
                                Expenses:Beauty               $0.97       $55.64
                                Expenses:Beauty               $4.64       $60.28
                                Expenses:Beauty               $1.97       $62.25
                                Expenses:Beauty               $1.97       $64.22
                                Expenses:Beauty               $5.98       $70.20
                                Expenses:Home:Supplies        $9.98       $80.18
                                Expenses:Bedding              $4.00       $84.18
                                Expenses:Bedding              $4.00       $88.18
                                Expenses:Home:Supplies        $2.88       $91.06
                                Expenses:Home:Supplies        $2.88       $93.94
                                Expenses:Home:Supplies        $2.88       $96.82
                                Expenses:Home:Supplies        $2.88       $99.70
                                Expenses:Clothing             $2.96      $102.66
                                Expenses:Supplies             $0.84      $103.50
                                Expenses:Food:Grocery         $1.38      $104.88
                                Expenses:Food:Grocery         $1.38      $106.26
                                Expenses:Food:Grocery         $2.32      $108.58
                                Expenses:Food:Grocery         $2.00      $110.58
                                Expenses:Food:Grocery         $2.98      $113.56
                                Expenses:Food:Grocery         $3.00      $116.56
                                Expenses:Food:Grocery         $2.14      $118.70
                                Expenses:Food:Grocery         $2.14      $120.84
                                Expenses:Food:Grocery         $2.50      $123.34
                                Expenses:Food:Grocery         $2.50      $125.84
                                Expenses:Food:Grocery         $3.48      $129.32
                                Expenses:Home:Supplies        $1.17      $130.49
                                Expenses:Supplies             $3.00      $133.49
                                Expenses:Bedding             $34.88      $168.37
                                Expenses:Home                 $6.00      $174.37
                                Expenses:Home                 $6.00      $180.37
                                Expenses:Home:Supplies        $3.97      $184.34
                                Expenses:Food:Grocery         $0.78      $185.12
                                Expenses:Food:Grocery         $0.78      $185.90
                                Expenses:Food:Grocery         $0.78      $186.68
                                Expenses:Food:Grocery         $0.78      $187.46
                                Expenses:Home                 $4.00      $191.46
                                Expenses:Home                 $4.00      $195.46
                                Expenses:Home                $10.87      $206.33
                                Expenses:Home                 $4.00      $210.33
                                Expenses:Bedding             $65.96      $276.29
                                Expenses:Taxes:Sales         $16.89      $293.18
                                Expenses:Taxes:Sales          $0.65      $293.83
                                Liabilities:MasterCard     $-293.83            0
11-May-27 Asia Grill            Expenses:Food:Dining         $28.63       $28.63
                                Expenses:Tips                 $4.00       $32.63
                                Liabilities:MasterCard      $-32.63            0
11-May-28 Shell                 Expenses:Auto:Gas            $43.41       $43.41
                                Liabilities:MasterCard      $-43.41            0
11-May-28 Sears                 Expenses:Home             $1,728.96    $1,728.96
                                Expenses:Taxes:Sales        $136.87    $1,865.83
                                Liabilities:MasterCard   $-1,865.83            0
11-May-28 Sears                 Expenses:Home                $99.61       $99.61
                                Expenses:Taxes:Sales          $8.22      $107.83
                                Liabilities:MasterCard     $-107.83            0
11-May-28 Buffalo Wild Wings    Expenses:Food:Dining         $22.98       $22.98
                                Expenses:Tips                 $2.35       $25.33
                                Expenses:Taxes:Sales          $3.50       $28.83
                                Liabilities:MasterCard      $-28.83            0
11-May-28 Cold Stone Creamery   Expenses:Food:Dining          $5.73        $5.73
                                Expenses:Tips                 $0.50        $6.23
                                Liabilities:MasterCard       $-6.23            0
11-May-29 Hy Vee                Expenses:Supplies             $2.00        $2.00
                                Expenses:Supplies             $7.99        $9.99
                                Expenses:Supplies             $7.99       $17.98
                                Expenses:Food:Grocery       $157.64      $175.62
                                Expenses:Taxes:Sales          $5.74      $181.36
                                Liabilities:MasterCard     $-181.36            0
11-May-30 Allied movers, Fide.. Expenses:Tips                $97.00       $97.00
                                Expenses:Cash               $-97.00            0
11-May-30 Starbucks             Expenses:Food:Dining          $6.90        $6.90
                                Expenses:Taxes:Sales          $0.71        $7.61
                                Liabilities:MasterCard       $-7.61            0
11-May-31 Wal*Mart              Expenses:Home               $108.13      $108.13
                                Expenses:Taxes:Sales          $8.65      $116.78
                                Liabilities:MasterCard     $-116.78            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_f06d5554_8_379a83(ledger_runner):
    """
    Source: F06D5554.test
    Command: reg -p "may 2011" --monthly
    """
    journal = """2011/04/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/04/05 Pennsylvania toll booth
    Expenses:Auto:Fees                        $13.00
    Expenses:Cash

2011/04/05 iTunes
    Expenses:Music                             $1.29
    Expenses:Taxes:Sales                       $0.09
    Liabilities:MasterCard                    $-1.38

2011/04/19 iTunes
    Expenses:Computer:Software                 $4.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.34

2011/04/24 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $2.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.33

2011/04/29 iTunes
    Expenses:Computer:Movies                   $0.99
    Expenses:Taxes:Sales                       $0.07
    Liabilities:MasterCard                    $-1.06

2011/05/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/05/18 iTunes
    Expenses:Computer:Software                 $6.99
    Expenses:Taxes:Sales                       $0.49
    Liabilities:MasterCard                    $-7.48

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/27 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Taxes:Sales                       $0.42
    Liabilities:MasterCard                    $-6.39

2011/05/26 Valero
    Expenses:Auto:Gas                         $26.79
    Liabilities:MasterCard

2011/05/26 Starbucks
    Expenses:Food                              $2.20
    Expenses:Taxes:Sales                       $0.15
    Liabilities:MasterCard                    $-2.35

2011/05/26 La Mex
    Expenses:Food                             $17.70
    Expenses:Taxes:Sales                       $1.11
    Expenses:Tips                              $3.00
    Liabilities:MasterCard                   $-21.81

2011/05/27 Leaves N Beans
    Expenses:Food:Dining                      $20.98
    Expenses:Taxes:Sales                       $1.63
    Expenses:Tips                              $2.00
    Liabilities:MasterCard                   $-24.61

2011/05/27 Wal*Mart
    Expenses:Home:Supplies                     $7.97
    Expenses:Food:Grocery                      $3.25
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $1.98
    Expenses:Food:Grocery                      $3.98
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $1.58
    Expenses:Food:Grocery                      $1.88
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $1.26
    Expenses:Food:Grocery                      $2.62
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.37
    Expenses:Home:Supplies                     $2.92
    Expenses:Beauty                            $3.38
    Expenses:Beauty                            $0.97
    Expenses:Beauty                            $4.64
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $5.98
    Expenses:Home:Supplies                     $9.98
    Expenses:Bedding                           $4.00
    Expenses:Bedding                           $4.00
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Clothing                          $2.96
    Expenses:Supplies                          $0.84
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $2.32
    Expenses:Food:Grocery                      $2.00
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $3.00
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.17
    Expenses:Supplies                          $3.00
    Expenses:Bedding                          $34.88
    Expenses:Home                              $6.00
    Expenses:Home                              $6.00
    Expenses:Home:Supplies                     $3.97
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Home                              $4.00
    Expenses:Home                              $4.00
    Expenses:Home                             $10.87
    Expenses:Home                              $4.00
    Expenses:Bedding                          $65.96
    Expenses:Taxes:Sales                      $16.89
    Expenses:Taxes:Sales                       $0.65
    Liabilities:MasterCard                  $-293.83

2011/05/27 Asia Grill
    Expenses:Food:Dining                      $28.63
    Expenses:Tips                              $4.00
    Liabilities:MasterCard                   $-32.63

2011/05/28 Shell
    Expenses:Auto:Gas                         $43.41
    Liabilities:MasterCard

2011/05/28 Sears
    Expenses:Home                          $1,728.96
    Expenses:Taxes:Sales                     $136.87
    Liabilities:MasterCard                $-1,865.83

2011/05/28 Sears
    Expenses:Home                             $99.61
    Expenses:Taxes:Sales                       $8.22
    Liabilities:MasterCard                  $-107.83

2011/05/28 Buffalo Wild Wings
    Expenses:Food:Dining                      $22.98
    Expenses:Tips                              $2.35
    Expenses:Taxes:Sales                       $3.50
    Liabilities:MasterCard                   $-28.83

2011/05/28 Cold Stone Creamery
    Expenses:Food:Dining                       $5.73
    Expenses:Tips                              $0.50
    Liabilities:MasterCard                    $-6.23

2011/05/29 Hy Vee
    Expenses:Supplies                          $2.00
    Expenses:Supplies                          $7.99
    Expenses:Supplies                          $7.99
    Expenses:Food:Grocery                    $157.64
    Expenses:Taxes:Sales                       $5.74
    Liabilities:MasterCard                  $-181.36

2011/05/30 Allied movers, Fidel & Manny
    Expenses:Tips                             $97.00
    Expenses:Cash

2011/05/30 Starbucks
    Expenses:Food:Dining                       $6.90
    Expenses:Taxes:Sales                       $0.71
    Liabilities:MasterCard                    $-7.61

2011/05/31 Wal*Mart
    Expenses:Home                            $108.13
    Expenses:Taxes:Sales                       $8.65
    Liabilities:MasterCard                  $-116.78"""

    result = ledger_runner(
        command="reg -p \"may 2011\" --monthly",
        journal=journal,
    )

    expected_stdout = """11-May-01 - 11-May-31           Expenses:Auto:Gas            $70.20       $70.20
                                Expenses:Beauty              $18.91       $89.11
                                Expenses:Bedding            $108.84      $197.95
                                Expenses:Cash               $-97.00      $100.95
                                Expenses:Clothing             $2.96      $103.91
                                Expe:Computer:Internet       $46.10      $150.01
                                Expe:Computer:Software        $6.99      $157.00
                                Expenses:Food                $19.90      $176.90
                                Expenses:Food:Dining         $85.22      $262.12
                                Expenses:Food:Grocery       $225.61      $487.73
                                Expenses:Home             $1,971.57    $2,459.30
                                Expenses:Home:Supplies       $38.90    $2,498.20
                                Expenses:Movies               $5.97    $2,504.17
                                Expenses:Supplies            $21.82    $2,525.99
                                Expenses:Taxes:Sales        $185.03    $2,711.02
                                Expenses:Tips               $108.85    $2,819.87
                                Liabilities:MasterCard   $-2,819.87            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_f06d5554_9_bf8c1b(ledger_runner):
    """
    Source: F06D5554.test
    Command: reg -p "may 2011" --weekly
    """
    journal = """2011/04/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/04/05 Pennsylvania toll booth
    Expenses:Auto:Fees                        $13.00
    Expenses:Cash

2011/04/05 iTunes
    Expenses:Music                             $1.29
    Expenses:Taxes:Sales                       $0.09
    Liabilities:MasterCard                    $-1.38

2011/04/19 iTunes
    Expenses:Computer:Software                 $4.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.34

2011/04/24 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $2.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.33

2011/04/29 iTunes
    Expenses:Computer:Movies                   $0.99
    Expenses:Taxes:Sales                       $0.07
    Liabilities:MasterCard                    $-1.06

2011/05/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/05/18 iTunes
    Expenses:Computer:Software                 $6.99
    Expenses:Taxes:Sales                       $0.49
    Liabilities:MasterCard                    $-7.48

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/27 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Taxes:Sales                       $0.42
    Liabilities:MasterCard                    $-6.39

2011/05/26 Valero
    Expenses:Auto:Gas                         $26.79
    Liabilities:MasterCard

2011/05/26 Starbucks
    Expenses:Food                              $2.20
    Expenses:Taxes:Sales                       $0.15
    Liabilities:MasterCard                    $-2.35

2011/05/26 La Mex
    Expenses:Food                             $17.70
    Expenses:Taxes:Sales                       $1.11
    Expenses:Tips                              $3.00
    Liabilities:MasterCard                   $-21.81

2011/05/27 Leaves N Beans
    Expenses:Food:Dining                      $20.98
    Expenses:Taxes:Sales                       $1.63
    Expenses:Tips                              $2.00
    Liabilities:MasterCard                   $-24.61

2011/05/27 Wal*Mart
    Expenses:Home:Supplies                     $7.97
    Expenses:Food:Grocery                      $3.25
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $1.98
    Expenses:Food:Grocery                      $3.98
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $1.58
    Expenses:Food:Grocery                      $1.88
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $1.26
    Expenses:Food:Grocery                      $2.62
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.37
    Expenses:Home:Supplies                     $2.92
    Expenses:Beauty                            $3.38
    Expenses:Beauty                            $0.97
    Expenses:Beauty                            $4.64
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $5.98
    Expenses:Home:Supplies                     $9.98
    Expenses:Bedding                           $4.00
    Expenses:Bedding                           $4.00
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Clothing                          $2.96
    Expenses:Supplies                          $0.84
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $2.32
    Expenses:Food:Grocery                      $2.00
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $3.00
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.17
    Expenses:Supplies                          $3.00
    Expenses:Bedding                          $34.88
    Expenses:Home                              $6.00
    Expenses:Home                              $6.00
    Expenses:Home:Supplies                     $3.97
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Home                              $4.00
    Expenses:Home                              $4.00
    Expenses:Home                             $10.87
    Expenses:Home                              $4.00
    Expenses:Bedding                          $65.96
    Expenses:Taxes:Sales                      $16.89
    Expenses:Taxes:Sales                       $0.65
    Liabilities:MasterCard                  $-293.83

2011/05/27 Asia Grill
    Expenses:Food:Dining                      $28.63
    Expenses:Tips                              $4.00
    Liabilities:MasterCard                   $-32.63

2011/05/28 Shell
    Expenses:Auto:Gas                         $43.41
    Liabilities:MasterCard

2011/05/28 Sears
    Expenses:Home                          $1,728.96
    Expenses:Taxes:Sales                     $136.87
    Liabilities:MasterCard                $-1,865.83

2011/05/28 Sears
    Expenses:Home                             $99.61
    Expenses:Taxes:Sales                       $8.22
    Liabilities:MasterCard                  $-107.83

2011/05/28 Buffalo Wild Wings
    Expenses:Food:Dining                      $22.98
    Expenses:Tips                              $2.35
    Expenses:Taxes:Sales                       $3.50
    Liabilities:MasterCard                   $-28.83

2011/05/28 Cold Stone Creamery
    Expenses:Food:Dining                       $5.73
    Expenses:Tips                              $0.50
    Liabilities:MasterCard                    $-6.23

2011/05/29 Hy Vee
    Expenses:Supplies                          $2.00
    Expenses:Supplies                          $7.99
    Expenses:Supplies                          $7.99
    Expenses:Food:Grocery                    $157.64
    Expenses:Taxes:Sales                       $5.74
    Liabilities:MasterCard                  $-181.36

2011/05/30 Allied movers, Fidel & Manny
    Expenses:Tips                             $97.00
    Expenses:Cash

2011/05/30 Starbucks
    Expenses:Food:Dining                       $6.90
    Expenses:Taxes:Sales                       $0.71
    Liabilities:MasterCard                    $-7.61

2011/05/31 Wal*Mart
    Expenses:Home                            $108.13
    Expenses:Taxes:Sales                       $8.65
    Liabilities:MasterCard                  $-116.78"""

    result = ledger_runner(
        command="reg -p \"may 2011\" --weekly",
        journal=journal,
    )

    expected_stdout = """11-May-01 - 11-May-07           Expe:Computer:Internet       $16.10       $16.10
                                Liabilities:MasterCard      $-16.10            0
11-May-15 - 11-May-21           Expe:Computer:Internet       $30.00       $30.00
                                Expe:Computer:Software        $6.99       $36.99
                                Expenses:Taxes:Sales          $0.49       $37.48
                                Liabilities:MasterCard      $-37.48            0
11-May-22 - 11-May-28           Expenses:Auto:Gas            $70.20       $70.20
                                Expenses:Beauty              $18.91       $89.11
                                Expenses:Bedding            $108.84      $197.95
                                Expenses:Clothing             $2.96      $200.91
                                Expenses:Food                $19.90      $220.81
                                Expenses:Food:Dining         $78.32      $299.13
                                Expenses:Food:Grocery        $67.97      $367.10
                                Expenses:Home             $1,863.44    $2,230.54
                                Expenses:Home:Supplies       $38.90    $2,269.44
                                Expenses:Movies               $5.97    $2,275.41
                                Expenses:Supplies             $3.84    $2,279.25
                                Expenses:Taxes:Sales        $169.44    $2,448.69
                                Expenses:Tips                $11.85    $2,460.54
                                Liabilities:MasterCard   $-2,460.54            0
11-May-29 - 11-May-31           Expenses:Cash               $-97.00      $-97.00
                                Expenses:Food:Dining          $6.90      $-90.10
                                Expenses:Food:Grocery       $157.64       $67.54
                                Expenses:Home               $108.13      $175.67
                                Expenses:Supplies            $17.98      $193.65
                                Expenses:Taxes:Sales         $15.10      $208.75
                                Expenses:Tips                $97.00      $305.75
                                Liabilities:MasterCard     $-305.75            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_f06d5554_10_a9788c(ledger_runner):
    """
    Source: F06D5554.test
    Command: reg -p "may 2011" --weekly --exact
    """
    journal = """2011/04/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/04/05 Pennsylvania toll booth
    Expenses:Auto:Fees                        $13.00
    Expenses:Cash

2011/04/05 iTunes
    Expenses:Music                             $1.29
    Expenses:Taxes:Sales                       $0.09
    Liabilities:MasterCard                    $-1.38

2011/04/19 iTunes
    Expenses:Computer:Software                 $4.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.34

2011/04/24 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $2.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.33

2011/04/29 iTunes
    Expenses:Computer:Movies                   $0.99
    Expenses:Taxes:Sales                       $0.07
    Liabilities:MasterCard                    $-1.06

2011/05/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/05/18 iTunes
    Expenses:Computer:Software                 $6.99
    Expenses:Taxes:Sales                       $0.49
    Liabilities:MasterCard                    $-7.48

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/27 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Taxes:Sales                       $0.42
    Liabilities:MasterCard                    $-6.39

2011/05/26 Valero
    Expenses:Auto:Gas                         $26.79
    Liabilities:MasterCard

2011/05/26 Starbucks
    Expenses:Food                              $2.20
    Expenses:Taxes:Sales                       $0.15
    Liabilities:MasterCard                    $-2.35

2011/05/26 La Mex
    Expenses:Food                             $17.70
    Expenses:Taxes:Sales                       $1.11
    Expenses:Tips                              $3.00
    Liabilities:MasterCard                   $-21.81

2011/05/27 Leaves N Beans
    Expenses:Food:Dining                      $20.98
    Expenses:Taxes:Sales                       $1.63
    Expenses:Tips                              $2.00
    Liabilities:MasterCard                   $-24.61

2011/05/27 Wal*Mart
    Expenses:Home:Supplies                     $7.97
    Expenses:Food:Grocery                      $3.25
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $1.98
    Expenses:Food:Grocery                      $3.98
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $1.58
    Expenses:Food:Grocery                      $1.88
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $1.26
    Expenses:Food:Grocery                      $2.62
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.37
    Expenses:Home:Supplies                     $2.92
    Expenses:Beauty                            $3.38
    Expenses:Beauty                            $0.97
    Expenses:Beauty                            $4.64
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $5.98
    Expenses:Home:Supplies                     $9.98
    Expenses:Bedding                           $4.00
    Expenses:Bedding                           $4.00
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Clothing                          $2.96
    Expenses:Supplies                          $0.84
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $2.32
    Expenses:Food:Grocery                      $2.00
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $3.00
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.17
    Expenses:Supplies                          $3.00
    Expenses:Bedding                          $34.88
    Expenses:Home                              $6.00
    Expenses:Home                              $6.00
    Expenses:Home:Supplies                     $3.97
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Home                              $4.00
    Expenses:Home                              $4.00
    Expenses:Home                             $10.87
    Expenses:Home                              $4.00
    Expenses:Bedding                          $65.96
    Expenses:Taxes:Sales                      $16.89
    Expenses:Taxes:Sales                       $0.65
    Liabilities:MasterCard                  $-293.83

2011/05/27 Asia Grill
    Expenses:Food:Dining                      $28.63
    Expenses:Tips                              $4.00
    Liabilities:MasterCard                   $-32.63

2011/05/28 Shell
    Expenses:Auto:Gas                         $43.41
    Liabilities:MasterCard

2011/05/28 Sears
    Expenses:Home                          $1,728.96
    Expenses:Taxes:Sales                     $136.87
    Liabilities:MasterCard                $-1,865.83

2011/05/28 Sears
    Expenses:Home                             $99.61
    Expenses:Taxes:Sales                       $8.22
    Liabilities:MasterCard                  $-107.83

2011/05/28 Buffalo Wild Wings
    Expenses:Food:Dining                      $22.98
    Expenses:Tips                              $2.35
    Expenses:Taxes:Sales                       $3.50
    Liabilities:MasterCard                   $-28.83

2011/05/28 Cold Stone Creamery
    Expenses:Food:Dining                       $5.73
    Expenses:Tips                              $0.50
    Liabilities:MasterCard                    $-6.23

2011/05/29 Hy Vee
    Expenses:Supplies                          $2.00
    Expenses:Supplies                          $7.99
    Expenses:Supplies                          $7.99
    Expenses:Food:Grocery                    $157.64
    Expenses:Taxes:Sales                       $5.74
    Liabilities:MasterCard                  $-181.36

2011/05/30 Allied movers, Fidel & Manny
    Expenses:Tips                             $97.00
    Expenses:Cash

2011/05/30 Starbucks
    Expenses:Food:Dining                       $6.90
    Expenses:Taxes:Sales                       $0.71
    Liabilities:MasterCard                    $-7.61

2011/05/31 Wal*Mart
    Expenses:Home                            $108.13
    Expenses:Taxes:Sales                       $8.65
    Liabilities:MasterCard                  $-116.78"""

    result = ledger_runner(
        command="reg -p \"may 2011\" --weekly --exact",
        journal=journal,
    )

    expected_stdout = """11-May-01 - 11-May-01           Expe:Computer:Internet       $16.10       $16.10
                                Liabilities:MasterCard      $-16.10            0
11-May-18 - 11-May-20           Expe:Computer:Internet       $30.00       $30.00
                                Expe:Computer:Software        $6.99       $36.99
                                Expenses:Taxes:Sales          $0.49       $37.48
                                Liabilities:MasterCard      $-37.48            0
11-May-26 - 11-May-28           Expenses:Auto:Gas            $70.20       $70.20
                                Expenses:Beauty              $18.91       $89.11
                                Expenses:Bedding            $108.84      $197.95
                                Expenses:Clothing             $2.96      $200.91
                                Expenses:Food                $19.90      $220.81
                                Expenses:Food:Dining         $78.32      $299.13
                                Expenses:Food:Grocery        $67.97      $367.10
                                Expenses:Home             $1,863.44    $2,230.54
                                Expenses:Home:Supplies       $38.90    $2,269.44
                                Expenses:Movies               $5.97    $2,275.41
                                Expenses:Supplies             $3.84    $2,279.25
                                Expenses:Taxes:Sales        $169.44    $2,448.69
                                Expenses:Tips                $11.85    $2,460.54
                                Liabilities:MasterCard   $-2,460.54            0
11-May-29 - 11-May-31           Expenses:Cash               $-97.00      $-97.00
                                Expenses:Food:Dining          $6.90      $-90.10
                                Expenses:Food:Grocery       $157.64       $67.54
                                Expenses:Home               $108.13      $175.67
                                Expenses:Supplies            $17.98      $193.65
                                Expenses:Taxes:Sales         $15.10      $208.75
                                Expenses:Tips                $97.00      $305.75
                                Liabilities:MasterCard     $-305.75            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_f06d5554_11_a50c17(ledger_runner):
    """
    Source: F06D5554.test
    Command: reg -p "may 2011" --weekly --empty
    """
    journal = """2011/04/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/04/05 Pennsylvania toll booth
    Expenses:Auto:Fees                        $13.00
    Expenses:Cash

2011/04/05 iTunes
    Expenses:Music                             $1.29
    Expenses:Taxes:Sales                       $0.09
    Liabilities:MasterCard                    $-1.38

2011/04/19 iTunes
    Expenses:Computer:Software                 $4.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.34

2011/04/24 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $2.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.33

2011/04/29 iTunes
    Expenses:Computer:Movies                   $0.99
    Expenses:Taxes:Sales                       $0.07
    Liabilities:MasterCard                    $-1.06

2011/05/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/05/18 iTunes
    Expenses:Computer:Software                 $6.99
    Expenses:Taxes:Sales                       $0.49
    Liabilities:MasterCard                    $-7.48

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/27 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Taxes:Sales                       $0.42
    Liabilities:MasterCard                    $-6.39

2011/05/26 Valero
    Expenses:Auto:Gas                         $26.79
    Liabilities:MasterCard

2011/05/26 Starbucks
    Expenses:Food                              $2.20
    Expenses:Taxes:Sales                       $0.15
    Liabilities:MasterCard                    $-2.35

2011/05/26 La Mex
    Expenses:Food                             $17.70
    Expenses:Taxes:Sales                       $1.11
    Expenses:Tips                              $3.00
    Liabilities:MasterCard                   $-21.81

2011/05/27 Leaves N Beans
    Expenses:Food:Dining                      $20.98
    Expenses:Taxes:Sales                       $1.63
    Expenses:Tips                              $2.00
    Liabilities:MasterCard                   $-24.61

2011/05/27 Wal*Mart
    Expenses:Home:Supplies                     $7.97
    Expenses:Food:Grocery                      $3.25
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $1.98
    Expenses:Food:Grocery                      $3.98
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $1.58
    Expenses:Food:Grocery                      $1.88
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $1.26
    Expenses:Food:Grocery                      $2.62
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.37
    Expenses:Home:Supplies                     $2.92
    Expenses:Beauty                            $3.38
    Expenses:Beauty                            $0.97
    Expenses:Beauty                            $4.64
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $5.98
    Expenses:Home:Supplies                     $9.98
    Expenses:Bedding                           $4.00
    Expenses:Bedding                           $4.00
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Clothing                          $2.96
    Expenses:Supplies                          $0.84
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $2.32
    Expenses:Food:Grocery                      $2.00
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $3.00
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.17
    Expenses:Supplies                          $3.00
    Expenses:Bedding                          $34.88
    Expenses:Home                              $6.00
    Expenses:Home                              $6.00
    Expenses:Home:Supplies                     $3.97
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Home                              $4.00
    Expenses:Home                              $4.00
    Expenses:Home                             $10.87
    Expenses:Home                              $4.00
    Expenses:Bedding                          $65.96
    Expenses:Taxes:Sales                      $16.89
    Expenses:Taxes:Sales                       $0.65
    Liabilities:MasterCard                  $-293.83

2011/05/27 Asia Grill
    Expenses:Food:Dining                      $28.63
    Expenses:Tips                              $4.00
    Liabilities:MasterCard                   $-32.63

2011/05/28 Shell
    Expenses:Auto:Gas                         $43.41
    Liabilities:MasterCard

2011/05/28 Sears
    Expenses:Home                          $1,728.96
    Expenses:Taxes:Sales                     $136.87
    Liabilities:MasterCard                $-1,865.83

2011/05/28 Sears
    Expenses:Home                             $99.61
    Expenses:Taxes:Sales                       $8.22
    Liabilities:MasterCard                  $-107.83

2011/05/28 Buffalo Wild Wings
    Expenses:Food:Dining                      $22.98
    Expenses:Tips                              $2.35
    Expenses:Taxes:Sales                       $3.50
    Liabilities:MasterCard                   $-28.83

2011/05/28 Cold Stone Creamery
    Expenses:Food:Dining                       $5.73
    Expenses:Tips                              $0.50
    Liabilities:MasterCard                    $-6.23

2011/05/29 Hy Vee
    Expenses:Supplies                          $2.00
    Expenses:Supplies                          $7.99
    Expenses:Supplies                          $7.99
    Expenses:Food:Grocery                    $157.64
    Expenses:Taxes:Sales                       $5.74
    Liabilities:MasterCard                  $-181.36

2011/05/30 Allied movers, Fidel & Manny
    Expenses:Tips                             $97.00
    Expenses:Cash

2011/05/30 Starbucks
    Expenses:Food:Dining                       $6.90
    Expenses:Taxes:Sales                       $0.71
    Liabilities:MasterCard                    $-7.61

2011/05/31 Wal*Mart
    Expenses:Home                            $108.13
    Expenses:Taxes:Sales                       $8.65
    Liabilities:MasterCard                  $-116.78"""

    result = ledger_runner(
        command="reg -p \"may 2011\" --weekly --empty",
        journal=journal,
    )

    expected_stdout = """11-May-01 - 11-May-07           Expe:Computer:Internet       $16.10       $16.10
                                Liabilities:MasterCard      $-16.10            0
11-May-08 - 11-May-14           <None>                            0            0
11-May-15 - 11-May-21           Expe:Computer:Internet       $30.00       $30.00
                                Expe:Computer:Software        $6.99       $36.99
                                Expenses:Taxes:Sales          $0.49       $37.48
                                Liabilities:MasterCard      $-37.48            0
11-May-22 - 11-May-28           Expenses:Auto:Gas            $70.20       $70.20
                                Expenses:Beauty              $18.91       $89.11
                                Expenses:Bedding            $108.84      $197.95
                                Expenses:Clothing             $2.96      $200.91
                                Expenses:Food                $19.90      $220.81
                                Expenses:Food:Dining         $78.32      $299.13
                                Expenses:Food:Grocery        $67.97      $367.10
                                Expenses:Home             $1,863.44    $2,230.54
                                Expenses:Home:Supplies       $38.90    $2,269.44
                                Expenses:Movies               $5.97    $2,275.41
                                Expenses:Supplies             $3.84    $2,279.25
                                Expenses:Taxes:Sales        $169.44    $2,448.69
                                Expenses:Tips                $11.85    $2,460.54
                                Liabilities:MasterCard   $-2,460.54            0
11-May-29 - 11-May-31           Expenses:Cash               $-97.00      $-97.00
                                Expenses:Food:Dining          $6.90      $-90.10
                                Expenses:Food:Grocery       $157.64       $67.54
                                Expenses:Home               $108.13      $175.67
                                Expenses:Supplies            $17.98      $193.65
                                Expenses:Taxes:Sales         $15.10      $208.75
                                Expenses:Tips                $97.00      $305.75
                                Liabilities:MasterCard     $-305.75            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_f06d5554_12_fbed84(ledger_runner):
    """
    Source: F06D5554.test
    Command: reg -p "may 2011" --weekly --empty --exact
    """
    journal = """2011/04/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/04/05 Pennsylvania toll booth
    Expenses:Auto:Fees                        $13.00
    Expenses:Cash

2011/04/05 iTunes
    Expenses:Music                             $1.29
    Expenses:Taxes:Sales                       $0.09
    Liabilities:MasterCard                    $-1.38

2011/04/19 iTunes
    Expenses:Computer:Software                 $4.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.34

2011/04/24 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $2.99
    Expenses:Taxes:Sales                       $0.35
    Liabilities:MasterCard                    $-5.33

2011/04/29 iTunes
    Expenses:Computer:Movies                   $0.99
    Expenses:Taxes:Sales                       $0.07
    Liabilities:MasterCard                    $-1.06

2011/05/01 serveraxis.com
    Expenses:Computer:Internet                $15.00
    Expenses:Computer:Internet                 $1.10
    Liabilities:MasterCard

2011/05/18 iTunes
    Expenses:Computer:Software                 $6.99
    Expenses:Taxes:Sales                       $0.49
    Liabilities:MasterCard                    $-7.48

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/20 DynDNS.com
    Expenses:Computer:Internet                $15.00
    Liabilities:MasterCard

2011/05/27 iTunes
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Movies                            $1.99
    Expenses:Taxes:Sales                       $0.42
    Liabilities:MasterCard                    $-6.39

2011/05/26 Valero
    Expenses:Auto:Gas                         $26.79
    Liabilities:MasterCard

2011/05/26 Starbucks
    Expenses:Food                              $2.20
    Expenses:Taxes:Sales                       $0.15
    Liabilities:MasterCard                    $-2.35

2011/05/26 La Mex
    Expenses:Food                             $17.70
    Expenses:Taxes:Sales                       $1.11
    Expenses:Tips                              $3.00
    Liabilities:MasterCard                   $-21.81

2011/05/27 Leaves N Beans
    Expenses:Food:Dining                      $20.98
    Expenses:Taxes:Sales                       $1.63
    Expenses:Tips                              $2.00
    Liabilities:MasterCard                   $-24.61

2011/05/27 Wal*Mart
    Expenses:Home:Supplies                     $7.97
    Expenses:Food:Grocery                      $3.25
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $3.18
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $1.98
    Expenses:Food:Grocery                      $3.98
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $3.58
    Expenses:Food:Grocery                      $1.58
    Expenses:Food:Grocery                      $1.88
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $1.26
    Expenses:Food:Grocery                      $2.62
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.37
    Expenses:Home:Supplies                     $2.92
    Expenses:Beauty                            $3.38
    Expenses:Beauty                            $0.97
    Expenses:Beauty                            $4.64
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $1.97
    Expenses:Beauty                            $5.98
    Expenses:Home:Supplies                     $9.98
    Expenses:Bedding                           $4.00
    Expenses:Bedding                           $4.00
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Home:Supplies                     $2.88
    Expenses:Clothing                          $2.96
    Expenses:Supplies                          $0.84
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $1.38
    Expenses:Food:Grocery                      $2.32
    Expenses:Food:Grocery                      $2.00
    Expenses:Food:Grocery                      $2.98
    Expenses:Food:Grocery                      $3.00
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.14
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $2.50
    Expenses:Food:Grocery                      $3.48
    Expenses:Home:Supplies                     $1.17
    Expenses:Supplies                          $3.00
    Expenses:Bedding                          $34.88
    Expenses:Home                              $6.00
    Expenses:Home                              $6.00
    Expenses:Home:Supplies                     $3.97
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Food:Grocery                      $0.78
    Expenses:Home                              $4.00
    Expenses:Home                              $4.00
    Expenses:Home                             $10.87
    Expenses:Home                              $4.00
    Expenses:Bedding                          $65.96
    Expenses:Taxes:Sales                      $16.89
    Expenses:Taxes:Sales                       $0.65
    Liabilities:MasterCard                  $-293.83

2011/05/27 Asia Grill
    Expenses:Food:Dining                      $28.63
    Expenses:Tips                              $4.00
    Liabilities:MasterCard                   $-32.63

2011/05/28 Shell
    Expenses:Auto:Gas                         $43.41
    Liabilities:MasterCard

2011/05/28 Sears
    Expenses:Home                          $1,728.96
    Expenses:Taxes:Sales                     $136.87
    Liabilities:MasterCard                $-1,865.83

2011/05/28 Sears
    Expenses:Home                             $99.61
    Expenses:Taxes:Sales                       $8.22
    Liabilities:MasterCard                  $-107.83

2011/05/28 Buffalo Wild Wings
    Expenses:Food:Dining                      $22.98
    Expenses:Tips                              $2.35
    Expenses:Taxes:Sales                       $3.50
    Liabilities:MasterCard                   $-28.83

2011/05/28 Cold Stone Creamery
    Expenses:Food:Dining                       $5.73
    Expenses:Tips                              $0.50
    Liabilities:MasterCard                    $-6.23

2011/05/29 Hy Vee
    Expenses:Supplies                          $2.00
    Expenses:Supplies                          $7.99
    Expenses:Supplies                          $7.99
    Expenses:Food:Grocery                    $157.64
    Expenses:Taxes:Sales                       $5.74
    Liabilities:MasterCard                  $-181.36

2011/05/30 Allied movers, Fidel & Manny
    Expenses:Tips                             $97.00
    Expenses:Cash

2011/05/30 Starbucks
    Expenses:Food:Dining                       $6.90
    Expenses:Taxes:Sales                       $0.71
    Liabilities:MasterCard                    $-7.61

2011/05/31 Wal*Mart
    Expenses:Home                            $108.13
    Expenses:Taxes:Sales                       $8.65
    Liabilities:MasterCard                  $-116.78"""

    result = ledger_runner(
        command="reg -p \"may 2011\" --weekly --empty --exact",
        journal=journal,
    )

    expected_stdout = """11-May-01 - 11-May-01           Expe:Computer:Internet       $16.10       $16.10
                                Liabilities:MasterCard      $-16.10            0
11-May-14 - 11-May-14           <None>                            0            0
11-May-18 - 11-May-20           Expe:Computer:Internet       $30.00       $30.00
                                Expe:Computer:Software        $6.99       $36.99
                                Expenses:Taxes:Sales          $0.49       $37.48
                                Liabilities:MasterCard      $-37.48            0
11-May-26 - 11-May-28           Expenses:Auto:Gas            $70.20       $70.20
                                Expenses:Beauty              $18.91       $89.11
                                Expenses:Bedding            $108.84      $197.95
                                Expenses:Clothing             $2.96      $200.91
                                Expenses:Food                $19.90      $220.81
                                Expenses:Food:Dining         $78.32      $299.13
                                Expenses:Food:Grocery        $67.97      $367.10
                                Expenses:Home             $1,863.44    $2,230.54
                                Expenses:Home:Supplies       $38.90    $2,269.44
                                Expenses:Movies               $5.97    $2,275.41
                                Expenses:Supplies             $3.84    $2,279.25
                                Expenses:Taxes:Sales        $169.44    $2,448.69
                                Expenses:Tips                $11.85    $2,460.54
                                Liabilities:MasterCard   $-2,460.54            0
11-May-29 - 11-May-31           Expenses:Cash               $-97.00      $-97.00
                                Expenses:Food:Dining          $6.90      $-90.10
                                Expenses:Food:Grocery       $157.64       $67.54
                                Expenses:Home               $108.13      $175.67
                                Expenses:Supplies            $17.98      $193.65
                                Expenses:Taxes:Sales         $15.10      $208.75
                                Expenses:Tips                $97.00      $305.75
                                Liabilities:MasterCard     $-305.75            0"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_f524e251_0_e59912(ledger_runner):
    """
    Source: F524E251.test
    Command: -n reg
    """
    journal = """; Test for: ledger -f doc/sample.dat -n reg' shows $0.00 on first post

= /^Expenses:Books/
  (Liabilities:Taxes)             -0.10

~ Monthly
  Assets:Bank:Checking          $500.00
  Income:Salary

2004/05/01 * Checking balance
  Assets:Bank:Checking        $1,000.00
  Equity:Opening Balances

2004/05/01 * Investment balance
  Assets:Brokerage              50 AAPL @ $30.00
  Equity:Opening Balances

2004/05/14 * Pay day
  Assets:Bank:Checking          $500.00
  Income:Salary

2004/05/27 Book Store
  Expenses:Books                 $20.00
  Liabilities:MasterCard

2004/05/27 (100) Credit card company
  Liabilities:MasterCard         $20.00
  Assets:Bank:Checking"""

    result = ledger_runner(
        command="-n reg",
        journal=journal,
    )

    expected_stdout = """04-May-01 Investment balance    <Total>                  $-1,500.00
                                                            50 AAPL   $-1,500.00
                                                                         50 AAPL
04-May-27 Book Store            <Total>                      $-2.00   $-1,502.00
                                                                         50 AAPL"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_f559ec12_0_6b692d(ledger_runner):
    """
    Source: F559EC12.test
    Command: format "%-12(scrub(amount))"
    """
    journal = """"""

    result = ledger_runner(
        command="format \"%-12(scrub(amount))\"",
        journal=journal,
    )

    expected_stdout = """--- Context is first posting of the following transaction ---
2004/05/27 Book Store
    ; This note applies to all postings. :SecondTag:
    Expenses:Books                 20 BOOK @ $10
    ; Metadata: Some Value
    ; Typed:: $100 + $200
    ; :ExampleTag:
    ; Here follows a note describing the posting.
    Liabilities:MasterCard        $-200.00

--- Input format string ---
%-12(scrub(amount))

--- Format elements ---
Element:    EXPR  flags: 0x1  min: 12  max:  0  expr: scrub(amount)

--- Formatted string ---
"20 BOOK     \""""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_f559ec12_1_5c0794(ledger_runner):
    """
    Source: F559EC12.test
    Command: format "%12(scrub(amount))"
    """
    journal = """"""

    result = ledger_runner(
        command="format \"%12(scrub(amount))\"",
        journal=journal,
    )

    expected_stdout = """--- Context is first posting of the following transaction ---
2004/05/27 Book Store
    ; This note applies to all postings. :SecondTag:
    Expenses:Books                 20 BOOK @ $10
    ; Metadata: Some Value
    ; Typed:: $100 + $200
    ; :ExampleTag:
    ; Here follows a note describing the posting.
    Liabilities:MasterCard        $-200.00

--- Input format string ---
%12(scrub(amount))

--- Format elements ---
Element:    EXPR  flags: 0x0  min: 12  max:  0  expr: scrub(amount)

--- Formatted string ---
"     20 BOOK\""""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_fce11c8d_0_63c1da(ledger_runner):
    """
    Source: FCE11C8D.test
    Command: reg --monthly --invert exp
    """
    journal = """2012-03-17 Payee
    Expenses:Food                $20
    Assets:Cash"""

    result = ledger_runner(
        command="reg --monthly --invert exp",
        journal=journal,
    )

    expected_stdout = """12-Mar-01 - 12-Mar-31           Expenses:Food                  $-20         $-20"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_fdfba165_0_b07eb1(ledger_runner):
    """
    Source: FDFBA165.test
    Command: --decimal-comma bal
    """
    journal = """; Test for: automated transactions didn't show up in the balance report

= Income:Clients:
    (Liabilities:Taxes:VAT)  ((1,00 / 1,19) * 0,19)

2009/07/27 * Invoice
    Assets:Bank:Checking              €1.190,00
    Income:Clients:ACME_Inc"""

    result = ledger_runner(
        command="--decimal-comma bal",
        journal=journal,
    )

    expected_stdout = """           €1.190,00  Assets:Bank:Checking
          €-1.190,00  Income:Clients:ACME_Inc
            €-190,00  Liabilities:Taxes:VAT
--------------------
            €-190,00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_fdfba165_1_541c39(ledger_runner):
    """
    Source: FDFBA165.test
    Command: --decimal-comma reg
    """
    journal = """; Test for: automated transactions didn't show up in the balance report

= Income:Clients:
    (Liabilities:Taxes:VAT)  ((1,00 / 1,19) * 0,19)

2009/07/27 * Invoice
    Assets:Bank:Checking              €1.190,00
    Income:Clients:ACME_Inc"""

    result = ledger_runner(
        command="--decimal-comma reg",
        journal=journal,
    )

    expected_stdout = """09-Jul-27 Invoice               Assets:Bank:Checking      €1.190,00    €1.190,00
                                Incom:Clients:ACME_Inc   €-1.190,00            0
                                (Liabilitie:Taxes:VAT)     €-190,00     €-190,00"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_fix_missing_trans_in_last_budget_period_0_fcd8b3(ledger_runner):
    """
    Source: fix-missing-trans-in-last-budget-period.test
    Command: reg --budget -b 2014/10 -e 2015/02 --columns 80 --date-format "%Y-%m-%d" reg ^Bu
    """
    journal = """= ~ ^A
    [Balance]                                                 1
    [Budget:$account]                                         -1

~ Monthly from 2014/01 to 2014/12/31
  [Budget:A]    100.00 USD
  [Balance]

~ Monthly from 2014/01 to 2014/12/31
  [Budget:Z]    100.00 USD
  [Balance]

2014/10/01  toto0
	    [Budget:A:B]  0.01 USD
	    [Balance]

2014/11/01  toto1
   A:B      51.00 USD
   Cash

2014/11/02  toto2
   A:B      52.00 USD
   Cash

2014/11/03  toto3
   A:B      53.00 USD
   Cash

2014/11/04  toto4
   A:B      54.00 USD
   Cash

2014/12/08  toto5
   A:B      55.00 USD
   Cash

2014/12/09  toto6
   A:B      56.00 USD
   Cash

2014/12/10  toto7
   A:B      57.00 USD
   Cash

2014/12/11  toto8
   A:B      58.00 USD
   Cash

2014/12/12  toto9
   A:B      59.00 USD
   Cash

2014/12/12  toto9
   C      59.00 USD
   Cash

2015/01/12  toto10
   A:B     59.00 USD
   Cash"""

    result = ledger_runner(
        command="reg --budget -b 2014/10 -e 2015/02 --columns 80 --date-format \"%Y-%m-%d\" reg ^Bu",
        journal=journal,
    )

    expected_stdout = """2014-10-01 Budget transaction   [Budget:A]              -100.00 USD  -100.00 USD
2014-10-01 Budget transaction   [Budget:Z]              -100.00 USD  -200.00 USD
2014-10-01 toto0                [Budget:A]                 0.01 USD  -199.99 USD
2014-11-01 Budget transaction   [Budget:A]              -100.00 USD  -299.99 USD
2014-11-01 Budget transaction   [Budget:Z]              -100.00 USD  -399.99 USD
2014-11-01 toto1                [Budget:A]               -51.00 USD  -450.99 USD
2014-11-02 toto2                [Budget:A]               -52.00 USD  -502.99 USD
2014-11-03 toto3                [Budget:A]               -53.00 USD  -555.99 USD
2014-11-04 toto4                [Budget:A]               -54.00 USD  -609.99 USD
2014-12-01 Budget transaction   [Budget:A]              -100.00 USD  -709.99 USD
2014-12-01 Budget transaction   [Budget:Z]              -100.00 USD  -809.99 USD
2014-12-08 toto5                [Budget:A]               -55.00 USD  -864.99 USD
2014-12-09 toto6                [Budget:A]               -56.00 USD  -920.99 USD
2014-12-10 toto7                [Budget:A]               -57.00 USD  -977.99 USD
2014-12-11 toto8                [Budget:A]               -58.00 USD -1035.99 USD
2014-12-12 toto9                [Budget:A]               -59.00 USD -1094.99 USD
2015-01-12 toto10               [Budget:A]               -59.00 USD -1153.99 USD"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_gh2521_0_2656ba(ledger_runner):
    """
    Source: GH2521.test
    Command: -f /dev/null --strict --input-date-format '%m/%d/%Y' convert test/regress/GH2521
    """
    journal = """; Regression test for GitHub issue #2521
; CSV convert command segfaults with --strict when unknown metadata columns exist
; The issue was that journal.current_context was not set during CSV parsing,
; causing a null pointer dereference when --strict triggers metadata warnings."""

    result = ledger_runner(
        command="-f /dev/null --strict --input-date-format '%m/%d/%Y' convert test/regress/GH2521.dat",
        journal=journal,
    )

    expected_stdout = """2024/01/02 * GROCERY STORE
    ; posting_type: DEBIT
    Expenses:Unknown                          -45.67
    Equity:Unknown

2024/01/05 * COFFEE SHOP
    ; posting_type: DEBIT
    Expenses:Unknown                            -4.5
    Equity:Unknown"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_gh520_0_29c8b6(ledger_runner):
    """
    Source: GH520.test
    Command: reg --format '%(trim(""))\n'
    """
    journal = """2009-01-01 * Jan 09
    A               100.00 EUR
    B"""

    result = ledger_runner(
        command="reg --format '%(trim(\"\"))\\n'",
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


def test_regress_gh520_1_617f44(ledger_runner):
    """
    Source: GH520.test
    Command: reg --format '%(trim("a"))\n'
    """
    journal = """2009-01-01 * Jan 09
    A               100.00 EUR
    B"""

    result = ledger_runner(
        command="reg --format '%(trim(\"a\"))\\n'",
        journal=journal,
    )

    expected_stdout = """a
a"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_gh520_2_98fb7a(ledger_runner):
    """
    Source: GH520.test
    Command: reg --format '%(trim(" a"))\n'
    """
    journal = """2009-01-01 * Jan 09
    A               100.00 EUR
    B"""

    result = ledger_runner(
        command="reg --format '%(trim(\" a\"))\\n'",
        journal=journal,
    )

    expected_stdout = """a
a"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_gh520_3_c1adf0(ledger_runner):
    """
    Source: GH520.test
    Command: reg --format '%(trim("a "))\n'
    """
    journal = """2009-01-01 * Jan 09
    A               100.00 EUR
    B"""

    result = ledger_runner(
        command="reg --format '%(trim(\"a \"))\\n'",
        journal=journal,
    )

    expected_stdout = """a
a"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_gh520_4_e1aec2(ledger_runner):
    """
    Source: GH520.test
    Command: reg --format '%(trim(" a "))\n'
    """
    journal = """2009-01-01 * Jan 09
    A               100.00 EUR
    B"""

    result = ledger_runner(
        command="reg --format '%(trim(\" a \"))\\n'",
        journal=journal,
    )

    expected_stdout = """a
a"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_gh520_5_78dbff(ledger_runner):
    """
    Source: GH520.test
    Command: reg --format '%(trim(" aa "))\n'
    """
    journal = """2009-01-01 * Jan 09
    A               100.00 EUR
    B"""

    result = ledger_runner(
        command="reg --format '%(trim(\" aa \"))\\n'",
        journal=journal,
    )

    expected_stdout = """aa
aa"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_issue2220_0_3c0338(ledger_runner):
    """
    Source: issue2220.test
    Command: reg --monthly --related ^Assets:Checking
    """
    journal = """bucket Liabilities:CreditCard

2023/01/01 * Payment
    Assets:Checking     $-34.86"""

    result = ledger_runner(
        command="reg --monthly --related ^Assets:Checking",
        journal=journal,
    )

    expected_stdout = """23-Jan-01 - 23-Jan-31           Liabilities:CreditCard       $34.86       $34.86"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_market_group_by_0_a32d0d(ledger_runner):
    """
    Source: market-group-by.test
    Command: reg -V --group-by commodity
    """
    journal = """D 1000.00 EUR

2008/04/15 * Paid expenses back from cie.
   Expenses:Cie-Reimbursements    2000 CAD @ 1.10 EUR
   Assets:Checking

2008/04/15 * Paid expenses back from cie.
   Expenses:Cie-Reimbursements    2000 USD @ 1.10 EUR
   Assets:Checking

P 2008/04/20 00:00:00 CAD 1.20 EUR
P 2008/04/20 00:00:00 USD 1.20 EUR"""

    result = ledger_runner(
        command="reg -V --group-by commodity",
        journal=journal,
    )

    expected_stdout = """CAD
08-Apr-15 Paid expenses back .. Exp:Cie-Reimbursements  2200.00 EUR  2200.00 EUR
08-Apr-20 Commodities revalued  <Revalued>               200.00 EUR  2400.00 EUR

EUR
08-Apr-15 Paid expenses back .. Assets:Checking        -2200.00 EUR -2200.00 EUR
08-Apr-15 Paid expenses back .. Assets:Checking        -2200.00 EUR -4400.00 EUR

USD
08-Apr-15 Paid expenses back .. Exp:Cie-Reimbursements  2200.00 EUR  2200.00 EUR
08-Apr-20 Commodities revalued  <Revalued>               200.00 EUR  2400.00 EUR"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_post_any_expr_0_955fde(ledger_runner):
    """
    Source: post_any_expr.test
    Command: bal expr "false"
    """
    journal = """2023/01/01 * Payment
    Expenses:Books                $200.00
    Liabilities:MasterCard
2023/01/01 * Payment
    Expenses:Books                $100.00
    Liabilities:Visa"""

    result = ledger_runner(
        command="bal expr \"false\"",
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


def test_regress_post_any_expr_1_e9f167(ledger_runner):
    """
    Source: post_any_expr.test
    Command: bal expr "true"
    """
    journal = """2023/01/01 * Payment
    Expenses:Books                $200.00
    Liabilities:MasterCard
2023/01/01 * Payment
    Expenses:Books                $100.00
    Liabilities:Visa"""

    result = ledger_runner(
        command="bal expr \"true\"",
        journal=journal,
    )

    expected_stdout = """             $300.00  Expenses:Books
            $-300.00  Liabilities
            $-200.00    MasterCard
            $-100.00    Visa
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


def test_regress_post_any_expr_2_8e0720(ledger_runner):
    """
    Source: post_any_expr.test
    Command: bal expr "post.any(account =~ /MasterCard/)"
    """
    journal = """2023/01/01 * Payment
    Expenses:Books                $200.00
    Liabilities:MasterCard
2023/01/01 * Payment
    Expenses:Books                $100.00
    Liabilities:Visa"""

    result = ledger_runner(
        command="bal expr \"post.any(account =~ /MasterCard/)\"",
        journal=journal,
    )

    expected_stdout = """             $200.00  Expenses:Books
            $-200.00  Liabilities:MasterCard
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


def test_regress_post_any_expr_3_3b36f8(ledger_runner):
    """
    Source: post_any_expr.test
    Command: bal expr "post.all(account =~ /MasterCard/)"
    """
    journal = """2023/01/01 * Payment
    Expenses:Books                $200.00
    Liabilities:MasterCard
2023/01/01 * Payment
    Expenses:Books                $100.00
    Liabilities:Visa"""

    result = ledger_runner(
        command="bal expr \"post.all(account =~ /MasterCard/)\"",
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


def test_regress_post_any_expr_4_8e0720(ledger_runner):
    """
    Source: post_any_expr.test
    Command: bal expr "post.any(account =~ /MasterCard/)"
    """
    journal = """2023/01/01 * Payment
    Expenses:Books                $200.00
    Liabilities:MasterCard
2023/01/01 * Payment
    Expenses:Books                $100.00
    Liabilities:Visa"""

    result = ledger_runner(
        command="bal expr \"post.any(account =~ /MasterCard/)\"",
        journal=journal,
    )

    expected_stdout = """             $200.00  Expenses:Books
            $-200.00  Liabilities:MasterCard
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


def test_regress_post_any_expr_5_11c402(ledger_runner):
    """
    Source: post_any_expr.test
    Command: bal expr "post.all(account !~ /MasterCard/)"
    """
    journal = """2023/01/01 * Payment
    Expenses:Books                $200.00
    Liabilities:MasterCard
2023/01/01 * Payment
    Expenses:Books                $100.00
    Liabilities:Visa"""

    result = ledger_runner(
        command="bal expr \"post.all(account !~ /MasterCard/)\"",
        journal=journal,
    )

    expected_stdout = """             $100.00  Expenses:Books
            $-100.00  Liabilities:Visa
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


def test_regress_post_any_expr_6_90d1e6(ledger_runner):
    """
    Source: post_any_expr.test
    Command: bal expr "post.all(account =~ /MasterCard/, true)"
    """
    journal = """2023/01/01 * Payment
    Expenses:Books                $200.00
    Liabilities:MasterCard
2023/01/01 * Payment
    Expenses:Books                $100.00
    Liabilities:Visa"""

    result = ledger_runner(
        command="bal expr \"post.all(account =~ /MasterCard/, true)\"",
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


def test_regress_post_any_expr_7_c393c4(ledger_runner):
    """
    Source: post_any_expr.test
    Command: bal expr "post.any(account =~ /MasterCard/, true)"
    """
    journal = """2023/01/01 * Payment
    Expenses:Books                $200.00
    Liabilities:MasterCard
2023/01/01 * Payment
    Expenses:Books                $100.00
    Liabilities:Visa"""

    result = ledger_runner(
        command="bal expr \"post.any(account =~ /MasterCard/, true)\"",
        journal=journal,
    )

    expected_stdout = """             $200.00  Expenses:Books
            $-200.00  Liabilities:MasterCard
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


def test_regress_post_any_expr_8_9e57ed(ledger_runner):
    """
    Source: post_any_expr.test
    Command: bal expr "post.all(account =~ /MasterCard/, false)"
    """
    journal = """2023/01/01 * Payment
    Expenses:Books                $200.00
    Liabilities:MasterCard
2023/01/01 * Payment
    Expenses:Books                $100.00
    Liabilities:Visa"""

    result = ledger_runner(
        command="bal expr \"post.all(account =~ /MasterCard/, false)\"",
        journal=journal,
    )

    expected_stdout = """             $200.00  Expenses:Books"""
    expected_exit_code = 0

    assert result.returncode == expected_exit_code, \
        f"Exit code mismatch: got {result.returncode}, expected {expected_exit_code}\nstderr: {result.stderr}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\n')
    expected_lines = expected_stdout.strip().split('\n')

    assert actual_lines == expected_lines, \
        f"Output mismatch:\nExpected:\n{expected_stdout}\nGot:\n{result.stdout}"


def test_regress_total_1_0_ff9c63(ledger_runner):
    """
    Source: total-1.test
    Command: bal
    """
    journal = """; Test that calling total does not affect future calls to that function via a
; stale cache entry for the totalled account, because of a change to that same
; account

2017-10-01 * Opening Balance
    Assets:Current Account                  $1000.00
    Equity:Opening Balances

2017-10-02 * Savings
    Assets:Savings                           $100.00
    Assets:Current Account

assert account("Assets:Current Account").total == $900.00

2017-10-03 * Savings
    Assets:Savings                           $100.00
    Assets:Current Account

assert account("Assets:Current Account").total == $800.00"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """            $1000.00  Assets
             $800.00    Current Account
             $200.00    Savings
           $-1000.00  Equity:Opening Balances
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


def test_regress_total_2_0_ff9c63(ledger_runner):
    """
    Source: total-2.test
    Command: bal
    """
    journal = """; Test that calling total does not affect future calls to that function via a
; stale cache entry for the totalled account, because of a change to an
; descendant (Assets:Current:Unallocated) of that account (Assets:Current)

2017-10-01 * Opening entry
    Assets:Current:Unallocated              $2000.00
    Equity:Opening Balances

2017-10-02 * Initial savings
    Assets:Current:Savings                  $1000.00
    Assets:Current:Unallocated

assert account("Assets:Current").total == $2000.00

2017-10-03 * Balance
    Assets:Current:Unallocated                 $1.00
    Equity:Adjustments

assert account("Assets:Current").total == $2001.00"""

    result = ledger_runner(
        command="bal",
        journal=journal,
    )

    expected_stdout = """            $2001.00  Assets:Current
            $1000.00    Savings
            $1001.00    Unallocated
           $-2001.00  Equity
              $-1.00    Adjustments
           $-2000.00    Opening Balances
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



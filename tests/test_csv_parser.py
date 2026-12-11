from exercises.csv_parser import validate

def test_valid_rows_are_parsed():
    valid_rows, rejected_rows = validate("tests/fixtures/sample_transactions.csv")
    assert len(valid_rows) == 4
    assert valid_rows[0]["amount"] == 25.5



def test_bad_amount_is_rejected():
    valid_rows, rejected_rows=validate("tests/fixtures/sample_transactions.csv")
    assert len(rejected_rows)==1
    assert rejected_rows[0]["field"] == "amount"
    assert rejected_rows[0]["value"]=="abc"
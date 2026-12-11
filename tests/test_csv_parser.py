from exercises.csv_parser import validate

def test_valid_rows_are_parsed():
    valid_rows, rejected_rows = validate("tests/fixtures/sample_transactions.csv")
    assert len(valid_rows) == 4
    assert valid_rows[0]["amount"] == 25.5
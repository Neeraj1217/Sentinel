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



def test_bad_is_fraud_is_rejected():
    valid_rows, rejected_rows = validate("tests/fixtures/bad_is_fraud.csv")
    assert len(valid_rows) == 1
    assert len(rejected_rows) == 1
    assert rejected_rows[0]["row_number"] == 3
    assert rejected_rows[0]["field"] == "is_fraud"
    assert rejected_rows[0]["value"] == "maybe"
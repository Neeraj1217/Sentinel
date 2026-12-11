import csv
def validate(file_path:str)->tuple[list[dict], list[dict]]:
    """Reads a CSV file from file_path, validates each row, and returns a pair of lists: (valid_rows, rejected_rows), where each item is a dictionary. Bad rows are skipped and recorded with a rejection reason."""
    valid_rows=[]
    rejected_rows=[]
    with open(file_path,newline="") as f:
        reader=csv.DictReader(f)
        for line_num, row in enumerate(reader, start=2):
            try:
                transaction_id=int(row["transaction_id"])
                amount=float(row["amount"])
                is_fraud=int(row["is_fraud"])

                cleaned_row={
                    "transaction_id":transaction_id,
                    "amount":amount,
                    "card_id":row["card_id"],
                    "is_fraud":is_fraud,
                }
                valid_rows.append(cleaned_row)
            except(ValueError) as e:
                rejected_rows.append({
                    "row_number":line_num,
                    "reason":str(e),
                    "raw":row,
                })
    return valid_rows, rejected_rows
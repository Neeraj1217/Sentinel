import csv
def validate(file_path:str)->tuple[list[dict], list[dict]]:
    """Reads a CSV file from file_path, validates each row, and returns a pair of lists: (valid_rows, rejected_rows), where each item is a dictionary. Bad rows are skipped and recorded with a rejection reason."""
    valid_rows=[]
    rejected_rows=[]
    with open(file_path,newline="") as f:
        reader=csv.DictReader(f)
        for line_num, row in enumerate(reader, start=2):
            converters=[("transaction_id", int),("amount", float),("is_fraud", int)]
            cleaned_row={}
            for field, convert in converters:
                try:
                    cleaned_row[field]=convert(row[field])
                except ValueError as e:
                    rejected_rows.append({"row_number":line_num,"field":field,"value":row[field],"reason":str(e), "raw":row})
                    break
            else:
                cleaned_row["card_id"]=row["card_id"]
                valid_rows.append(cleaned_row)
    return valid_rows, rejected_rows
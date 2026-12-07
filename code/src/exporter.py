import json
import pandas as pd

def cases_to_dataframe(cases):
    return pd.DataFrame([c.to_dict() if hasattr(c, "to_dict") else c for c in cases])

def to_csv_bytes(cases):
    return cases_to_dataframe(cases).to_csv(index=False).encode("utf-8")

def to_json_bytes(cases):
    records = [c.to_dict() if hasattr(c, "to_dict") else c for c in cases]
    return json.dumps(records, indent=2).encode("utf-8")

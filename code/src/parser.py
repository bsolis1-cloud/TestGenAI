"""Parse a JSON array of structured test cases returned by a model."""
import json
from .models import TestCase
from .validator import validate_cases

def parse_llm_response(raw):
    data=json.loads(raw)
    if isinstance(data,dict): data=data.get("test_cases")
    if not isinstance(data,list): raise ValueError("Response must be a JSON array or object with test_cases")
    cases=[]
    for row in data:
        if not isinstance(row,dict): raise ValueError("Each test case must be an object")
        cases.append(TestCase(**row))
    errors=validate_cases(cases)
    if errors: raise ValueError("Invalid generated cases: "+"; ".join(errors))
    return cases

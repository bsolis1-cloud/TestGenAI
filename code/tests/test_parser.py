import json
import pytest
from src.generator import generate_demo_cases
from src.parser import parse_llm_response
from src.exporter import to_json_bytes,to_csv_bytes

def test_parse_roundtrip():
    cases=generate_demo_cases("AUTH-01","password reset","link expires",["Positive","Negative"],2)
    parsed=parse_llm_response(to_json_bytes(cases).decode())
    assert len(parsed)==2

def test_malformed_json():
    with pytest.raises(json.JSONDecodeError): parse_llm_response("not-json")

def test_invalid_schema():
    with pytest.raises((TypeError,ValueError)): parse_llm_response('[{"test_id":"T"}]')

def test_csv_export():
    cases=generate_demo_cases("AUTH-01","password reset","link expires",["Positive"],1)
    assert b"test_id" in to_csv_bytes(cases)

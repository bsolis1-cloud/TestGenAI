from src.generator import generate_demo_cases
from src.validator import validate_cases

def test_demo_cases_pass_schema():
    cases = generate_demo_cases(
        "AUTH-01",
        "As a registered user, I want to reset a forgotten password.",
        "The link expires after 30 minutes and cannot be reused.",
        ["Positive","Negative","Boundary","Edge"],
        4,
    )
    assert validate_cases(cases) == []
    assert len(cases) == 4
    assert {c.type for c in cases} == {"Positive","Negative","Boundary","Edge"}

from src.generator import generate_demo_cases
from src.evaluation import structural_metrics

def test_structural_metrics():
    cases=generate_demo_cases("AUTH-01","password reset","link expires after 30 minutes",["Positive","Negative","Boundary","Edge"],4)
    m=structural_metrics(cases)
    assert m["total_cases"]==4
    assert m["structural_validity_rate"]==1.0
    assert len(m["scenario_counts"])==4

def test_empty_metrics():
    assert structural_metrics([])["structural_validity_rate"]==0.0

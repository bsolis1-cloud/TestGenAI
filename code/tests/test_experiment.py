import json
from pathlib import Path
from src.experiment import run_local_experiment, summarize
from src.traceability import criterion_coverage

def test_experiment_counts():
    dataset=json.loads((Path(__file__).resolve().parents[2]/'data/requirements_draft_30.json').read_text())
    records=run_local_experiment(dataset,repeats=3,case_count=4)
    s=summarize(records)
    assert s['requirements']==30
    assert s['runs']==90
    assert s['generated_cases']==360
    assert s['schema_errors']==0
    assert s['scenario_counts']=={'Positive':90,'Negative':90,'Boundary':90,'Edge':90}

def test_criterion_coverage_requires_manual_mapping():
    req={'acceptance_criteria':['A','B','C']}
    assert criterion_coverage(req,{1:['TC-01'],3:['TC-03']})['coverage_rate']==2/3
    assert criterion_coverage(req,{})['coverage_rate']==0

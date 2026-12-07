"""Reproducible local-provider experiments; NOT an LLM benchmark."""
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
from .generator import generate_demo_cases
from .evaluation import structural_metrics

def run_local_experiment(requirements, repeats=3, case_count=4):
    records=[]
    for requirement in requirements:
        for run_index in range(1,repeats+1):
            cases=generate_demo_cases(requirement["requirement_id"],requirement["user_story"],"\n".join(requirement["acceptance_criteria"]),["Positive","Negative","Boundary","Edge"],case_count)
            metrics=structural_metrics(cases)
            records.append({"requirement_id":requirement["requirement_id"],"domain":requirement["domain"],"run_index":run_index,"provider":"local_demo","prompt_version":"v1","case_count":metrics["total_cases"],"schema_error_count":metrics["schema_error_count"],"structural_validity_rate":metrics["structural_validity_rate"],"scenario_counts":metrics["scenario_counts"],"cases":[c.to_dict() for c in cases]})
    return records

def summarize(records):
    n=len(records)
    return {"provider":"local_demo","runs":n,"requirements":len({r["requirement_id"] for r in records}),"generated_cases":sum(r["case_count"] for r in records),"schema_errors":sum(r["schema_error_count"] for r in records),"structural_validity_rate":(sum(r["structural_validity_rate"]*r["case_count"] for r in records)/sum(r["case_count"] for r in records)) if records else 0,"scenario_counts":dict(Counter({t:sum(r["scenario_counts"].get(t,0) for r in records) for t in ["Positive","Negative","Boundary","Edge"]}))}

def save_experiment(records, destination):
    dest=Path(destination);dest.mkdir(parents=True,exist_ok=True)
    (dest/'local_demo_runs.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
    summary=summarize(records)
    (dest/'local_demo_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    return summary

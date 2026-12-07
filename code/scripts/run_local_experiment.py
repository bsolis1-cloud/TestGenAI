from pathlib import Path
import json
from src.experiment import run_local_experiment, save_experiment
root=Path(__file__).resolve().parents[2]
requirements=json.loads((root/'data/requirements_draft_30.json').read_text(encoding='utf-8'))
records=run_local_experiment(requirements,repeats=3,case_count=4)
summary=save_experiment(records,root/'results')
print(json.dumps(summary,indent=2))

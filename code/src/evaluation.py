from collections import Counter
from .validator import validate_cases

def structural_metrics(cases):
    rows=[c.to_dict() if hasattr(c, 'to_dict') else c for c in cases]
    fields=('test_id','requirement_id','objective','type','preconditions','test_data','steps','expected_result','priority')
    valid=[r for r in rows if all(r.get(k) not in (None, '', []) for k in fields) and r.get('type') in ('Positive','Negative','Boundary','Edge') and r.get('priority') in ('High','Medium','Low')]
    return {'total_cases':len(rows),'schema_error_count':len(validate_cases(rows)),'structural_validity_rate':len(valid)/len(rows) if rows else 0.0,'scenario_counts':dict(Counter(r.get('type') for r in rows))}

REQUIRED_FIELDS = [
    "test_id","requirement_id","objective","type","preconditions",
    "test_data","steps","expected_result","priority"
]

ALLOWED_TYPES = {"Positive","Negative","Boundary","Edge"}
ALLOWED_PRIORITIES = {"High","Medium","Low"}

def validate_cases(cases):
    errors = []
    seen = set()
    for idx, case in enumerate(cases, start=1):
        d = case.to_dict() if hasattr(case, "to_dict") else case
        for field in REQUIRED_FIELDS:
            if field not in d or d[field] in (None, "", []):
                errors.append(f"Case {idx}: missing/empty {field}")
        if d.get("type") not in ALLOWED_TYPES:
            errors.append(f"Case {idx}: invalid type {d.get('type')}")
        if d.get("priority") not in ALLOWED_PRIORITIES:
            errors.append(f"Case {idx}: invalid priority {d.get('priority')}")
        sig = (d.get("objective","").strip().lower(), d.get("expected_result","").strip().lower())
        if sig in seen:
            errors.append(f"Case {idx}: possible duplicate")
        seen.add(sig)
    return errors

"""Criterion-level reviewer traceability; never infer semantic coverage from field presence."""

def criterion_coverage(requirement, mappings):
    """mappings: {criterion_index: [test_id, ...]}; indexes start at 1.
    Mappings must be human-reviewed and must reference known test IDs.
    """
    criteria=requirement["acceptance_criteria"]
    if not criteria: raise ValueError("Requirement must have acceptance criteria")
    covered=[i for i in range(1,len(criteria)+1) if mappings.get(i)]
    return {"covered":len(covered),"total":len(criteria),"coverage_rate":len(covered)/len(criteria),"unmapped_criteria":[i for i in range(1,len(criteria)+1) if i not in covered]}

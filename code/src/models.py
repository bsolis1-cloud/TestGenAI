from dataclasses import dataclass, asdict
from typing import List

@dataclass
class TestCase:
    test_id: str
    requirement_id: str
    objective: str
    type: str
    preconditions: str
    test_data: str
    steps: List[str]
    expected_result: str
    priority: str

    def to_dict(self):
        d = asdict(self)
        d["steps"] = "\n".join(f"{i+1}. {s}" for i, s in enumerate(self.steps))
        return d

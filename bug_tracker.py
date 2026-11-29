from dataclasses import dataclass

SEVERITIES = ("low", "medium", "high", "critical")

@dataclass
class Bug:
    id: int
    title: str
    severity: str
    is_open: bool = True


class BugTracker:
    def __init__(self):
        self._bugs = {}
        self._next_id = 1
    def report(self, title, severity="medium"):
        bug = Bug(self._next_id, title, severity)
        self._bugs[bug.id] = bug
        self._next_id += 1
        return bug.id
    def get(self,bug_id):
        return self._bugs[bug_id]
    def close(self,bug_id):
        pass
    def open(self,bug_id):
        return list(self._bugs.values())

    def count_by_severity(self,severity):
        pass
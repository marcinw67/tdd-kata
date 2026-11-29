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
        if not title.strip():
            raise ValueError("Title cannot be empty")

        if severity not in SEVERITIES:
            raise ValueError(f"Unknown severity: {severity}")

        bug = Bug(self._next_id, title.strip(), severity)
        self._bugs[bug.id] = bug
        self._next_id += 1

        return bug.id

    def get(self, bug_id):
        return self._bugs[bug_id]

    def close(self, bug_id):
        self.get(bug_id).is_open = False

    def open_bugs(self):
        return [
            bug for bug in self._bugs.values()
            if bug.is_open
        ]

    def count_by_severity(self, severity):
        return sum(
            1 for bug in self.open_bugs()
            if bug.severity == severity
        )
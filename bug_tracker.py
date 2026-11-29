from dataclasses import dataclass
from logging import setLogRecordFactory

SEVERITIES = ("low", "medium", "high", "critical")

@dataclass
class Bug:
    id: int
    title: str
    severity: str
    is_open: bool = True

class BugTracker:
    def __init__(self):
        pass
    def report(self, title, severity="medium"):
        pass
    def get(self,bug_id):
        pass
    def close(self,bug_id):
        pass
    def open(self,bug_id):
        pass
    def count_by_severity(self,severity):
        pass
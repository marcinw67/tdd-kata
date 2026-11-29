import pytest

from bug_tracker import BugTracker


@pytest.fixture
def tracker():
    return BugTracker()

#R1
def test_new_tracker_has_no_open_bugs(tracker):
    assert tracker.open_bugs() == []
#R2
def test_reported_bug_is_open(tracker):
    assert tracker.report("Login button does nothing")
    assert len(tracker.open_bugs()) == 1

def test_report_returns_consecutive_id(tracker):
    assert tracker.report("First bug") == 1
    assert tracker.report("Second bug") == 2

def test_reported_bug_has_given_title_and_severity(tracker):
    bug_id = tracker.report("Crash on checkout", "critical")
    bug = tracker.get(bug_id)
    assert bug.title == "Crash on checkout"
    assert bug.severity == "critical"

def test_defalut_serverity_is_medium(tracker):
    bug_id = tracker.report("Typo on home page")
    assert tracker.get(bug_id).serverity == "medium"
#R3
def test_unknown_serverity_raises_error(tracker):
    with pytest.rises(ValueError, match="Unknown serverity"):
        tracker.report("Something", "blocker")
#R4
@pytest.mark.parametrize("title", ["", "   "])
def test_empty_title_rises_error(tracker, title):
    with pytest.raises(ValueError, match="empty"):
        tracker.report(title)
#R5
def test_getting_unknown_bug_raises_error(tracker):
    with pytest.raises(KeyError):
        tracker.get(99)
#R6
def test_closed_bug_is_not_open(tracker):
    bug_id = tracker.report("Wrong total in cart")
    tracker.close(bug_id)
    assert tracker.open_bugs() == []
#R7
def test_count_by_severity_counts_only_open_bugs(tracker):
    tracker.report("A", "high")
    second = tracker.report("B", "high")
    tracker.report("C", "low")
    tracker.close(second)
    assert tracker.count_by_severity("high") == 1

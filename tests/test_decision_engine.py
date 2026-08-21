from src.decision_engine import make_decision


def test_urgent_priority():
    assert (
        make_decision("urgent")
        == "Flag for immediate attention."
    )


def test_high_priority():
    assert (
        make_decision("high")
        == "Mark as high priority."
    )


def test_normal_priority():
    assert (
        make_decision("normal")
        == "Process normally."
    )


def test_low_priority():
    assert (
        make_decision("low")
        == "Low priority — process when convenient."
    )
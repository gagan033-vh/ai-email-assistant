VALID_PRIORITIES = {
    "low",
    "normal",
    "high",
    "urgent",
}


def make_decision(priority):
    """
    Convert the AI-detected priority into a deterministic
    system action.
    """

    if priority not in VALID_PRIORITIES:
        raise ValueError(
            f"Invalid priority: {priority}"
        )

    if priority == "urgent":
        return "Flag for immediate attention."

    if priority == "high":
        return "Mark as high priority."

    if priority == "normal":
        return "Process normally."

    return "Low priority — process when convenient."
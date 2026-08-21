import json
from datetime import datetime
from pathlib import Path


HISTORY_DIR = Path("history")


def save_analysis(email, tone, analysis, decision):
    """
    Save a processed email and its analysis as a JSON file.
    """

    HISTORY_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    filename = (
        HISTORY_DIR /
        f"email_{timestamp}.json"
    )

    result = {
        "timestamp": datetime.now().isoformat(),
        "model": "qwen3:4b",
        "tone": tone,
        "email": email,
        "analysis": analysis,
        "system_decision": decision,
    }

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            result,
            file,
            indent=2,
            ensure_ascii=False,
        )

    return filename
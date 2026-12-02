
import json
from pathlib import Path
from collections import Counter


def validate_golden_set(file_path):
    """
    Validate the M1 Golden Set JSONL file.

    Checks:
    1. File exists and contains valid JSON entries.
    2. Required fields are present and non-empty.
    3. IDs are unique and follow g001 to g020.
    4. Coverage follows 14 happy-path, 4 harder, 2 edge.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Golden Set not found: {path}")

    entries = []

    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if not line.strip():
                continue

            try:
                entry = json.loads(line)
            except json.JSONDecodeError as error:
                raise ValueError(
                    f"Invalid JSON on line {line_number}: {error}"
                ) from error

            if not isinstance(entry, dict):
                raise ValueError(
                    f"Line {line_number} must contain a JSON object."
                )

            entries.append(entry)

    required_fields = ("id", "question", "ideal_answer", "notes")

    for index, entry in enumerate(entries, start=1):
        for field in required_fields:
            if field not in entry or not str(entry[field]).strip():
                raise ValueError(
                    f"Entry {index} is missing or has an empty '{field}'."
                )

    ids = [entry["id"] for entry in entries]

    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate IDs found in Golden Set.")

    expected_ids = [f"g{i:03d}" for i in range(1, 21)]

    if ids != expected_ids:
        raise ValueError(
            "IDs must be sequential from g001 to g020."
        )

    buckets = []

    for entry in entries:
        notes = entry["notes"].strip()

        # Accept category followed by either ';' or '.'
        category = notes.split(";", 1)[0].split(".", 1)[0].strip()

        if category == "happy-path":
            buckets.append("happy")
        elif category == "harder":
            buckets.append("harder")
        elif category == "edge":
            buckets.append("edge")
        else:
            raise ValueError(
                f"Unknown coverage category in entry {entry['id']}: "
                f"{category}"
            )

    coverage = dict(Counter(buckets))

    expected_coverage = {
        "happy": 14,
        "harder": 4,
        "edge": 2
    }

    if coverage != expected_coverage:
        raise ValueError(
            f"Incorrect coverage. Expected {expected_coverage}, "
            f"but found {coverage}."
        )

    return {
        "path": str(path),
        "n": len(entries),
        "ids": ids,
        "coverage": coverage
    }

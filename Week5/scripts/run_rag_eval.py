
"""
M1 — Fake RAG Evaluation Baseline

Runs the evaluation harness against the Golden Set using
simulated answers. This validates the evaluation workflow
before a real RAG pipeline is connected.
"""

import argparse
import json
import sys
from pathlib import Path


# ---------------------------------------------------------
# 1. Project paths and imports
# ---------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.eval.golden import validate_golden_set


GOLDEN_SET = PROJECT_ROOT / "data" / "golden_set_full.jsonl"
OUTPUT_DIR = PROJECT_ROOT / "data" / "eval"


# ---------------------------------------------------------
# 2. Load Golden Set
# ---------------------------------------------------------

def load_golden_set(path):
    """Load Golden Set entries from a JSONL file."""

    entries = []

    with path.open("r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                entries.append(json.loads(line))

    return entries


# ---------------------------------------------------------
# 3. Generate simulated answer
# ---------------------------------------------------------

def create_fake_answer(question):
    """Create a clearly labelled simulated answer."""

    return {
        "content": (
            "[SIMULATED BASELINE] "
            "No real RAG answer has been generated yet. "
            f"Question received: {question}"
        ),
        "cost_usd": 0.0,
        "retries": 0,
        "confidence": 0.0,
        "sources": [],
        "schema_version": "v1",
    }


# ---------------------------------------------------------
# 4. Run fake evaluation
# ---------------------------------------------------------

def run_fake_evaluation(label):

    print("=" * 60)
    print("M1 FAKE RAG EVALUATION BASELINE")
    print("=" * 60)

    # Validate Golden Set
    validation = validate_golden_set(GOLDEN_SET)

    print(f"Golden Set : {validation['path']}")
    print(f"Questions  : {validation['n']}")
    print(f"Coverage   : {validation['coverage']}")

    # Load questions
    entries = load_golden_set(GOLDEN_SET)

    # Generate simulated answers
    results = []

    for index, entry in enumerate(entries, start=1):

        answer = create_fake_answer(entry["question"])

        results.append({
            "id": entry["id"],
            "question": entry["question"],
            "ideal_answer": entry["ideal_answer"],
            "candidate_answer": answer,
            "evaluation_type": "fake",
            "label": label,
        })

        print(f"[{index}/{len(entries)}] Processed {entry['id']}")

    # Save evaluation results
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / f"{label}.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    # Print summary
    print()
    print("-" * 60)
    print("BASELINE EXECUTION SUMMARY")
    print("-" * 60)
    print(f"Questions processed : {len(results)}")
    print("Answers generated   : Simulated")
    print("Quality scores      : Not calculated")
    print(f"Output file         : {output_file}")
    print("Status              : SUCCESS")
    print("=" * 60)


# ---------------------------------------------------------
# 5. Command-line arguments
# ---------------------------------------------------------

def main():

    parser = argparse.ArgumentParser(
        description="Run the M1 RAG evaluation baseline."
    )

    parser.add_argument(
        "--fake",
        action="store_true",
        help="Use simulated answers instead of a real RAG pipeline.",
    )

    parser.add_argument(
        "--label",
        default="baseline",
        help="Name assigned to this evaluation run.",
    )

    args = parser.parse_args()

    if not args.fake:
        parser.error(
            "Currently only fake evaluation is supported. "
            "Please use --fake."
        )

    run_fake_evaluation(args.label)


if __name__ == "__main__":
    main()

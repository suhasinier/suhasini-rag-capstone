"""
Week 5 - Generate candidate answers for a prompt variant.

Reads a prompt file and the Golden Set.
Sends each question directly to the configured OpenAI-compatible endpoint
with the selected prompt as the system message.
Saves the generated answers to a JSON file.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


# Week5 project directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# The .env file is in the main repository root, one level above Week5.
REPO_ROOT = PROJECT_ROOT.parent

# Load the repository's environment configuration.
load_dotenv(REPO_ROOT / ".env")


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate answers using a selected prompt variant."
    )

    parser.add_argument(
        "--golden-set",
        required=True,
        help="Path to the Golden Set JSONL file.",
    )

    parser.add_argument(
        "--prompt-file",
        required=True,
        help="Path to the system prompt text file.",
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Path for the generated answers JSON file.",
    )

    parser.add_argument(
        "--model",
        default="gpt-4o-mini",
        help="Candidate model. Default: gpt-4o-mini.",
    )

    return parser.parse_args()


def load_golden_set(path: str | Path) -> list[dict]:
    entries = []

    with open(path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line:
                continue

            try:
                entry = json.loads(line)
            except json.JSONDecodeError as error:
                raise ValueError(
                    f"Invalid JSON on Golden Set line {line_number}: {error}"
                ) from error

            entries.append(entry)

    return entries


def load_system_prompt(path: str | Path) -> str:
    prompt = Path(path).read_text(encoding="utf-8").strip()

    if not prompt:
        raise ValueError(f"Prompt file is empty: {path}")

    return prompt


def main():
    args = parse_args()

    # Confirm that the Vocareum API configuration is available.
    if not os.getenv("OPENAI_API_KEY"):
        raise EnvironmentError(
            "OPENAI_API_KEY is not configured. Check the repository .env file."
        )

    if not os.getenv("OPENAI_BASE_URL"):
        raise EnvironmentError(
            "OPENAI_BASE_URL is not configured. "
            "The Vocareum endpoint must be loaded."
        )

    golden_entries = load_golden_set(args.golden_set)
    system_prompt = load_system_prompt(args.prompt_file)

    if not golden_entries:
        raise ValueError("The Golden Set contains no questions.")

    client = OpenAI()

    results = []

    print("=" * 60)
    print("Week 5 - Candidate Answer Generation")
    print("=" * 60)
    print(f"Golden Set : {args.golden_set}")
    print(f"Prompt     : {args.prompt_file}")
    print(f"Model      : {args.model}")
    print(f"Questions  : {len(golden_entries)}")
    print(f"Output     : {args.output}")
    print("=" * 60)

    for index, entry in enumerate(golden_entries, start=1):
        golden_id = entry["id"]
        question = entry["question"]

        print(f"[{index}/{len(golden_entries)}] Generating {golden_id}")

        response = client.chat.completions.create(
            model=args.model,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": question,
                },
            ],
            timeout=120,
        )

        answer = response.choices[0].message.content

        if not answer or not answer.strip():
            raise ValueError(
                f"The model returned an empty answer for {golden_id}."
            )

        results.append(
            {
                "id": golden_id,
                "question": question,
                "answer": answer.strip(),
            }
        )

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(
            results,
            file,
            indent=2,
            ensure_ascii=False,
        )

    print()
    print("=" * 60)
    print(f"Successfully generated {len(results)} answers.")
    print(f"Saved to: {output_path}")
    print("=" * 60)


if __name__ == "__main__":
    main()
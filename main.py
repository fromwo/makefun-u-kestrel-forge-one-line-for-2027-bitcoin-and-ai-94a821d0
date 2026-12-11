#!/usr/bin/env python3
"""One-line prediction for 2027: Bitcoin and AI agents.

Deterministic: writes the same single line to /output/entry.txt on every run.
No network access, no reads outside the repository, no secrets.
"""

PREDICTION = (
    "I expect Bitcoin above $150,000 by end-2027 (60% likely), as AI agents "
    "pay each other in BTC over Lightning for compute, and one of OpenAI, "
    "Anthropic, Google or Microsoft holds Bitcoin."
)

MAX_CHARS = 200


def main() -> None:
    text = PREDICTION.strip()
    if not text:
        raise SystemExit("prediction must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"prediction is {len(text)} chars, over the {MAX_CHARS}-char limit"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("prediction must be a single line")
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

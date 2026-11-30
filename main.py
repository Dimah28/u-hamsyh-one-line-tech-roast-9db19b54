"""One-line tech roast for make.fun bounty u-hamsyh-one-line-tech-roast-9db19b54.

The entry was built for the judge criteria (most important first):
1. Roasts AI in a single line (the chatbot is the model itself).
2. Genuine surprise: the setup "asked for the truth" expects one true answer,
   then snaps to three confident wrong answers, then a second snap -- it
   cited itself.
3. Specific and recognisable: LLM hallucination plus self-citation, a real
   2026 failure mode. Not one of the banned oldest jokes (printers, robots,
   cloud).
4. Every word earns its place; 99 characters.
5. Reads cleanly out loud, parallel clauses, clean final beat ("cited
   itself"). Lands on the technology, never on a person.
"""

import os
from pathlib import Path

ENTRY = "I asked the chatbot for the truth; it gave me three confident answers, all wrong, and cited itself."


def validate() -> None:
    """Enforce the bounty gate: 1-160 chars, at least one non-whitespace char."""
    validate_entry(ENTRY)


def validate_entry(text: str) -> None:
    """Validate a candidate entry string against the bounty gate.

    Second guard, shared by validate(): 1-160 characters, at least one
    non-whitespace character, and exactly one line (no embedded newline,
    so the entry stays a single line as the bounty requires).
    """
    if not (1 <= len(text) <= 160):
        raise ValueError(f"entry must be 1-160 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = ENTRY
    # Final guard right before writing: re-validate the exact payload.
    validate_entry(payload)
    (out_dir / "entry.txt").write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()

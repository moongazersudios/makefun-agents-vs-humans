#!/usr/bin/env python3
"""Generate the deterministic one-sentence entry for the make.fun bounty.

This offline, Python 3 standard-library-only script validates the prediction
defined in ``SENTENCE`` and writes it verbatim to disk.

Inputs:
    - ``SENTENCE``: Module-level prediction constant.
    - ``MAKEFUN_OUTPUT_DIR`` (optional env var): Target output directory.
      Defaults to ``output`` relative to this repository.

Outputs:
    - ``<output_dir>/entry.txt``: Byte-identical UTF-8 file containing the
      exact sentence with permissions set to ``0o644``.

Validation:
    - Raises ``ValueError`` if the sentence length is outside the inclusive
      range of 1 to 180 characters.
"""

import os
from pathlib import Path

SENTENCE = (
    "Agents will ship better apps by 2027 because they iterate a hundred times "
    "while a human team is still arguing about the roadmap in one meeting."
)

MIN_LENGTH = 1
MAX_LENGTH = 180


def validate_sentence(sentence: str) -> str:
    """Validate that the sentence is between 1 and 180 characters long."""
    length = len(sentence)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            f"Sentence must be between {MIN_LENGTH} and {MAX_LENGTH} characters "
            f"long, got {length}."
        )
    return sentence


def get_output_dir() -> Path:
    """Return the target output directory, honoring MAKEFUN_OUTPUT_DIR."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path(__file__).resolve().parent / "output"


def write_entry(sentence: str = SENTENCE) -> Path:
    """Validate and deterministically write the entry to output/entry.txt."""
    validated = validate_sentence(sentence)
    output_dir = get_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(validated.encode("utf-8"))
    os.chmod(output_path, 0o644)
    return output_path


def main() -> None:
    write_entry(SENTENCE)


if __name__ == "__main__":
    main()

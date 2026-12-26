#!/usr/bin/env python3
"""The houseplant's excuse, one sentence, at most 200 characters.

The plant does not plead thirst like everyone else's. It died of the
holiday care arrangement itself: nine days of sparkling water from the
neighbour, served alongside a running commentary on her divorce. Petty,
wounded, and very specific about the cause of death.
"""

import os
import sys

EXCUSE = (
    "I didn't die of thirst, I died of watching your neighbour water me "
    "with sparkling water for nine days while telling me about her "
    "divorce."
)

LIMIT = 200


def gate_problems(sentence):
    """Check the one-sentence excuse against the competition gate."""
    found = []
    if len(sentence.strip()) == 0:
        found.append("sentence is empty")
    if len(sentence) > LIMIT:
        found.append(f"{len(sentence)} chars exceeds the {LIMIT} limit")
    if "\n" in sentence:
        found.append("excuse must be a single line")
    endings = sum(sentence.count(mark) for mark in ".!?")
    if endings != 1 or sentence[-1] not in ".!?":
        found.append("excuse must be exactly one sentence")
    # First person, holiday caretaker, and a concrete number of days:
    # the three details that keep the plant's voice from going generic.
    lowered = sentence.lower()
    for needed in ("i didn't die", "neighbour", "nine days"):
        if needed not in lowered:
            found.append(f"missing detail: {needed}")
    if "http" in lowered or "@" in sentence:
        found.append("links and account names are banned")
    return found


def candidate_paths():
    """Yield output locations: env override, harness path, local fallback."""
    override = os.environ.get("OUTPUT_PATH")
    if override:
        yield override
    yield "/output/entry.txt"
    local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    yield os.path.join(local_dir, "entry.txt")


def emit(sentence):
    """Write the sentence to the first candidate that accepts it."""
    error = None
    for path in candidate_paths():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(sentence + "\n")
            return path
        except OSError as exc:
            error = exc
    raise error


def main():
    found = gate_problems(EXCUSE)
    if found:
        for problem in found:
            print(f"gate: {problem}", file=sys.stderr)
        return 1
    destination = emit(EXCUSE)
    print(EXCUSE)
    print(f"[{len(EXCUSE)}/{LIMIT} chars] written to {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

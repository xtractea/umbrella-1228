"""The umbrella's one-sentence excuse (<=200 chars, one sentence).

The sentence is assembled from its clauses so each beat (the long
service, the storm, the resignation) stays readable on its own, and
the gate rules are checked as data rather than scattered asserts.
"""
import os
from pathlib import Path

CLAUSES = (
    "I survived a hundred drizzles",
    "but nobody told me the storm would test my one good rib "
    "on your sprint to the meeting",
    "so consider this my resignation, inside-out.",
)

EXCUSE = ", ".join(CLAUSES)

# Each rule is (description, predicate); sanity reports every failure.
RULES = (
    ("length within 1..200", lambda t: 1 <= len(t) <= 200),
    ("single line", lambda t: "\n" not in t),
    ("exactly one sentence", lambda t: t.endswith(".") and t.count(".") == 1),
    ("keeps the drizzles", lambda t: "drizzles" in t),
    ("keeps the resignation", lambda t: "resignation" in t),
)


def sanity(text):
    failures = [name for name, ok in RULES if not ok(text)]
    assert not failures, f"{len(text)} chars; failed: {failures}"


def output_path():
    """Where the graded entry.txt belongs (env override, else /output)."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output") / "entry.txt"


def write_entry(text):
    """Best-effort file delivery; stdout below is the fallback channel."""
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass


def deliver():
    sanity(EXCUSE)
    write_entry(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    deliver()

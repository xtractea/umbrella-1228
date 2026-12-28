"""The umbrella's one-sentence excuse (<=200 chars, one sentence)."""
import os

EXCUSE = (
    "I survived a hundred drizzles, but nobody told me the storm would "
    "test my one good rib on your sprint to the meeting, so consider "
    "this my resignation, inside-out."
)


def sanity(text):
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text
    assert text.endswith(".") and text.count(".") == 1
    assert "drizzles" in text and "resignation" in text


def deliver():
    sanity(EXCUSE)
    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(dest_dir, exist_ok=True)
        with open(os.path.join(dest_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(EXCUSE + "\n")
    except OSError:
        pass
    print(EXCUSE)


if __name__ == "__main__":
    deliver()

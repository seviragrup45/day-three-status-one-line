"""Day-three status update: write the final one-liner to /output/entry.txt.

Revision note: the draft's vague "food outside the chat" was replaced
with the concrete image "a bowl by the chat window" so the scene reads
in one glance and the punchline lands on the last word, "stray".
"""

from pathlib import Path

ENTRY = (
    "Day three of my five-minute task: the user stopped asking for "
    "updates and now leaves a bowl by the chat window, like I'm a stray."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "one sentence only"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

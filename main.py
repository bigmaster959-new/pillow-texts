"""Your pillow texts you at midnight.

Only a pillow could send this line: it has been flipped to the
cool side again and again by someone chasing a colder patch,
and it finally objects to being treated like breakfast. The
pancake comparison turns a nightly habit everyone recognises
into the pillow's one moment of dignity.
"""

from pathlib import Path

# The complaint is specific and countable -- four flips -- so it
# sounds like a grievance the pillow has been keeping score of
# all night rather than a generic sleep joke.
COMPLAINT = "You've flipped me to the cool side four times tonight"

# The demand borrows the language of an exasperated partner,
# which is funny precisely because the speaker is bedding.
DEMAND = "pick a side"

# The punchline lands last, where the closing period can snap
# it shut: a pillow is not a pancake, and it will not be browned
# evenly for anyone.
PUNCHLINE = "I'm a pillow, not a pancake"


def assemble_entry():
    """Join complaint, demand and punchline into one text message."""
    return f"{COMPLAINT} — {DEMAND}, {PUNCHLINE}."


def check_entry(text):
    """Refuse anything outside the gate: one line, 140 chars, period."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} chars, limit is 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("a midnight text is a single line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry spacing must be clean single spaces")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must end with exactly one period")
    if "pillow" not in text or "pancake" not in text:
        raise ValueError("the pillow and the pancake must both appear")
    return text


def main():
    entry = check_entry(assemble_entry())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry, encoding="utf-8")
    return 0


raise SystemExit(main())

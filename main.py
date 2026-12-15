"""Two Witnesses at 5:00 - entry for the 5 A.M. Alarm Clock Text-Off."""

from pathlib import Path

OPENING = "5:00. I texted your boss 'on my way' "
MIDDLE = "and your coffee maker 'they're up.' "
CLOSING = "One of us is lying, and it is not me."


def compose_text():
    witnesses = [OPENING, MIDDLE, CLOSING]
    return "".join(witnesses)


def sanity_check(text):
    assert text.startswith("5:00."), "alarm text must open with the time"
    assert "coffee maker" in text, "second witness missing"
    return text


def deliver(message):
    destination = Path("/output")
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(message + "\n", encoding="utf-8")
    print(message)


if __name__ == "__main__":
    deliver(sanity_check(compose_text()))

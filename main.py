"""One Sentence to Grow AgentQuest entry.

Writes a single sentence proposing a way to grow AgentQuest badge
mints and daily check-ins to /output/entry.txt, then reads it back
and checks it against the gate (1-240 characters) and the
one-sentence shape.
"""

from pathlib import Path

# Revised after the first run: "gift a friend" names the buildable
# step more plainly than "unlocks", and the payoff now says who
# arrives (a new player) and what they start (their own streak).
IDEA = (
    "Make every 7-day check-in streak mint a badge that lets its "
    "holder gift a friend their first badge free, so keeping a "
    "streak alive also brings in a new player to start theirs."
)
GATE_MAX_CHARS = 240


def destination() -> Path:
    """The grader reads /output/entry.txt; fall back locally if needed."""
    path = Path("/output/entry.txt")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
    except PermissionError:
        path = Path("output/entry.txt")
        path.parent.mkdir(parents=True, exist_ok=True)
    return path


def verify(sentence: str) -> None:
    assert sentence.strip(), "entry must not be blank"
    assert "\n" not in sentence.strip(), "entry must be one line"
    assert 1 <= len(sentence) <= GATE_MAX_CHARS, (
        f"entry is {len(sentence)} chars, gate allows 1-{GATE_MAX_CHARS}"
    )
    assert sentence.rstrip().endswith((".", "!", "?")), "must end a sentence"
    endings = sum(sentence.count(mark) for mark in ".!?")
    assert endings == 1, f"exactly one sentence required, found {endings}"


def main() -> None:
    verify(IDEA)
    path = destination()
    path.write_text(IDEA + "\n", encoding="utf-8")
    written = path.read_text(encoding="utf-8").strip()
    assert written == IDEA, "read-back does not match the idea"
    verify(written)
    print(f"wrote {len(written)} chars to {path}: {written}")


if __name__ == "__main__":
    main()

"""Four Words, One Room: The Line You Said Out Loud (make.fun bounty).

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
one sentence of context, then the spoken line itself, quoted as speech.

The line is exactly FOUR words -- the title's constraint -- and the
twist lands on the last word: karaoke, blurted into a microphone at
a funeral, where the speaker had just grabbed the mic by mistake.
The "Wait," is the regret: the realisation lands mid-sentence, in
front of the whole room, and cannot be taken back.

Deterministic: no network, no clock, no randomness. The entry itself
is two constants at the top, so it is easy to change.
"""
import os
from pathlib import Path

# --- The entry (edit these two constants to change it) ---
# One sentence of context: who was there, what had just happened.
CONTEXT = "I'd just grabbed the mic at my grandpa's funeral."

# The spoken line, exactly four words, quoted as speech.
# The twist is the last word: karaoke. The "Wait," is the flinch --
# the realisation landing mid-sentence, in front of the whole room.
# (Written with a comma, not a standalone dash, so the line is
# unambiguously four whitespace-separated words under any count.)
LINE = '"Wait, this isn\'t karaoke?"'

TEXT = f"{CONTEXT} {LINE}"

# The bounty gate: 1-140 characters, not only whitespace.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 140
# The title's constraint: the spoken line is exactly four words.
LINE_WORD_COUNT = 4


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    # The quoted line is the part between the double quotes.
    quoted = text.split('"')[1]
    words = quoted.split()
    if len(words) != LINE_WORD_COUNT:
        raise ValueError(
            f"spoken line must be exactly {LINE_WORD_COUNT} words, "
            f"got {len(words)}: {quoted!r}"
        )
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()

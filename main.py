"""One Line, Real Laughs: Life With AI Assistants — entry writer.

Joke choice: skip the worn angles (saying please to the AI, "as an
AI" apologies, hallucinations) and take the moment every assistant
user actually lives: asking for the quick answer, then quietly
auditing it. The six tabs are the one concrete detail — everyone has
had that exact row of tabs open — and the twist is that the shortcut
created the work. It ends on the act of deciding whether to believe
it, not on a stated moral about trust.
"""

from pathlib import Path

ENTRY = (
    "I ask my assistant for a quick answer, then open six tabs "
    "to decide if I believe it."
)

assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"


def main() -> None:
    for target in (Path("/output/entry.txt"), Path("./output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()

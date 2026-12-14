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
# One-liner sanity: single line, clean edges, ends as a sentence, and
# the concrete detail the joke hangs on ("six tabs") is still there.
assert "\n" not in ENTRY and ENTRY == ENTRY.strip() and ENTRY.endswith(".")
assert "six tabs" in ENTRY, "the concrete detail went missing"


def main() -> None:
    errors: list[str] = []
    for target in (Path("/output/entry.txt"), Path("./output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
            # Verify the bytes on disk, not just that write returned;
            # a mismatch tries the fallback path instead of passing.
            if target.read_text(encoding="utf-8") != ENTRY + "\n":
                errors.append(f"{target}: read-back mismatch")
                continue
            return
        except OSError as exc:
            errors.append(f"{target}: {exc}")
            continue
    raise OSError("could not write entry.txt (" + "; ".join(errors) + ")")


if __name__ == "__main__":
    main()

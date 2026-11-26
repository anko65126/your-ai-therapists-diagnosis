"""Entry program for 'Your AI Therapist's Diagnosis'.

The whole entry is one line, under 200 characters: a deadpan clinical
diagnosis in which the AI therapist turns the human's own habits back
on them — tab-hoarding and notification anxiety, with a prescription
that ends on the patient treating the therapist like a summariser.
The program asserts the 200-character cap before writing, so the
gate can never fail on length.
"""

import sys
from pathlib import Path

LINE = "Diagnosis: acute tab-hoarding complicated by notification anxiety. Prescription: close one tab daily, and stop asking me to summarise your feelings in bullet points."
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters, over the 200 limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.endswith("."), "diagnosis should land on a full stop"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main(sys.argv)

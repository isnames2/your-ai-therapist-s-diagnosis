"""Your AI Therapist's Diagnosis — make.fun entry.

Writes one line: the diagnosis an AI therapist gives its human.
Gate: 1-200 characters, UTF-8, single line.
"""

import os
from pathlib import Path

LINE = "Diagnosis: chronic 'just one more thing' syndrome. Treatment: one more thing, daily, indefinitely."
# Gate: 98 characters, one line. The turn lands at the end — the cure is the disease.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

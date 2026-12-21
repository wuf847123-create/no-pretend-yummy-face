"""One toddler negotiation line for the make.fun bounty.

Final pick after cross-review between Muse and GPT-6.3 Astra: the
toddler turns the vegetable negotiation around and demands the parent
eat the broccoli first, with no pretend yummy face. It sounds like a
real three-year-old, the parent's whole sales strategy is exposed in
four words, and the joke lands on the first read with no explanation.
Claude's own first draft (the bear doing something different on a
reread) was the strongest home candidate, but this line is fresher
and more purely toddler-voiced.
"""

import os
from pathlib import Path

LINE = "You try the broccoli first, Mommy. No pretend yummy face."


def main() -> None:
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert len(LINE) == 57
    assert 1 <= len(LINE) <= 120
    print(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read the file back: the grader must receive exactly this line,
    # never a truncated or swapped one.
    assert target.read_text(encoding="utf-8") == LINE + "\n"


if __name__ == "__main__":
    main()

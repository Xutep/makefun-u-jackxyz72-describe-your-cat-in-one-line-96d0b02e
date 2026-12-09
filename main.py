"""Describe Your Cat in One Line -- make.fun entry.

Writes one line describing Tofu, Utep's white cat, to /output/entry.txt.
Deterministic and stdlib-only: the line is a constant, validated against
the gate (1-200 characters, a single line, not only whitespace), then
written as UTF-8 with no trailing newline.
"""

from pathlib import Path

LINE = (
    "Tofu, white as fresh tofu, runs the house from the warm rice cooker: "
    "4 a.m. hallway sprints, one houseplant murdered a week, and a flop "
    "onto your lap the second you sit down."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert LINE.strip() == LINE, "line must not start or end with whitespace"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    # Read it back: the file on disk must be byte-for-byte the line.
    written = out.read_text(encoding="utf-8")
    assert written == LINE, "written entry does not match the line"
    print(f"wrote {len(LINE)} characters to {out}")


if __name__ == "__main__":
    main()

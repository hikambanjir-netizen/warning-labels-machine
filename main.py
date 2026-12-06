"""Machine-Written Warning Labels — one line, printed by the machine itself.

The entry is a single warning label written from the machine's point of
view: it did the work, it wrote the apology, and the human took the
credit. Running this program writes that one line to output/entry.txt.
"""

from pathlib import Path

LINE = (
    "WARNING: The human has asked me to write the apology, sign the "
    "apology, and then take full credit for the apology."
)


def render() -> str:
    """Return the warning label, checked against the 1-200 char gate."""
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, outside the gate"
    return LINE


def main() -> None:
    out = Path("output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(render(), encoding="utf-8")
    print(render())


if __name__ == "__main__":
    main()

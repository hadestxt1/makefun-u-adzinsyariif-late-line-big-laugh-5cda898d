"""Late Line, Big Laugh entry: writes one late-for-work excuse line."""

from pathlib import Path

OUTPUT_FILE = Path("/output/entry.txt")
MAX_CHARS = 140


def excuse_line() -> str:
    opening = "Sorry I'm late"
    mishap = "my elevator held a meeting at every floor"
    sting = "and I was somehow the only attendee"
    return f"{opening} — {mishap}, {sting}."


def check_gate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")


def verify_written(expected: str) -> None:
    raw = OUTPUT_FILE.read_bytes()
    text = raw.decode("utf-8")
    if not text.endswith("\n") or text.endswith("\n\n"):
        raise ValueError("entry file must end with exactly one newline")
    if text[:-1] != expected:
        raise ValueError("entry file content does not match the checked line")
    check_gate(text[:-1])


def main() -> int:
    line = excuse_line()
    check_gate(line)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line + "\n", encoding="utf-8")
    verify_written(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

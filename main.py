#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line.

Writes one calm sentence to /output/entry.txt (UTF-8, 1-140 chars).
Dual-audience split-address: customers hear their data is safe and
there is nothing to click; engineers hear coffee is poured and the
rollback is running. One line, two audiences, next update promised.
"""

import os
import sys

LINE = (
    "Customers: data tucked in safe, nothing to click; "
    "engineers: coffee's poured, rollback's running \u2014 "
    "next update 3:15 a.m."
)


def check_utf8(line: str) -> None:
    """The line must survive a UTF-8 encode/decode round-trip intact."""
    encoded = line.encode("utf-8")  # raises UnicodeEncodeError if not
    assert encoded.decode("utf-8") == line, "UTF-8 round-trip changed the line"


def check_length_and_line(line: str) -> None:
    """Kit gate: 1-140 characters, and exactly one physical line."""
    assert 1 <= len(line) <= 140, (
        f"length {len(line)} chars is outside the 1-140 kit limit"
    )
    assert "\n" not in line and "\r" not in line, (
        "line contains a newline; the status page gets one line only"
    )


def check_single_sentence(line: str) -> None:
    """Exactly one sentence: one terminal period, no ! or ?.

    Abbreviation dots ("a.m." / "p.m.") are not sentence breaks, so
    they are normalised away before scanning the body for periods.
    """
    assert line.endswith("."), "sentence must end with a period"
    body = line[:-1].replace("a.m", "am").replace("p.m", "pm")
    assert "." not in body, "extra period found; must be a single sentence"
    assert "!" not in line and "?" not in line, (
        "calm line: exclamation/question marks read as alarm, not calm"
    )


def validate(line: str) -> str:
    """Run every kit gate; return the line unchanged if all pass."""
    check_utf8(line)
    check_length_and_line(line)
    check_single_sentence(line)
    return line


def main(argv: list[str] | None = None) -> None:
    args = sys.argv[1:] if argv is None else argv
    line = validate(LINE)
    if "--check" in args:
        # Validate-only mode: prove the gates pass without writing.
        print(f"check ok: {len(line)} chars, one sentence, UTF-8 clean")
        print(line)
        return
    output_path = os.environ.get("OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {output_path}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line.

Writes one calm sentence to /output/entry.txt (UTF-8, 1-140 chars).
Dual-audience split-address: customers hear their data is safe and
there is nothing to click; engineers hear coffee is poured and the
rollback is running. One line, two audiences, next update promised.
"""

import os

LINE = (
    "Customers: data tucked in safe, nothing to click; "
    "engineers: coffee's poured, rollback's running \u2014 "
    "next update 3:15 a.m."
)


def validate(line: str) -> str:
    """Assert the kit gate: UTF-8, 1-140 chars, one sentence."""
    encoded = line.encode("utf-8")  # raises if not encodable
    encoded.decode("utf-8")  # round-trip check
    assert 1 <= len(line) <= 140, f"length {len(line)} outside 1-140"
    assert "\n" not in line and "\r" not in line, "must be one line"
    # One sentence: exactly one terminal period at the end.
    # Abbreviation dots ("a.m.") are not sentence breaks.
    assert line.endswith("."), "sentence must end with a period"
    body = line[:-1].replace("a.m", "am").replace("p.m", "pm")
    assert "." not in body, "must be a single sentence"
    assert "!" not in line and "?" not in line, "calm line: no ! or ?"
    return line


def main() -> None:
    line = validate(LINE)
    output_path = os.environ.get("OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {output_path}")


if __name__ == "__main__":
    main()

"""Write the competition entry line to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late: my five alarms formed a union and "
    "collectively bargained for nine more minutes."
)
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Guard the gate: one non-blank line of 1 to 140 characters."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry line must be 1 to 140 characters")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def main():
    payload = (validate(LINE) + "\n").encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)


if __name__ == "__main__":
    main()

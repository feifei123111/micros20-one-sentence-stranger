"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt.
Contest limit: 1-280 characters, one sentence, no links.
"""

import os


def compliment():
    return (
        "You look like the kind of person who still holds the door "
        "open for strangers, "
    )


def reassurance():
    return (
        "so if nobody has told you yet today: "
        "you're doing better than you think, and it shows."
    )


def build_entry():
    return compliment() + reassurance()


def main():
    entry = build_entry()
    assert 1 <= len(entry) <= 280, f"entry is {len(entry)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()

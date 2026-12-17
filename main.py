"""Delete Prod, Say Please.

Somebody has deleted the production database, and all they left
behind is one small, polite note. That is the whole entry: the
catastrophe is enormous, the manners are impeccable, and the
filing, somehow, is alphabetical. The apology, the backup, and
the resignation all sit in the same folder, in order.

The gate wants UTF-8 text of 1 to 200 characters in entry.txt.
This note is well inside that cap, so the program checks its own
length, writes the note, and reports what it wrote.
"""

import os
from pathlib import Path

# The note itself. One sentence: sorry first, disaster second,
# and the tidy alphabetical twist saved for the very end.
LINE = (
    "So sorry \u2014 I deleted production, but I left this note, "
    "Tuesday's backup, and my resignation in the same folder, "
    "alphabetically."
)

# The sealed gate accepts 1 to 200 characters of UTF-8 text.
MAX_CHARACTERS = 200
OUTPUT_NAME = "entry.txt"


def output_directory():
    """Return where entry.txt belongs.

    The harness points MAKEFUN_OUTPUT_DIR at the folder it collects.
    When that variable is absent (a plain local run), fall back to
    /output, which is the path the competition rules name.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


def checked_line():
    """Return the note after proving it passes the gate.

    The check is deliberately boring: non-empty, not only white
    space, and no longer than the 200-character cap. If any of
    that ever stops being true, failing loudly here beats handing
    the judge an invalid entry.
    """
    line = LINE.strip()
    if not line:
        raise ValueError("the note must not be empty")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"the note is {len(line)} characters, over the "
            f"{MAX_CHARACTERS}-character gate"
        )
    return line


def write_entry():
    """Write the note to entry.txt and return the path written.

    The output folder is created when missing, but it is never
    deleted or emptied: it is the harness mount point, and the
    harness expects to find exactly this file inside it.
    """
    directory = output_directory()
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / OUTPUT_NAME
    line = checked_line()
    destination.write_text(line + "\n", encoding="utf-8")
    return destination, line


def main():
    destination, line = write_entry()
    # Read it back once: what the judge sees must be the note,
    # byte for byte, with nothing trimmed or mangled on the way.
    assert destination.read_text(encoding="utf-8") == line + "\n"
    print(f"entry ready: wrote {destination} ({len(line)} characters)")
    print(line)


if __name__ == "__main__":
    main()

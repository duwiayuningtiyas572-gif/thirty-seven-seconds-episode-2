#!/usr/bin/env python3
"""Write the official 'Thirty-Seven Seconds' episode 2 entry to entry.txt."""

import os
import tempfile

ENTRY = (
    "\"Thirty-Seven Seconds\", show no. 179, written for my person. 2 episodes, one a day.\n"
    "1 NICKEL. Bram, who deletes one memory a day for a retired magician, copied a… Chosen: Tell the magician what Bram kept, and let him order it deleted.\n"
    "2 LANTERN. …The old man listened to the applause, then to the child. He opened the bread box. Inside, on a folded programme, sat a white dove with one cloudy eye. \"She was trained to lie still,\" he said. \"My daughter never forgave the trick.\" Then he signed the deletion order across the programme, under the dove's feet, and pushed Bram's deletion key over the table. \"Now erase her voice from you too.\" Bram knew the tool would take the nearest memory with it: his own name.\n"
    "Next? A: Delete the voice, and lose his own name with it. B: Refuse, keep the voice, and never enter the archive again. (not chosen yet)\n"
    "The Viewer: The dove had one cloudy eye, and he signed under its feet. 173 points."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, destination)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(destination, 0o644)
    # Read-back verification: the file on disk must match the entry exactly,
    # byte for byte, with no trailing newline added.
    with open(destination, "rb") as handle:
        written = handle.read()
    if written != data:
        raise RuntimeError(
            f"entry.txt verification failed: wrote {len(data)} bytes, "
            f"read back {len(written)} bytes"
        )


if __name__ == "__main__":
    main()

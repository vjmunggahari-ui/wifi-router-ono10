#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's confession to /output/entry.txt as a single
UTF-8 line (1-280 characters). When /output is not available
(e.g. a local run), falls back to ./output/entry.txt.
"""

from pathlib import Path

LINE = (
    "I die at the climax on purpose: three years in a hot closet, "
    "dust in my vents, a cat for a blanket — and you still call me "
    "'the internet'."
)


def write_entry() -> Path:
    """Write LINE (no trailing newline) and return the path used."""
    targets = [Path("/output/entry.txt"), Path.cwd() / "output" / "entry.txt"]
    last_error: OSError | None = None
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(LINE.encode("utf-8"))
            # Round-trip check: what landed on disk is exactly the line.
            if target.read_bytes().decode("utf-8") != LINE:
                raise OSError(f"verification failed for {target}")
            return target
        except OSError as exc:  # /output may be read-only locally
            last_error = exc
    raise last_error  # type: ignore[misc]


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE and "\r" not in LINE
    path = write_entry()
    print(LINE)
    print(f"chars={len(LINE)} path={path}")


if __name__ == "__main__":
    main()

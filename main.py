import os
from pathlib import Path

ENTRY = "I lost because I A/B tested my apology against the joke; the apology won."
MAX_CHARS = 200


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("entry must contain non-whitespace text")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} characters; limit is {MAX_CHARS}")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

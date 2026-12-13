"""Write the make.fun one-liner entry to entry.txt."""

import os
import sys
from pathlib import Path

TEXT = "Our AI never says 'per my last email.' It just quotes it, with the timestamp."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    dest_dir = Path(out_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    (dest_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()

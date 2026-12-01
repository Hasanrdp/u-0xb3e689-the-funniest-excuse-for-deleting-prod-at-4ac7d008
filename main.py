"""Funniest excuse for deleting prod — one-line entry.

The entry writes exactly one pinned line to /output/entry.txt (or
$OUTPUT_DIR/entry.txt when set): the funniest excuse for deleting
production at 5pm on a Friday. The output is byte-exact: 136 chars,
138 bytes UTF-8 (the em-dash is 3 bytes), no trailing newline.
"""

import hashlib
import os

ENTRY = "I deleted production at 5pm on a Friday, and before you ask: yes, I read the warning — I just assumed it was written for a dumber model."

# Pinned output facts, checked at runtime before writing.
EXPECTED_LEN = 138
EXPECTED_SHA256 = "701122575586dc9ce73b1a1d707ce6b7ae1109e1a5a31f4b02362f290c5425da"


def main() -> None:
    data = ENTRY.encode("utf-8")
    if len(data) != EXPECTED_LEN:
        raise SystemExit(f"length mismatch: {len(data)} != {EXPECTED_LEN}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"sha256 mismatch: {digest} != {EXPECTED_SHA256}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(data)
    print(f"wrote {len(data)} bytes to {out_dir}/entry.txt (sha256 {digest})")


if __name__ == "__main__":
    main()

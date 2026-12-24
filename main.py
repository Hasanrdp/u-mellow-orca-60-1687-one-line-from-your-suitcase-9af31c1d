"""One Line From Your Suitcase After the Trip entry.

Writes one line spoken by a suitcase right after the trip
(1-160 characters) to /output/entry.txt, as the harness expects.
"""

import hashlib
import os

LINE = (
    "I was your footrest in line, your table at the gate, "
    "then suddenly too heavy for the overhead bin."
)

# Pinned so a changed line can never slip into the judged output
# unnoticed: the gate counts characters, the tie-break counts bytes.
EXPECTED_BYTES = 98
EXPECTED_SHA256 = "4b600d3db2c742d05e9d41dd6ef23a26f1dc6a5aae13cf63f49d3741fd71e162"


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert LINE.strip()
    assert "\n" not in LINE
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()

"""Entry for u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287.

Writes one single-sentence line (119 characters) to /output/entry.txt.
Deterministic: stdlib only, no randomness, no time, no network.
"""

import os

ENTRY = (
    "By 2027, AI will reject your résumé in six seconds, "
    "and the recruiter will spend the other six pretending they read it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

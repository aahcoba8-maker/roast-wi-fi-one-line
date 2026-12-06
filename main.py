"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single roast line (<=180 chars) to entry.txt.
Deterministic: the same text on every run. Stdlib only.
"""

import os

ROAST = "My router swears the connection is fine and blames my phone, my laptop, my life choices \u2014 then gaslights me with one smug blinking light."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()

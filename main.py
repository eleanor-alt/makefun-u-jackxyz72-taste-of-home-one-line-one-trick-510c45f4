"""Write one home recipe line: a dish and the trick that makes it taste like home."""

import os

ENTRY = (
    "Mom's rendang tastes like home when she keeps frying the coconut paste "
    "in its sizzling oil until it splits and turns glossy mahogany \u2014 Dad "
    "washes one spoon slowly to stay near that toasted smell."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 characters, got {len(text)}"
    assert text.strip(), "entry must not be only white space"
    assert "rendang" in text.lower(), "entry must name the dish"
    assert "frying the coconut paste" in text.lower(), "entry must name the trick"
    assert "until it splits" in text.lower(), "trick needs its concrete endpoint"

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        os.makedirs("./out", exist_ok=True)
        with open("./out/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()

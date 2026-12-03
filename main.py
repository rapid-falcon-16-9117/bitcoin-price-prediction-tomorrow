import os

TEXT = (
    "Bitcoin closes 2026-12-06 at $55,500. Today's -11% flush to $50,855 "
    "\u2014 record ETF outflows and the NSA crypto warning \u2014 left it "
    "oversold at two-year lows. Flushes bounce: half the $9,300 drop "
    "retraced is $55,500. Wrong if it closes under $50,855; broken $60k "
    "caps it."
)


def main():
    # Gate: entry must be 1-280 UTF-8 characters, not only whitespace.
    assert TEXT.strip(), "entry text must not be blank"
    assert 1 <= len(TEXT) <= 280, f"entry is {len(TEXT)} chars, must be 1-280"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

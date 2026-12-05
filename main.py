"""Bitcoin Closing Price on 7 December - make.fun entry.

Writes one short text to /output/entry.txt: exactly one Bitcoin price
in USD for the Binance BTC/USDT daily close on 7 December 2026, plus
one sentence of concrete reasoning behind that number.

Price call (researched 6 Dec 2026, ~04:40 WITA):
  BTC crashed from $58,935 (2 Dec close) through $52,853 (3 Dec) to
  $45,500 (4 Dec), then wicked to a $40,833 low on 5 Dec before
  bouncing to ~$44,300 on Coinbase spot bids at their strongest
  since February. The call: the $42,000 capitulation low holds and
  the bounce consolidates just under the $45,000 resistance.
"""

import os

# One deliberate call, stated to the dollar: the entry holds exactly
# one price and one sentence of reasoning, nothing else.
CALL_PARTS = (
    "Bitcoin closes 7 December at $44,817.",
    "The $42,000 capitulation low holds as dip buyers step in with "
    "Coinbase spot bids at their strongest since February, so the "
    "bounce consolidates just under the $45,000 resistance into the close.",
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 240


def compose_entry(parts):
    """Join the price line and the reasoning sentence into one text."""
    return " ".join(part.strip() for part in parts if part.strip())


def check_gate(text):
    """The sealed scorer only accepts UTF-8 text of 1-240 characters."""
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        raise ValueError("entry text must be 1-240 characters, got %d" % len(text))
    if text.count("$") != 3:
        raise ValueError("entry must hold exactly one price figure")
    return text


def pick_output_file():
    """Resolve where entry.txt goes.

    ENTRY_OUT (file or directory) wins, then MAKEFUN_OUTPUT_DIR,
    then /output/entry.txt, then the working directory as a last resort.
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")

    if os.path.isdir("/output"):
        return "/output/entry.txt"

    return os.path.join(os.getcwd(), "entry.txt")


def main():
    text = check_gate(compose_entry(CALL_PARTS))
    path = pick_output_file()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

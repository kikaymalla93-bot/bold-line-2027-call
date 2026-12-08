"""One bold line on crypto and AI in 2027.

Writes a single prediction to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR (default /output).

The call bets on the legal collision, not the price chart. AI
agents already hold wallets, run treasuries, and promote tokens;
what has not happened yet is one of them launching an asset big
enough that a regulator must name the issuer. The line commits
to a date, a market-cap threshold, and the exact question the
SEC would have to answer, so it can be checked against 2027
as it actually unfolds.
"""

import os

ENTRY = (
    "By Oct 2027 an autonomous AI agent with its own wallet and treasury "
    "will launch a token that tops $10B in market cap, forcing the SEC "
    "to decide whether software can be a securities issuer."
)


def main():
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    ENTRY.encode("ascii")  # fail loudly rather than write non-ASCII
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

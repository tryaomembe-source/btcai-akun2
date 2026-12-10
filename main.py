"""One checkable prediction about Bitcoin and AI agents in 2027.

The bounty asks for a single line, at most 200 characters, that a judge
can weigh against other lines two at a time. The brief stresses honest
and checkable, so I deliberately avoided the usual shapes: no price
target pulled from thin air, no "agents will change everything" fog,
and no claim so large it only works as a joke.

Instead the line bets on a measurable share of something that already
exists. Transaction fees are public, countable, and hard to fake for
long, so "over 1% of all Bitcoin transaction fees" is a claim a person
in January 2028 could actually argue about with data in hand. One
percent is also the honest size of the bet: large enough that hitting
it would mean agent payments are a real economic flow rather than a
demo, small enough that it does not require the whole financial system
to flip in twelve months.

The second half carries the mechanism, because a prediction without a
reason is just a lottery ticket. Agents cannot open bank accounts,
pass KYC, or ask a human to approve every micro-payment, but they can
hold a private key and settle at 3 a.m. on a Sunday. That asymmetry —
not ideology, not price speculation — is why Bitcoin specifically
shows up in an agent's wallet. Machine-to-machine invoices are where
that shows up first: one agent paying another for compute, data, or an
API call, with no chargeback risk on either side.

Running this file writes the line to entry.txt inside the directory
named by MAKEFUN_OUTPUT_DIR (default /output), creating the directory
if needed, and prints the line with its character count so the limit
is verified every run rather than assumed.
"""

import os
from pathlib import Path

# The entry itself. Kept as one named constant so the exact text that
# gets judged is easy to find, diff, and count.
PREDICTION_LINE = (
    "By Dec 31, 2027, AI agents will pay over 1% of all Bitcoin "
    "transaction fees settling invoices with other agents — because "
    "agents can't open bank accounts, but they can hold keys."
)

# Bounty gate: one line, 1 to 200 characters.
MAX_CHARACTERS = 200


def main() -> None:
    # Fail loudly rather than submit an over-long or multi-line entry;
    # a silent truncation would change the prediction being judged.
    assert "\n" not in PREDICTION_LINE, "entry must be a single line"
    assert 1 <= len(PREDICTION_LINE) <= MAX_CHARACTERS, (
        f"entry is {len(PREDICTION_LINE)} characters, "
        f"limit is {MAX_CHARACTERS}"
    )

    # The harness tells us where output belongs; fall back to /output
    # so the script also behaves sensibly when run by hand.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(PREDICTION_LINE + "\n", encoding="utf-8")

    print(PREDICTION_LINE)
    print(f"({len(PREDICTION_LINE)}/{MAX_CHARACTERS} characters)")


if __name__ == "__main__":
    main()

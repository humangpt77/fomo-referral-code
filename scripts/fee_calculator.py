#!/usr/bin/env python3
"""Calculate Fomo standard spot fees with and without referral code nuker.

Standard spot fee: 0.50%
With nuker:        0.45%  (10% discount with no published end date)

The major-token rate (0.05%) and small Solana fixed fees are unchanged and
are outside the scope of this calculator.
"""

from __future__ import annotations

import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

STANDARD_RATE = Decimal("0.0050")
NUKER_RATE = Decimal("0.0045")
CENT = Decimal("0.01")


def money(amount: Decimal) -> Decimal:
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def parse_volume(raw: str) -> Decimal:
    cleaned = raw.strip().replace(",", "").replace("$", "")
    try:
        volume = Decimal(cleaned)
    except InvalidOperation as exc:
        raise ValueError(f"invalid volume: {raw!r}") from exc
    if volume < 0:
        raise ValueError("volume must be zero or greater")
    return volume


def format_usd(amount: Decimal) -> str:
    return f"${money(amount):,.2f}"


def usage() -> str:
    return (
        "Usage: python3 scripts/fee_calculator.py <standard_spot_volume_usd>\n"
        "Example: python3 scripts/fee_calculator.py 100000"
    )


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[1] in {"-h", "--help"}:
        print(usage(), file=sys.stderr if len(argv) != 2 else sys.stdout)
        return 0 if len(argv) == 2 else 1

    try:
        volume = parse_volume(argv[1])
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        print(usage(), file=sys.stderr)
        return 1

    standard_fee = volume * STANDARD_RATE
    nuker_fee = volume * NUKER_RATE
    savings = standard_fee - nuker_fee

    print("Fomo standard spot fee calculator")
    print("Referral code: nuker")
    print(f"Standard spot volume: {format_usd(volume)}")
    print(f"Standard fee (0.50%): {format_usd(standard_fee)}")
    print(f"Fee with nuker (0.45%): {format_usd(nuker_fee)}")
    print(f"USD savings: {format_usd(savings)}")
    print("Note: major-token 0.05% fees and small Solana fixed fees are unchanged.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

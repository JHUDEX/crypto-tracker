"""crypto-tracker starter module.

Read-only by design: this code observes markets and reports.
It never moves funds. Any future transaction feature needs a
full preview and explicit confirmation before execution.
"""

from dataclasses import dataclass


@dataclass
class Level:
    """A price level worth watching."""

    symbol: str
    price: float
    note: str = ""


WATCH_LEVELS = [
    Level("BTC", 50000, "psychological level, reclaimed 2026-12-31"),
    Level("BTC", 51000, "next resistance above 50k"),
    Level("BTC", 48000, "support below the whipsaw range"),
]


def describe(level: Level) -> str:
    return f"{level.symbol} @ ${level.price:,.0f} — {level.note}"


if __name__ == "__main__":
    for level in WATCH_LEVELS:
        print(describe(level))

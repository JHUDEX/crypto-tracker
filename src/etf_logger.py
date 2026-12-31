"""ETF flow logger for crypto-tracker.

Appends one dated line per US session to notes/etf-flows.md:
BTC ETF net flow, IBIT's own figure, ETH ETF net flow, and source.

Read-only market data only. This never trades and never moves funds.

Usage:
    python -m src.etf_logger --date 2026-12-30 --btc 53.2 --ibit -8.7 \
        --eth 21.9 --source "Farside Investors"

Amounts are USD millions; negative means net outflow.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

NOTES_FILE = Path(__file__).resolve().parent.parent / "notes" / "etf-flows.md"

HEADER = """# ETF flows

- One line per US session: date, BTC ETF net flow, IBIT net flow, ETH ETF net flow, source.
- Amounts are USD millions; negative means net outflow.
- Only figures a source actually states are recorded; preliminary prints are marked as such.
"""


@dataclass
class FlowPrint:
    date: str
    btc_musd: float
    ibit_musd: float | None
    eth_musd: float | None
    source: str
    preliminary: bool = False

    def to_line(self) -> str:
        def fmt(value: float | None) -> str:
            if value is None:
                return "n/a"
            sign = "+" if value > 0 else ""
            return f"{sign}{value:,.1f}"

        kind = " (preliminary)" if self.preliminary else ""
        return (
            f"- {self.date}: BTC ETFs {fmt(self.btc_musd)}M, "
            f"IBIT {fmt(self.ibit_musd)}M, ETH ETFs {fmt(self.eth_musd)}M "
            f"({self.source}){kind}."
        )


def append_print(flow: FlowPrint, path: Path = NOTES_FILE) -> str:
    """Append a print unless that date is already logged. Returns the line."""
    line = flow.to_line()
    existing = path.read_text() if path.exists() else HEADER
    if any(l.startswith(f"- {flow.date}:") for l in existing.splitlines()):
        raise ValueError(f"{flow.date} is already logged; not appending a duplicate")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(existing.rstrip("\n") + "\n" + line + "\n")
    return line


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", required=True, help="Session date, YYYY-MM-DD")
    parser.add_argument("--btc", required=True, type=float, help="BTC ETF net flow, USD millions")
    parser.add_argument("--ibit", type=float, default=None, help="IBIT net flow, USD millions")
    parser.add_argument("--eth", type=float, default=None, help="ETH ETF net flow, USD millions")
    parser.add_argument("--source", default="Farside Investors")
    parser.add_argument("--preliminary", action="store_true")
    args = parser.parse_args()

    flow = FlowPrint(args.date, args.btc, args.ibit, args.eth, args.source, args.preliminary)
    print(append_print(flow))


if __name__ == "__main__":
    main()

from __future__ import annotations

from .book import OrderBook
from .portfolio import Portfolio


class NaiveAgent:
    """Baseline: fixed spread around mid, fixed size, no risk control."""

    def __init__(self, half_spread: int = 2, qty: int = 2) -> None:
        self.hs = half_spread
        self.qty = qty

    def quote(self, t: int, book: OrderBook, pf: Portfolio) -> list:
        m = book.mid()
        if m is None:
            return []
        bid = int(round(m - self.hs))
        ask = int(round(m + self.hs))
        if bid >= ask:
            ask = bid + 1
        return [("B", bid, self.qty), ("S", ask, self.qty)]
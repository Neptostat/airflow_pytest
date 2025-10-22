from __future__ import annotations
from typing import Iterable, List

def clean_prices(raw: Iterable[float | int | None]) -> List[float]:
    """Remove None/negatives and coerce to float."""
    cleaned = []
    for v in raw:
        if v is None:
            continue
        v = float(v)
        if v >= 0:
            cleaned.append(v)
    return cleaned

def avg_price(values: Iterable[float]) -> float:
    vals = list(values)
    if not vals:
        raise ValueError("No values to average")
    return sum(vals) / len(vals)

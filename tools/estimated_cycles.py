"""Frequency-based cycle estimates, distinct from hardware measurements."""
from decimal import Decimal, ROUND_HALF_UP


def estimated_cycles(us, frequency):
    if us in ("", None) or frequency is None:
        return ""
    value = Decimal(us)
    if not value.is_finite() or value < 0:
        raise ValueError(f"Invalid cycle estimation time: {us}")
    value = value.quantize(Decimal("0.000001"))
    return str((value * frequency * 1000).quantize(Decimal("1"), rounding=ROUND_HALF_UP))

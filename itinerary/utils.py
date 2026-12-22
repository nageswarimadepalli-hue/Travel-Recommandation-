
from decimal import Decimal, InvalidOperation

# Example conversion rate
USD_TO_INR_RATE = Decimal("83")


def usd_to_inr(value):
    """Convert USD amount to INR."""
    try:
        amount = Decimal(str(value))
        return (amount * USD_TO_INR_RATE).quantize(Decimal("0.01"))
    except (InvalidOperation, TypeError, ValueError):
        return Decimal("0.00")


def format_inr(value):
    """Format amount using Indian number grouping."""
    amount = Decimal(str(value)).quantize(Decimal("0.01"))
    integer_part, decimal_part = f"{amount:.2f}".split(".")

    if len(integer_part) > 3:
        last_three = integer_part[-3:]
        remaining = integer_part[:-3]
        groups = []

        while remaining:
            groups.insert(0, remaining[-2:])
            remaining = remaining[:-2]

        integer_part = ",".join(groups + [last_three])

    return f"₹{integer_part}.{decimal_part}"

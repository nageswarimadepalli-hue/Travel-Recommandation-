"""Centralised currency conversion utilities.

All apps should import the conversion functions from here to guarantee a single
exchange-rate source and formatting style.
"""

from decimal import Decimal, InvalidOperation

# Configurable exchange rate USD → INR
USD_TO_INR_RATE = Decimal('83')  # Adjust as needed.

def usd_to_inr(value):
    """Convert a numeric USD amount to INR (Decimal).

    Returns Decimal('0.00') for invalid inputs.
    """
    try:
        amount = Decimal(str(value))
        return (amount * USD_TO_INR_RATE).quantize(Decimal('0.01'))
    except (InvalidOperation, TypeError, ValueError):
        return Decimal('0.00')

# Backward‑compatible alias
to_inr = usd_to_inr

def format_inr(value):
    """Format a numeric value as an Indian‑rupee string with grouping.

    Accepts either a raw numeric value (assumed USD) or a Decimal already in INR.
    Returns a string like "₹1,23,456.78".
    """
    if isinstance(value, Decimal):
        amount = value
    else:
        amount = usd_to_inr(value)
    amount = amount.quantize(Decimal('0.01'))
    integer_part, fractional = f"{amount:.2f}".split('.')
    if len(integer_part) > 3:
        last_three = integer_part[-3:]
        remaining = integer_part[:-3]
        groups = []
        while remaining:
            groups.insert(0, remaining[-2:])
            remaining = remaining[:-2]
        integer_part = ','.join(groups + [last_three])
    return f"₹{integer_part}.{fractional}"

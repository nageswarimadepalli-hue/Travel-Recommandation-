from django import template
from core.currency import format_inr, to_inr
from decimal import Decimal

register = template.Library()

@register.filter(name='inr')
def inr(value):
    """Format a numeric value as INR string.
    - If the value is already a formatted string containing the rupee symbol, return it unchanged.
    - Handles None, empty, Decimal, int, float, and invalid inputs safely.
    """
    if value is None:
        return ''
    if isinstance(value, str) and '₹' in value:
        return value
    try:
        # Convert to Decimal first (supports int/float/Decimal)
        dec = Decimal(str(value))
    except Exception:
        return ''
    return format_inr(dec)

@register.filter(name='raw_inr')
def raw_inr(value):
    """Return the numeric INR amount (Decimal) without formatting.
    Useful for arithmetic inside templates.
    """
    if isinstance(value, str) and '₹' in value:
        cleaned = value.replace('₹', '').replace(',', '')
        try:
            return Decimal(cleaned)
        except Exception:
            return Decimal('0')
    try:
        return to_inr(value)
    except Exception:
        return Decimal('0')

from core.currency import format_inr, to_inr
from decimal import Decimal

register = template.Library()

@register.filter
def inr(value):
    """Format a numeric value (assumed USD) as INR string.
    If the value already contains the rupee symbol, it is returned unchanged.
    """
    if isinstance(value, str) and "₹" in value:
        return value
    return format_inr(value)

@register.filter
def raw_inr(value):
    """Return the numeric INR amount (Decimal) without formatting.
    Useful when calculations are needed inside a template.
    """
    if isinstance(value, str) and "₹" in value:
        cleaned = value.replace("₹", "").replace(",", "")
        try:
            return Decimal(cleaned)
        except Exception:
            return Decimal("0")
    return to_inr(value)

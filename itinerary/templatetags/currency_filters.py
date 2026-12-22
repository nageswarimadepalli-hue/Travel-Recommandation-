from django import template
from decimal import InvalidOperation
from core.currency import usd_to_inr, format_inr

register = template.Library()

@register.filter(name='inr')
def inr(value):
    """Format a value (assumed already in INR) as a rupee string.

    Handles None/empty strings and already‑formatted values gracefully.
    """
    if value in (None, ''):
        return ''
    if isinstance(value, str) and '₹' in value:
        return value
    try:
        return format_inr(value)
    except (InvalidOperation, TypeError, ValueError):
        return '₹0.00'

@register.filter(name='usd_to_inr')
def usd_to_inr_filter(value):
    """Convert a raw USD amount to INR and format it.

    Used where the source data is still in USD.
    """
    if value in (None, ''):
        return ''
    try:
        return format_inr(usd_to_inr(value))
    except (InvalidOperation, TypeError, ValueError):
        return '₹0.00'

@register.filter(name='usd_to_inr_display')
def usd_to_inr_display(value):
    """Alias for `usd_to_inr` filter for backward compatibility.
    Converts USD to INR and formats the result.
    """
    if value in (None, ''):
        return ''
    try:
        return format_inr(usd_to_inr(value))
    except (InvalidOperation, TypeError, ValueError):
        return '₹0.00'

"""Context processors for global currency settings.

Add ``'core.context_processors.currency'`` to ``TEMPLATES[0]['OPTIONS']['context_processors']``
so every template gets ``CURRENCY_CODE``, ``CURRENCY_SYMBOL`` and ``USD_TO_INR_RATE``.
"""

from django.conf import settings

def currency(request):
    return {
        "CURRENCY_CODE": getattr(settings, "CURRENCY_CODE", "INR"),
        "CURRENCY_SYMBOL": getattr(settings, "CURRENCY_SYMBOL", "₹"),
        "USD_TO_INR_RATE": getattr(settings, "USD_TO_INR_RATE", None),
    }

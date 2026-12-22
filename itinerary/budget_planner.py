
from decimal import Decimal, ROUND_HALF_UP

from .utils import usd_to_inr


ZERO = Decimal("0.00")
TWO_PLACES = Decimal("0.01")


def money(value):
    """Convert a numeric value safely to Decimal."""
    if value is None:
        return ZERO
    return Decimal(str(value))


def round_money(value):
    """Round a monetary value to two decimal places."""
    return money(value).quantize(
        TWO_PLACES,
        rounding=ROUND_HALF_UP,
    )


def calculate_detailed_budget(trip):
    """
    Calculate trip expenses, per-person costs, daily averages,
    budget comparison, and savings suggestions.

    All monetary values in this function are calculated in INR.
    USD conversion is applied only to hardcoded estimates that
    are explicitly denominated in USD.
    """
    num_travelers = max(1, int(trip.num_travelers or 1))
    total_days = max(1, int(trip.total_days or 1))
    currency = "INR"

    # 1. Intercity transportation estimates (original rates in USD)
    transport_rates = {
        "Flight": usd_to_inr(300.0),
        "Train": usd_to_inr(80.0),
        "Bus": usd_to_inr(40.0),
        "Private Car": usd_to_inr(150.0),
        "Bike":usd_to_inr(350.0),
    }

    default_transport = usd_to_inr(150.0)

    per_person_intercity = money(
        transport_rates.get(
            trip.transport_preference,
            default_transport,
        )
    )

    total_intercity_transport = (
        per_person_intercity * num_travelers
    )

    # 2. Accommodation estimates (original rates in USD per room/night)
    rooms_needed = (num_travelers + 1) // 2

    hotel_nightly_rates = {
        "Hostel": 30.0,
        "3-Star Hotel": 75.0,
        "4-Star/Resort": 150.0,
        "5-Star Luxury": 320.0,
    }

    nightly_room_rate = money(
        usd_to_inr(
            hotel_nightly_rates.get(
                trip.accommodation_category,
                75.0,
            )
        )
    )

    total_accommodation = (
        nightly_room_rate
        * rooms_needed
        * max(1, total_days - 1)
    )

    # 3. Attraction fees and local transportation.
    # Treat database item prices as already being in the trip currency.
    total_entry_fees = ZERO
    total_local_transit = ZERO

    for day in trip.days.all():
        for item in day.items.all():
            total_entry_fees += (
                money(item.estimated_entry_cost)
                * num_travelers
            )
            total_local_transit += (
                money(item.estimated_transport_cost)
                * num_travelers
            )

    # Fallback estimates are originally in USD; convert once to INR.
    if total_entry_fees == ZERO:
        total_entry_fees = (
            money(usd_to_inr(25.0))
            * total_days
            * num_travelers
        )

    if total_local_transit == ZERO:
        total_local_transit = (
            money(usd_to_inr(15.0))
            * total_days
            * num_travelers
        )

    # 4. Food and dining estimates (original rates in USD/person/day)
    food_daily_rates = {
        "Hostel": 25.0,
        "Local Specialities": 35.0,
        "Fine Dining": 80.0,
        "Vegetarian": 30.0,
        "Vegan": 30.0,
        "Halal": 35.0,
        "Anything": 35.0,
    }

    food_per_day = money(
        usd_to_inr(
            food_daily_rates.get(
                trip.food_preference,
                35.0,
            )
        )
    )

    total_food = (
        food_per_day
        * total_days
        * num_travelers
    )

    # 5. Visa and insurance estimates (originally in USD/person)
    dest_countries = set(
        trip.destination_cities.values_list(
            "country__name",
            flat=True,
        )
    )

    origin_country = (trip.origin_country or "").strip().casefold()

    is_international = any(
        (country or "").strip().casefold() != origin_country
        for country in dest_countries
    )

    visa_insurance_per_person = (
        money(usd_to_inr(60.0))
        if is_international
        else ZERO
    )

    total_visa_insurance = (
        visa_insurance_per_person * num_travelers
    )

    # 6. Total trip cost (all values are Decimal in INR)
    grand_total = (
        total_intercity_transport
        + total_accommodation
        + total_food
        + total_entry_fees
        + total_local_transit
        + total_visa_insurance
    )

    # 7. Per-person and daily calculations
    per_person_total = grand_total / Decimal(num_travelers)
    per_day_total = grand_total / Decimal(total_days)
    per_person_per_day = (
        per_person_total / Decimal(total_days)
    )

    # 8. Compare against the target budget.
    # Assumption: trip.total_budget is already stored in INR.
    target_budget = money(trip.total_budget)
    budget_diff = target_budget - grand_total
    is_within_budget = budget_diff >= ZERO

    # 9. Savings suggestions
    savings_tips = []

    if not is_within_budget:
        if trip.accommodation_category in [
            "4-Star/Resort",
            "5-Star Luxury",
        ]:
            savings_tips.append(
                "Switch to a 3-Star Hotel to reduce accommodation costs."
            )

        if trip.transport_preference == "Flight":
            savings_tips.append(
                "Consider train or bus travel between nearby cities."
            )

        savings_tips.append(
            "Look for attraction combo passes or free museum days."
        )
        savings_tips.append(
            "Try local food stalls and night markets."
        )
    else:
        savings_tips.append(
            "Your trip is within budget. You have room for extra activities."
        )

    # 10. Return the existing structure for compatibility with templates.
    breakdown = [
        (
            "Intercity Transport / Flights",
            total_intercity_transport,
            "bi-airplane",
        ),
        (
            "Accommodation",
            total_accommodation,
            "bi-building",
        ),
        (
            "Food & Meals",
            total_food,
            "bi-cup-hot",
        ),
        (
            "Attraction Tickets",
            total_entry_fees,
            "bi-ticket-perforated",
        ),
        (
            "Local Transfers & Taxis",
            total_local_transit,
            "bi-taxi-front",
        ),
        (
            "Visa & Travel Insurance",
            total_visa_insurance,
            "bi-passport",
        ),
    ]

    return {
        "grand_total": round_money(grand_total),
        "per_person_total": round_money(per_person_total),
        "per_day_total": round_money(per_day_total),
        "per_person_per_day": round_money(per_person_per_day),
        "target_budget": round_money(target_budget),
        "budget_diff": round_money(abs(budget_diff)),
        "is_within_budget": is_within_budget,
        "currency": currency,
        "num_travelers": num_travelers,
        "total_days": total_days,
        "is_international": is_international,
        "breakdown": [
            {
                "category": category,
                "total": round_money(total),
                "per_person": round_money(
                    total / Decimal(num_travelers)
                ),
                "icon": icon,
            }
            for category, total, icon in breakdown
        ],
        "savings_tips": savings_tips,
    }
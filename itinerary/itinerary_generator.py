from datetime import timedelta
from decimal import Decimal
from itinerary.models import SavedTrip, ItineraryDay, ItineraryItem
from destinations.models import City, TouristAttraction
from recommendations.recommender import recommend_attractions
from .utils import usd_to_inr


def generate_trip_itinerary(user=None, session_key=None, title=None,
                            origin_country="India", origin_city="Visakhapatnam",
                            city_ids=None, start_date=None, total_days=3,
                            num_travelers=1, travel_type="Balanced", travel_pace="Balanced",
                            transport_preference="Flight", accommodation_category="3-Star Hotel",
                            food_preference="Local Specialities", selected_interests=None,
                            total_budget=1000.00, currency="USD"):
    """
    Generates a full day-by-day trip itinerary with realistic pacing,
    sensible attraction ordering, meal breaks, and itemized cost estimates.
    """
    selected_interests = selected_interests or []
    cities = list(City.objects.filter(id__in=city_ids).select_related('country')) if city_ids else []

    if not cities:
        # Default fallback if no city selected
        cities = list(City.objects.all()[:1])

    if not title:
        city_names = ", ".join([c.name for c in cities])
        title = f"{total_days}-Day Trip to {city_names}"

    # Calculate end date if start date provided
    end_date = None
    if start_date:
        end_date = start_date + timedelta(days=total_days - 1)

    # 1. Create SavedTrip object
    trip = SavedTrip.objects.create(
        user=user if user and user.is_authenticated else None,
        session_key=session_key,
        title=title,
        origin_country=origin_country,
        origin_city=origin_city,
        start_date=start_date,
        end_date=end_date,
        total_days=total_days,
        num_travelers=num_travelers,
        travel_type=travel_type,
        travel_pace=travel_pace,
        transport_preference=transport_preference,
        accommodation_category=accommodation_category,
        food_preference=food_preference,
        selected_interests=selected_interests,
        total_budget=Decimal(str(total_budget)),
        currency=currency
    )
    trip.destination_cities.set(cities)

    # Determine places per day based on pacing
    if travel_pace == 'Relaxed':
        places_per_day = 2
    elif travel_pace == 'Busy':
        places_per_day = 5
    else:
        places_per_day = 3

    # 2. Fetch recommended attractions for the trip's cities
    recommended = recommend_attractions(
        cities=cities,
        interests=selected_interests,
        travel_style=travel_type,
        limit=total_days * places_per_day + 10
    )

    available_attractions = [r['attraction'] for r in recommended]

    # Distribute days among cities
    days_per_city = max(1, total_days // len(cities))

    total_estimated_trip_cost = Decimal('0.0')

    # Accommodation cost estimate per night based on category
    hotel_rates = {
        'Hostel': usd_to_inr(25.0),
        '3-Star Hotel': usd_to_inr(65.0),
        '4-Star/Resort': usd_to_inr(130.0),
        '5-Star Luxury': usd_to_inr(280.0)
    }
    daily_hotel_cost = hotel_rates.get(accommodation_category, Decimal('65.00'))

    attr_index = 0

    for day_num in range(1, total_days + 1):
        # Determine current city for day
        current_city_idx = min((day_num - 1) // days_per_city, len(cities) - 1)
        current_city = cities[current_city_idx]

        day_date = (start_date + timedelta(days=day_num - 1)) if start_date else None
        
        # Day title
        is_transfer_day = (day_num > 1 and (day_num - 1) % days_per_city == 0 and current_city_idx > 0)
        if is_transfer_day:
            day_title = f"Transfer to {current_city.name} & City Exploration"
        else:
            day_title = f"Discover {current_city.name}"

        day_obj = ItineraryDay.objects.create(
            trip=trip,
            day_number=day_num,
            date=day_date,
            title=day_title,
            summary=f"Enjoy sightseeing, cultural landmarks, and local cuisine in {current_city.name}."
        )

        sequence = 1
        daily_cost = daily_hotel_cost

        # Morning Item (09:00 AM)
        if attr_index < len(available_attractions):
            attr = available_attractions[attr_index]
            attr_index += 1
            entry_cost = Decimal(str(attr.entry_fee))
            daily_cost += entry_cost + Decimal('10.00')
            ItineraryItem.objects.create(
                day=day_obj,
                attraction=attr,
                time_slot='Morning',
                start_time='09:00 AM',
                duration_hours=attr.estimated_duration_hours or 2.0,
                sequence_order=sequence,
                transport_mode='Metro / Taxi',
                estimated_transport_cost=Decimal('10.00'),
                estimated_entry_cost=Decimal(str(entry_cost)),
                activity_description=f"Visit {attr.name}. {attr.description[:120]}...",
                notes=f"Best visited in the morning. Category: {attr.category.name if attr.category else 'Attraction'}"
            )
            sequence += 1

        # Lunch Break (12:30 PM)
        ItineraryItem.objects.create(
            day=day_obj,
            attraction=None,
            custom_title=f"Lunch at Local {current_city.name} Eatery",
            time_slot='Afternoon',
            start_time='12:30 PM',
            duration_hours=1.0,
            sequence_order=sequence,
            transport_mode='Walking',
            estimated_transport_cost=Decimal('0.00'),
            estimated_entry_cost=Decimal('20.00'),
            activity_description=f"Savor authentic {food_preference} dining experiences near city center.",
            notes="Meal cost included in daily dining estimate."
        )
        sequence += 1
        daily_cost += Decimal('20.00')

        # Afternoon Item (02:00 PM)
        if attr_index < len(available_attractions) and places_per_day >= 2:
            attr = available_attractions[attr_index]
            attr_index += 1
            entry_cost = Decimal(str(attr.entry_fee))
            daily_cost += entry_cost + Decimal('10.00')
            ItineraryItem.objects.create(
                day=day_obj,
                attraction=attr,
                time_slot='Afternoon',
                start_time='02:00 PM',
                duration_hours=attr.estimated_duration_hours or 2.5,
                sequence_order=sequence,
                transport_mode='Local Transit',
                estimated_transport_cost=Decimal('10.00'),
                estimated_entry_cost=Decimal(str(entry_cost)),
                activity_description=f"Explore {attr.name}. {attr.description[:120]}...",
                notes=f"Rating: {attr.rating}⭐. Opening hours: {attr.opening_hours}"
            )
            sequence += 1

        # Evening Item (05:30 PM)
        if attr_index < len(available_attractions) and places_per_day >= 3:
            attr = available_attractions[attr_index]
            attr_index += 1
            entry_cost = Decimal(str(attr.entry_fee))
            daily_cost += entry_cost + Decimal('15.00')
            ItineraryItem.objects.create(
                day=day_obj,
                attraction=attr,
                time_slot='Evening',
                start_time='05:30 PM',
                duration_hours=attr.estimated_duration_hours or 2.0,
                sequence_order=sequence,
                transport_mode='Taxi / Walking',
                estimated_transport_cost=Decimal('15.00'),
                estimated_entry_cost=Decimal(str(entry_cost)),
                activity_description=f"Evening experience at {attr.name}. Enjoy sunset views and local ambiance.",
                notes=f"Nearby attractions available for evening strolls."
            )
            sequence += 1

        # Dinner & Leisure (08:00 PM)
        ItineraryItem.objects.create(
            day=day_obj,
            attraction=None,
            custom_title=f"Dinner & Evening Stroll in {current_city.name}",
            time_slot='Evening',
            start_time='08:00 PM',
            duration_hours=2.0,
            sequence_order=sequence,
            transport_mode='Walking',
            estimated_transport_cost=Decimal('0.00'),
            estimated_entry_cost=Decimal('25.00'),
            activity_description="Relax at a recommended restaurant or explore vibrant night markets.",
            notes="Rest and prepare for tomorrow's journey."
        )
        daily_cost += Decimal('25.00')

        day_obj.daily_budget_estimate = Decimal(str(round(daily_cost, 2)))
        day_obj.save()

        total_estimated_trip_cost += daily_cost

    # Transport / flight base cost per traveler
    flight_base = Decimal('250.00') if transport_preference == 'Flight' else Decimal('100.00')
    total_estimated_trip_cost += flight_base * num_travelers

    trip.estimated_cost = Decimal(str(round(total_estimated_trip_cost, 2)))
    trip.save()

    return trip

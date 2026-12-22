from datetime import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from django.views.decorators.http import require_POST
from destinations.models import Country, City, TouristAttraction
from itinerary.models import SavedTrip, ItineraryDay, ItineraryItem
from itinerary.itinerary_generator import generate_trip_itinerary
from itinerary.budget_planner import calculate_detailed_budget


def plan_trip_view(request):
    """Trip Planning Wizard View"""
    if request.method == 'POST':
        origin_country = request.POST.get('origin_country', 'India')
        origin_city = request.POST.get('origin_city', 'Visakhapatnam')
        dest_country_id = request.POST.get('dest_country')
        city_ids = request.POST.getlist('dest_cities')
        
        start_date_str = request.POST.get('start_date')
        total_days = int(request.POST.get('total_days', 3))
        num_travelers = int(request.POST.get('num_travelers', 1))
        
        travel_type = request.POST.get('travel_type', 'Balanced')
        travel_pace = request.POST.get('travel_pace', 'Balanced')
        transport_pref = request.POST.get('transport_preference', 'Flight')
        accom_cat = request.POST.get('accommodation_category', '3-Star Hotel')
        food_pref = request.POST.get('food_preference', 'Local Specialities')
        selected_interests = request.POST.getlist('interests')
        
        total_budget = float(request.POST.get('total_budget', 1000.00))
        currency = request.POST.get('currency', 'INR')
        title = request.POST.get('title', '').strip()

        start_date = None
        if start_date_str:
            try:
                start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date()
            except ValueError:
                pass

        if not city_ids and dest_country_id:
            city_ids = list(City.objects.filter(country_id=dest_country_id).values_list('id', flat=True))

        # Guarantee session key for guest users
        if not request.session.session_key:
            request.session.create()
        session_key = request.session.session_key

        trip = generate_trip_itinerary(
            user=request.user,
            session_key=session_key,
            title=title,
            origin_country=origin_country,
            origin_city=origin_city,
            city_ids=city_ids,
            start_date=start_date,
            total_days=total_days,
            num_travelers=num_travelers,
            travel_type=travel_type,
            travel_pace=travel_pace,
            transport_preference=transport_pref,
            accommodation_category=accom_cat,
            food_preference=food_pref,
            selected_interests=selected_interests,
            total_budget=total_budget,
            currency=currency
        )

        messages.success(request, f"Hooray! Your {trip.total_days}-Day itinerary has been generated successfully!")
        return redirect('itinerary:itinerary_detail', pk=trip.pk)

    countries = Country.objects.all()
    cities = City.objects.select_related('country').all()
    interests_options = [
        "Beaches", "Mountains", "History", "Culture", "Food", 
        "Shopping", "Adventure", "Nature", "Family", "Nightlife"
    ]

    context = {
        'countries': countries,
        'cities': cities,
        'interests_options': interests_options,
    }
    return render(request, 'itinerary/plan_trip.html', context)


def itinerary_detail_view(request, pk):
    """Day-by-day itinerary detail schedule view"""
    trip = get_object_or_404(SavedTrip.objects.prefetch_related('days__items__attraction', 'destination_cities'), pk=pk)
    budget_info = calculate_detailed_budget(trip)

    context = {
        'trip': trip,
        'budget_info': budget_info,
    }
    return render(request, 'itinerary/itinerary_detail.html', context)


def budget_detail_view(request, pk):
    """Group Travel & Budget breakdown page"""
    trip = get_object_or_404(SavedTrip, pk=pk)
    budget_info = calculate_detailed_budget(trip)

    context = {
        'trip': trip,
        'budget_info': budget_info,
    }
    return render(request, 'itinerary/budget_detail.html', context)


def saved_trips_view(request):
    """View list of saved trips for current user or session"""
    if request.user.is_authenticated:
        trips = SavedTrip.objects.filter(user=request.user)
    else:
        session_key = request.session.session_key
        trips = SavedTrip.objects.filter(session_key=session_key) if session_key else SavedTrip.objects.none()

    context = {
        'trips': trips,
    }
    return render(request, 'itinerary/saved_trips.html', context)


@require_POST
def delete_itinerary_item(request, item_id):
    """AJAX view to remove an item from itinerary day schedule"""
    item = get_object_or_404(ItineraryItem, pk=item_id)
    day = item.day
    item.delete()
    return JsonResponse({'status': 'success', 'day_id': day.id})

from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.management import call_command
from destinations.models import Country, City, TouristAttraction, Continent, AttractionCategory
from itinerary.models import SavedTrip
from users.models import UserProfile
from ontology.ontology_manager import get_ontology_manager


def dashboard_view(request):
    """Admin dashboard overview and management control panel"""
    country_count = Country.objects.count()
    city_count = City.objects.count()
    attraction_count = TouristAttraction.objects.count()
    trip_count = SavedTrip.objects.count()
    user_count = UserProfile.objects.count()

    ontology = get_ontology_manager()
    triple_count = len(ontology.graph)

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'seed_data':
            call_command('seed_destinations')
            messages.success(request, "Database seeded with destination data!")
        elif action == 'sync_ontology':
            ontology.sync_database_to_graph()
            messages.success(request, f"Ontology graph synchronized! Total RDF triples: {len(ontology.graph)}")
        return redirect('admin_panel:dashboard')

    recent_trips = SavedTrip.objects.select_related('user')[:5]
    top_cities = City.objects.filter(is_popular=True)[:6]

    context = {
        'country_count': country_count,
        'city_count': city_count,
        'attraction_count': attraction_count,
        'trip_count': trip_count,
        'user_count': user_count,
        'triple_count': triple_count,
        'recent_trips': recent_trips,
        'top_cities': top_cities,
    }
    return render(request, 'admin_panel/dashboard.html', context)

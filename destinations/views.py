from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.http import JsonResponse
from destinations.models import Continent, Country, Region, City, AttractionCategory, TouristAttraction
from recommendations.recommender import recommend_cities, recommend_attractions


def home_view(request):
    """Home page view with hero banner, popular destinations, continent explorer, and recommendation previews"""
    popular_countries = Country.objects.filter(is_popular=True)[:6]
    popular_cities = City.objects.filter(is_popular=True).select_related('country')[:8]
    continents = Continent.objects.all()
    categories = AttractionCategory.objects.all()[:8]
    top_attractions = TouristAttraction.objects.select_related('city', 'category')[:6]

    context = {
        'popular_countries': popular_countries,
        'popular_cities': popular_cities,
        'continents': continents,
        'categories': categories,
        'top_attractions': top_attractions,
    }
    return render(request, 'home.html', context)


def country_list_view(request):
    """Explore Countries view with search and continent filter"""
    query = request.GET.get('q', '').strip()
    continent_id = request.GET.get('continent', '')

    countries = Country.objects.select_related('continent').all()

    if query:
        countries = countries.filter(name__icontains=query)
    if continent_id:
        countries = countries.filter(continent_id=continent_id)

    paginator = Paginator(countries, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    continents = Continent.objects.all()

    context = {
        'page_obj': page_obj,
        'continents': continents,
        'query': query,
        'selected_continent': continent_id,
    }
    return render(request, 'destinations/countries.html', context)


def city_list_view(request):
    """Explore Cities view with multi-dimensional filtering, search, and pagination"""
    query = request.GET.get('q', '').strip()
    country_id = request.GET.get('country', '')
    budget_filter = request.GET.get('budget', '')

    cities = City.objects.select_related('country', 'country__continent').all()

    if query:
        cities = cities.filter(name__icontains=query)
    if country_id:
        cities = cities.filter(country_id=country_id)
    if budget_filter == 'low':
        cities = cities.filter(avg_daily_budget__lte=60.00)
    elif budget_filter == 'medium':
        cities = cities.filter(avg_daily_budget__gt=60.00, avg_daily_budget__lte=120.00)
    elif budget_filter == 'high':
        cities = cities.filter(avg_daily_budget__gt=120.00)

    paginator = Paginator(cities, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    countries = Country.objects.all()

    context = {
        'page_obj': page_obj,
        'countries': countries,
        'query': query,
        'selected_country': country_id,
        'selected_budget': budget_filter,
    }
    return render(request, 'destinations/cities.html', context)


def city_detail_view(request, pk):
    """City detail page showing overview, attractions, weather, and map info"""
    city = get_object_or_404(City.objects.select_related('country', 'country__continent'), pk=pk)
    # Base queryset of attractions
    attractions_qs = city.attractions.select_related('category').all()
    categories = AttractionCategory.objects.all()

    category_id = request.GET.get('category')
    if category_id:
        attractions_qs = attractions_qs.filter(category_id=category_id)

    # Pagination – 12 attractions per page
    paginator = Paginator(attractions_qs, 12)
    page_number = request.GET.get('page')
    attractions_page = paginator.get_page(page_number)

    context = {
        'city': city,
        'attractions': attractions_page,
        'categories': categories,
        'selected_category': category_id,
        'page_obj': attractions_page,
    }
    return render(request, 'destinations/city_detail.html', context)


def attraction_detail_view(request, pk):
    """Attraction detail page showing full specs, entry fee, opening hours, nearby spots"""
    attraction = get_object_or_404(TouristAttraction.objects.select_related('city', 'city__country', 'category'), pk=pk)
    related_attractions = TouristAttraction.objects.filter(city=attraction.city).exclude(pk=attraction.pk)[:12]

    context = {
        'attraction': attraction,
        'related_attractions': related_attractions,
    }
    return render(request, 'destinations/attraction_detail.html', context)


def destination_compare_view(request):
    """Compare destinations side-by-side"""
    city1_id = request.GET.get('city1')
    city2_id = request.GET.get('city2')

    all_cities = City.objects.select_related('country').all()
    city1 = City.objects.filter(pk=city1_id).first() if city1_id else None
    city2 = City.objects.filter(pk=city2_id).first() if city2_id else None

    context = {
        'all_cities': all_cities,
        'city1': city1,
        'city2': city2,
    }
    return render(request, 'destinations/compare.html', context)


def international_guide_view(request, country_id=None):
    """International travel guide and visa / document checklist view"""
    if country_id:
        country = get_object_or_404(Country, pk=country_id)
    else:
        country = Country.objects.exclude(name__iexact='India').first() or Country.objects.first()

    all_countries = Country.objects.all()

    context = {
        'country': country,
        'all_countries': all_countries,
    }
    return render(request, 'destinations/international_guide.html', context)


def api_cities_by_country(request):
    """AJAX JSON endpoint to fetch cities for a selected country ID"""
    country_id = request.GET.get('country_id')
    if not country_id:
        return JsonResponse({'cities': []})
    cities = City.objects.filter(country_id=country_id).values('id', 'name')
    return JsonResponse({'cities': list(cities)})

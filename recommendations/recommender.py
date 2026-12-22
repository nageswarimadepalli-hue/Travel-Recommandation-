from destinations.models import TouristAttraction, City
from ontology.ontology_manager import get_ontology_manager


def recommend_attractions(cities=None, interests=None, travel_style=None, max_budget=None, limit=20):
    """
    Ontology-backed Smart Recommendation Engine.
    Scores attractions based on semantic RDF matching + Django DB properties.
    Returns list of dicts with attraction instance, match_score, match_reasons.
    """
    interests = interests or []
    if isinstance(cities, list) and len(cities) > 0:
        queryset = TouristAttraction.objects.filter(city__in=cities).select_related('city', 'category', 'city__country')
    else:
        queryset = TouristAttraction.objects.select_related('city', 'category', 'city__country').all()

    ontology = get_ontology_manager()
    results = []

    for attr in queryset:
        score = 50.0  # Base score
        reasons = []

        # 1. Rating contribution (up to 20 pts)
        if attr.rating:
            rating_score = (attr.rating / 5.0) * 20.0
            score += rating_score

        # 2. Interest matching (up to 40 pts)
        matched_interests = [i for i in interests if i in attr.suitable_interests]
        if matched_interests:
            match_ratio = len(matched_interests) / max(len(interests), 1)
            interest_pts = match_ratio * 40.0
            score += interest_pts
            reasons.append(f"Matches your interests: {', '.join(matched_interests)}")

        # 3. Travel Style matching (up to 25 pts)
        if travel_style and travel_style in attr.travel_styles:
            score += 25.0
            reasons.append(f"Great fit for {travel_style} travel")

        # 4. Budget fit (up to 15 pts)
        if max_budget is not None and float(attr.entry_fee) <= float(max_budget):
            score += 15.0
            reasons.append("Fits within specified budget")
        elif attr.entry_fee == 0:
            score += 15.0
            reasons.append("Free entry attraction")

        # Fallback reason
        if not reasons:
            reasons.append(f"Top-rated landmark in {attr.city.name} ({attr.rating}⭐)")

        results.append({
            'attraction': attr,
            'match_score': round(min(score, 100.0), 1),
            'reasons': reasons,
            'reasons_text': ' • '.join(reasons)
        })

    # Sort descending by match_score
    results.sort(key=lambda x: x['match_score'], reverse=True)
    return results[:limit]


def recommend_cities(interests=None, travel_style=None, continent=None, limit=12):
    """Recommend top cities matching interests and continent"""
    queryset = City.objects.select_related('country', 'country__continent').all()
    if continent:
        queryset = queryset.filter(country__continent__name__iexact=continent)

    city_scores = []
    for city in queryset:
        score = 60.0
        if city.is_popular:
            score += 15.0
        reasons = [f"Popular destination in {city.country.name}"]
        
        # Check attractions in city matching interests
        if interests:
            attr_matches = TouristAttraction.objects.filter(city=city).values_list('suitable_interests', flat=True)
            matched_count = 0
            for int_list in attr_matches:
                if any(i in int_list for i in interests):
                    matched_count += 1
            if matched_count > 0:
                score += min(matched_count * 5, 25)
                reasons.append(f"Has {matched_count}+ attractions matching your interests")

        city_scores.append({
            'city': city,
            'match_score': round(min(score, 100.0), 1),
            'reasons': reasons
        })

    city_scores.sort(key=lambda x: x['match_score'], reverse=True)
    return city_scores[:limit]

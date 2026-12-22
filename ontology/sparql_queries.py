def get_recommendation_sparql(interests=None, travel_style=None, max_budget=None):
    """Generate dynamic SPARQL query to filter and score attractions based on RDF graph"""
    interest_filters = ""
    if interests:
        filter_clauses = [f"?interest = <http://www.semanticweb.org/ontologies/2026/travel#Interest_{i.replace(' ', '_')}>" for i in interests]
        if filter_clauses:
            interest_filters = f"FILTER({' || '.join(filter_clauses)})"

    query = f"""
    PREFIX travel: <http://www.semanticweb.org/ontologies/2026/travel#>
    PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

    SELECT DISTINCT ?attraction ?name ?rating ?fee ?duration ?city
    WHERE {{
        ?attraction a travel:TouristAttraction ;
                    travel:hasName ?name ;
                    travel:hasRating ?rating ;
                    travel:hasEntryFee ?fee ;
                    travel:hasDuration ?duration ;
                    travel:locatedIn ?city .
        
        OPTIONAL {{ ?attraction travel:suitableForInterest ?interest . }}
        OPTIONAL {{ ?attraction travel:suitableForStyle ?style . }}
        
        {interest_filters}
    }}
    ORDER BY DESC(?rating)
    LIMIT 50
    """
    return query

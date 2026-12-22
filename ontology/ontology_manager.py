import os
import rdflib
from rdflib import Graph, Literal, RDF, URIRef, Namespace
from rdflib.namespace import FOAF, RDFS, XSD
from django.conf import settings
from destinations.models import TouristAttraction, City, Country, AttractionCategory

TRAVEL_NS = Namespace("http://www.semanticweb.org/ontologies/2026/travel#")

class OntologyManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(OntologyManager, cls).__new__(cls)
            cls._instance.graph = Graph()
            cls._instance.load_ontology()
        return cls._instance

    def load_ontology(self):
        owl_file = os.path.join(settings.BASE_DIR, 'ontology', 'data', 'travel.owl')
        if os.path.exists(owl_file):
            try:
                self.graph.parse(owl_file, format="xml")
            except Exception as e:
                print(f"Error loading OWL file: {e}")
        self.sync_database_to_graph()

    def sync_database_to_graph(self):
        """Populate RDF Graph dynamically from Django Database models"""
        # Bind namespaces
        self.graph.bind("travel", TRAVEL_NS)

        for country in Country.objects.all():
            c_uri = URIRef(f"{TRAVEL_NS}Country_{country.id}")
            self.graph.add((c_uri, RDF.type, TRAVEL_NS.Country))
            self.graph.add((c_uri, TRAVEL_NS.hasName, Literal(country.name)))

        for city in City.objects.select_related('country').all():
            city_uri = URIRef(f"{TRAVEL_NS}City_{city.id}")
            self.graph.add((city_uri, RDF.type, TRAVEL_NS.City))
            self.graph.add((city_uri, TRAVEL_NS.hasName, Literal(city.name)))
            self.graph.add((city_uri, TRAVEL_NS.locatedIn, URIRef(f"{TRAVEL_NS}Country_{city.country.id}")))

        for attr in TouristAttraction.objects.select_related('city', 'category').all():
            a_uri = URIRef(f"{TRAVEL_NS}Attraction_{attr.id}")
            self.graph.add((a_uri, RDF.type, TRAVEL_NS.TouristAttraction))
            self.graph.add((a_uri, TRAVEL_NS.hasName, Literal(attr.name)))
            self.graph.add((a_uri, TRAVEL_NS.hasRating, Literal(attr.rating, datatype=XSD.float)))
            self.graph.add((a_uri, TRAVEL_NS.hasDuration, Literal(attr.estimated_duration_hours, datatype=XSD.float)))
            self.graph.add((a_uri, TRAVEL_NS.hasEntryFee, Literal(float(attr.entry_fee), datatype=XSD.float)))
            self.graph.add((a_uri, TRAVEL_NS.locatedIn, URIRef(f"{TRAVEL_NS}City_{attr.city.id}")))

            if attr.category:
                cat_uri = URIRef(f"{TRAVEL_NS}Category_{attr.category.id}")
                self.graph.add((cat_uri, RDF.type, TRAVEL_NS.AttractionCategory))
                self.graph.add((cat_uri, TRAVEL_NS.hasName, Literal(attr.category.name)))
                self.graph.add((a_uri, TRAVEL_NS.hasCategory, cat_uri))

            # Interests
            for interest in attr.suitable_interests:
                int_uri = URIRef(f"{TRAVEL_NS}Interest_{interest.replace(' ', '_')}")
                self.graph.add((a_uri, TRAVEL_NS.suitableForInterest, int_uri))

            # Travel styles
            for style in attr.travel_styles:
                style_uri = URIRef(f"{TRAVEL_NS}Style_{style.replace(' ', '_')}")
                self.graph.add((a_uri, TRAVEL_NS.suitableForStyle, style_uri))

            # Budget Level
            b_uri = URIRef(f"{TRAVEL_NS}Budget_{attr.budget_category}")
            self.graph.add((a_uri, TRAVEL_NS.hasBudgetLevel, b_uri))

    def query_sparql(self, query_string):
        """Execute a SPARQL query on the RDF graph"""
        self.sync_database_to_graph()
        return self.graph.query(query_string)


def get_ontology_manager():
    return OntologyManager()

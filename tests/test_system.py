from django.test import TestCase, Client
from django.urls import reverse
from destinations.models import Continent, Country, City, TouristAttraction, AttractionCategory
from itinerary.models import SavedTrip, ItineraryDay, ItineraryItem
from itinerary.itinerary_generator import generate_trip_itinerary
from itinerary.budget_planner import calculate_detailed_budget
from ontology.ontology_manager import get_ontology_manager


class SystemTestCase(TestCase):
    def setUp(self):
        self.client = Client()

        # Seed test data
        self.continent = Continent.objects.create(name="Asia", code="AS")
        self.country = Country.objects.create(
            name="India",
            continent=self.continent,
            code="IND",
            currency="INR",
            currency_symbol="₹"
        )
        self.city = City.objects.create(
            name="Visakhapatnam",
            country=self.country,
            avg_daily_budget=45.00
        )
        self.category = AttractionCategory.objects.create(name="Beaches & Islands")
        self.attraction = TouristAttraction.objects.create(
            name="Rishi Konda Beach",
            city=self.city,
            category=self.category,
            description="Golden sand beach with pristine waves.",
            entry_fee=0.0,
            rating=4.8,
            suitable_interests=["Beaches", "Nature"],
            travel_styles=["Solo", "Family"]
        )

    def test_home_page_status(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_country_list_page(self):
        response = self.client.get(reverse('destinations:country_list'))
        self.assertEqual(response.status_code, 200)

    def test_city_detail_page(self):
        response = self.client.get(reverse('destinations:city_detail', kwargs={'pk': self.city.pk}))
        self.assertEqual(response.status_code, 200)

    def test_attraction_detail_page(self):
        response = self.client.get(reverse('destinations:attraction_detail', kwargs={'pk': self.attraction.pk}))
        self.assertEqual(response.status_code, 200)

    def test_api_cities(self):
        response = self.client.get(reverse('destinations:api_cities') + f'?country_id={self.country.pk}')
        self.assertEqual(response.status_code, 200)
        self.assertIn('cities', response.json())

    def test_itinerary_generator(self):
        trip = generate_trip_itinerary(
            origin_country="India",
            origin_city="Visakhapatnam",
            city_ids=[self.city.pk],
            total_days=3,
            num_travelers=2,
            travel_type="Family",
            travel_pace="Balanced",
            total_budget=1000.00
        )
        self.assertIsNotNone(trip)
        self.assertEqual(trip.total_days, 3)
        self.assertEqual(trip.days.count(), 3)

    def test_budget_calculator(self):
        trip = generate_trip_itinerary(
            origin_country="India",
            origin_city="Visakhapatnam",
            city_ids=[self.city.pk],
            total_days=3,
            num_travelers=2
        )
        budget = calculate_detailed_budget(trip)
        self.assertIn('grand_total', budget)
        self.assertIn('per_person_total', budget)
        self.assertGreater(budget['grand_total'], 0)

    def test_ontology_manager(self):
        manager = get_ontology_manager()
        self.assertGreater(len(manager.graph), 0)

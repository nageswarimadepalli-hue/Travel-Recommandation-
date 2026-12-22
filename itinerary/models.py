from django.db import models
from django.contrib.auth.models import User
from destinations.models import City, TouristAttraction


class SavedTrip(models.Model):
    TRAVEL_TYPES = [
        ('Solo', 'Solo Traveller'),
        ('Family', 'Family Trip'),
        ('Friends', 'Friends / Group'),
        ('Educational', 'Educational / Cultural Study'),
        ('Nature', 'Nature & Eco-Tourism'),
        ('Cultural', 'Heritage & Cultural'),
        ('Adventure', 'Outdoor & Adventure'),
        ('Relaxation', 'Leisure & Relaxation'),
    ]

    PACING_CHOICES = [
        ('Relaxed', 'Relaxed (1-2 places / day)'),
        ('Balanced', 'Balanced (3-4 places / day)'),
        ('Busy', 'Busy & Packed (5+ places / day)'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='saved_trips')
    session_key = models.CharField(max_length=100, blank=True, null=True)
    title = models.CharField(max_length=200)
    origin_country = models.CharField(max_length=100, default="India")
    origin_city = models.CharField(max_length=100, default="Visakhapatnam")
    destination_cities = models.ManyToManyField(City, related_name='trips')
    
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    total_days = models.PositiveIntegerField(default=3)
    num_travelers = models.PositiveIntegerField(default=1)
    
    travel_type = models.CharField(max_length=50, choices=TRAVEL_TYPES, default='Balanced')
    travel_pace = models.CharField(max_length=50, choices=PACING_CHOICES, default='Balanced')
    transport_preference = models.CharField(max_length=50, default='Flight')
    accommodation_category = models.CharField(max_length=50, default='3-Star Hotel')
    food_preference = models.CharField(max_length=50, default='Local Specialities')
    selected_interests = models.JSONField(default=list)
    
    total_budget = models.DecimalField(max_digits=12, decimal_places=2, default=1000.00)
    estimated_cost = models.DecimalField(max_digits=12, decimal_places=2, default=850.00)
    currency = models.CharField(max_length=10, default='INR')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} ({self.total_days} Days)"

    @property
    def cost_per_person(self):
        if self.num_travelers > 0:
            return round(self.estimated_cost / self.num_travelers, 2)
        return self.estimated_cost


class ItineraryDay(models.Model):
    trip = models.ForeignKey(SavedTrip, on_delete=models.CASCADE, related_name='days')
    day_number = models.PositiveIntegerField()
    date = models.DateField(null=True, blank=True)
    title = models.CharField(max_length=200, default="Explore Highlights")
    summary = models.TextField(blank=True)
    daily_budget_estimate = models.DecimalField(max_digits=10, decimal_places=2, default=150.00)

    class Meta:
        ordering = ['day_number']
        unique_together = ('trip', 'day_number')

    def __str__(self):
        return f"Day {self.day_number}: {self.title}"


class ItineraryItem(models.Model):
    SLOT_CHOICES = [
        ('Morning', 'Morning (08:00 - 12:00)'),
        ('Afternoon', 'Afternoon (12:00 - 17:00)'),
        ('Evening', 'Evening (17:00 - 22:00)'),
    ]

    day = models.ForeignKey(ItineraryDay, on_delete=models.CASCADE, related_name='items')
    attraction = models.ForeignKey(TouristAttraction, on_delete=models.SET_NULL, null=True, blank=True, related_name='itinerary_items')
    custom_title = models.CharField(max_length=200, blank=True)
    time_slot = models.CharField(max_length=20, choices=SLOT_CHOICES, default='Morning')
    start_time = models.CharField(max_length=20, default="09:00 AM")
    duration_hours = models.FloatField(default=2.0)
    activity_description = models.TextField(blank=True)
    sequence_order = models.PositiveIntegerField(default=1)
    
    transport_mode = models.CharField(max_length=50, default="Local Taxi / Metro")
    estimated_transport_cost = models.DecimalField(max_digits=8, decimal_places=2, default=10.00)
    estimated_entry_cost = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    # Currency handling for entry and transport costs
    price_currency = models.CharField(max_length=5, choices=[('USD', 'USD'), ('INR', 'INR')], default='USD')
    price_converted = models.BooleanField(default=False, help_text='True if the stored costs have been converted to INR')
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['sequence_order']

    def __str__(self):
        name = self.attraction.name if self.attraction else self.custom_title
        return f"Day {self.day.day_number} - {self.time_slot}: {name}"

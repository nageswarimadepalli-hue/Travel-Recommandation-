from django.db import models
from django.utils.text import slugify


class Continent(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)
    description = models.TextField(blank=True)
    image_url = models.URLField(max_length=500, blank=True, null=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Country(models.Model):
    continent = models.ForeignKey(Continent, on_delete=models.CASCADE, related_name='countries')
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, help_text="ISO Code e.g. IND, JPN, USA")
    flag_icon = models.CharField(max_length=20, blank=True, default="🌐", help_text="Emoji flag or class")
    currency = models.CharField(max_length=50, default="USD")
    currency_symbol = models.CharField(max_length=10, default="$")
    language = models.CharField(max_length=100, default="English")
    timezone = models.CharField(max_length=100, default="UTC")
    visa_info_url = models.URLField(max_length=500, blank=True, null=True)
    travel_advisory = models.CharField(max_length=255, default="Normal travel precautions apply.")
    description = models.TextField(blank=True)
    cover_image = models.URLField(max_length=500, blank=True, null=True)
    is_popular = models.BooleanField(default=False)

    class Meta:
        verbose_name_plural = "Countries"
        ordering = ['name']

    def __str__(self):
        return self.name


class Region(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='regions')
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['name']
        unique_together = ('country', 'name')

    def __str__(self):
        return f"{self.name}, {self.country.name}"


class City(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='cities')
    region = models.ForeignKey(Region, on_delete=models.SET_NULL, null=True, blank=True, related_name='cities')
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    image_url = models.URLField(max_length=500, blank=True, null=True)
    cover_image = models.URLField(max_length=500, blank=True, null=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    best_time_to_visit = models.CharField(max_length=150, default="October to March")
    avg_daily_budget = models.DecimalField(max_digits=10, decimal_places=2, default=75.00, help_text="In USD")
    is_popular = models.BooleanField(default=False)

    class Meta:
        verbose_name_plural = "Cities"
        ordering = ['name']
        unique_together = ('country', 'name')

    def __str__(self):
        return f"{self.name}, {self.country.name}"


class AttractionCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    icon = models.CharField(max_length=50, default="bi-compass", help_text="Bootstrap icon class")
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Attraction Categories"
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class TouristAttraction(models.Model):
    BUDGET_CHOICES = [
        ('Free', 'Free / No Entrance Fee'),
        ('Budget', 'Budget ($1 - $20)'),
        ('Moderate', 'Moderate ($20 - $60)'),
        ('Luxury', 'Luxury ($60+)'),
    ]

    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='attractions')
    category = models.ForeignKey(AttractionCategory, on_delete=models.SET_NULL, null=True, related_name='attractions')
    name = models.CharField(max_length=200)
    description = models.TextField()
    image_url = models.URLField(max_length=500, blank=True, null=True)
    address = models.CharField(max_length=300, blank=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    estimated_duration_hours = models.FloatField(default=2.0, help_text="Hours to explore")
    opening_hours = models.CharField(max_length=100, default="09:00 AM - 06:00 PM")
    entry_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    currency = models.CharField(max_length=10, default="USD")
    best_time_to_visit = models.CharField(max_length=100, default="Morning / Afternoon")
    suitable_interests = models.JSONField(default=list, help_text="List of interests e.g. ['Culture', 'History', 'Nature']")
    travel_styles = models.JSONField(default=list, help_text="List of suitable travel styles e.g. ['Solo', 'Family']")
    accessibility_info = models.CharField(max_length=200, blank=True, default="Wheelchair accessible")
    family_friendly = models.BooleanField(default=True)
    nearby_attractions = models.ManyToManyField('self', blank=True, symmetrical=False, related_name='related_from')
    budget_category = models.CharField(max_length=20, choices=BUDGET_CHOICES, default='Budget')
    rating = models.FloatField(default=4.5)
    official_website = models.URLField(max_length=500, blank=True, null=True)

    class Meta:
        ordering = ['-rating', 'name']
        unique_together = ('city', 'name')

    def __str__(self):
        return f"{self.name} ({self.city.name})"


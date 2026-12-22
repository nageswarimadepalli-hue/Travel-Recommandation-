from django.contrib import admin
from .models import (
    Continent,
    Country,
    Region,
    City,
    AttractionCategory,
    TouristAttraction,
)


@admin.register(Continent)
class ContinentAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ("name", "continent", "currency")
    list_filter = ("continent",)
    search_fields = ("name",)


@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ("name", "country")
    search_fields = ("name", "country__name")


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ("name", "country", "is_popular")
    list_filter = ("country", "is_popular")
    search_fields = ("name",)


@admin.register(AttractionCategory)
class AttractionCategoryAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(TouristAttraction)
class TouristAttractionAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "category", "entry_fee", "rating")
    list_filter = ("city__country", "category", "budget_category")
    search_fields = ("name", "city__name")
from django.urls import path
from destinations import views

app_name = 'destinations'

urlpatterns = [
    path('countries/', views.country_list_view, name='country_list'),
    path('cities/', views.city_list_view, name='city_list'),
    path('city/<int:pk>/', views.city_detail_view, name='city_detail'),
    path('attraction/<int:pk>/', views.attraction_detail_view, name='attraction_detail'),
    path('compare/', views.destination_compare_view, name='compare'),
    path('guide/<int:country_id>/', views.international_guide_view, name='international_guide'),
    path('guide/', views.international_guide_view, name='international_guide_default'),
    path('api/cities/', views.api_cities_by_country, name='api_cities'),
]

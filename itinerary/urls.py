from django.urls import path
from itinerary import views

app_name = 'itinerary'

urlpatterns = [
    path('planner/', views.plan_trip_view, name='plan_trip'),
    path('itinerary/<int:pk>/', views.itinerary_detail_view, name='itinerary_detail'),
    path('itinerary/<int:pk>/budget/', views.budget_detail_view, name='budget_detail'),
    path('trips/', views.saved_trips_view, name='saved_trips'),
    path('item/<int:item_id>/delete/', views.delete_itinerary_item, name='delete_item'),
]

from django.urls import path
from . import views

app_name = 'places'

urlpatterns = [
    path('', views.index, name='index'),
    path('places/', views.places_list, name='places_list'),
    path('places/<int:pk>/', views.places_detail, name='places_detail'),
    path('add/', views.add_place, name='add_place'),
]
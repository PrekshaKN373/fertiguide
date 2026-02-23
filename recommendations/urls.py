from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('season-wise/', views.season_wise, name='season_wise'),
    path('crop-guide/', views.crop_guide, name='crop_guide'),
    path('weather/', views.weather_view, name='weather'),
    

  

    path('agriculturists/', views.agriculturists_view, name='agriculturists'),
   path('recommendation/', views.fertilizer_recommendation, name='recommendation'),
   path('mandi-prices/', views.mandi_prices_view, name='mandi_prices'),
  path('vegetable-prices/', views.vegetable_prices, name='vegetable_prices'),
   
]



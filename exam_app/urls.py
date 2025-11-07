from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('films/', views.films_view, name='films'),
]

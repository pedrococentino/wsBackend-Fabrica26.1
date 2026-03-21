from django.urls import path
from .views import PokemonFormView, PokemonListView, PokemonDetailView, PokemonDeleteView

urlpatterns = [
    path("", PokemonFormView.as_view(), name="form"),
    path("list/", PokemonListView.as_view(), name="list"),
    path("detail/<int:pk>", PokemonDetailView.as_view(), name="detail"),
    path("delete/<int:pk>", PokemonDeleteView.as_view(), name="delete"),
]
from django.urls import path
from .views import PokemonFormView, PokemonUpdateView, PokemonListView, PokemonDetailView, PokemonDeleteView, TreinadorCreateView, TreinadorUpdateView, TreinadorListView, TreinadorDetailView, TreinadorDeleteView

urlpatterns = [
    path("", PokemonFormView.as_view(), name="form"),
    path("update/<int:pk>", PokemonUpdateView.as_view(), name="update"),
    path("list/", PokemonListView.as_view(), name="list"),
    path("detail/<int:pk>", PokemonDetailView.as_view(), name="detail"),
    path("delete/<int:pk>", PokemonDeleteView.as_view(), name="delete"),
    

    path("treinador/", TreinadorCreateView.as_view(), name="form_treinador"),
    path("treinador/update/<int:pk>", TreinadorUpdateView.as_view(), name="update_treinador"),
    path("treinador/list/", TreinadorListView.as_view(), name="list_treinador"),
    path("treinador/detail/<int:pk>", TreinadorDetailView.as_view(), name="detail_treinador"),
    path("treinador/delete/<int:pk>", TreinadorDeleteView.as_view(), name="delete_treinador"),
]

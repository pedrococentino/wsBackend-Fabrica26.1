from django.urls import path
from .views import *
from . import views

urlpatterns = [
    path("", CriarPokemon.as_view(), name="criar_pokemon"),
]

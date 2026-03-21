from django.shortcuts import render
from django.views.generic.edit import CreateView
from .models import Pokemon

class CriarPokemon(CreateView):
    model = Pokemon
    fields = ['nome', 'tipos', 'habilidades', 'basestats',]
    success_url = '/'
    template_name = "meuapp/create.html"

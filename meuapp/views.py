from django.shortcuts import render
from django.views.generic import CreateView, FormView, DeleteView, UpdateView, DetailView, ListView
from .models import Pokemon, Treinadores
import requests
from django.urls import reverse_lazy
from .forms import PokemonForm, TreinadorForm

class PokemonFormView(FormView):
    template_name = 'pokemon/form.html'
    form_class = PokemonForm
    success_url = reverse_lazy('list')
    
    def form_valid(self, form):
        nome = form.cleaned_data['nome']
        nome = nome.strip() .lower() 
        url = f'https://pokeapi.co/api/v2/pokemon/{nome}/'

        response = requests.get(url)
        if response.status_code == 200: 
            data = response.json()
            
            try:
                nome = data.get('name', '')
                tipos = ', ' .join([type['type']['name']for type in data['types']])
                habilidades = ', ' .join([ability['ability']['name']for ability in data['abilities']])
                basestats = sum([status['base_stat']for status in data['stats']])
                
                pokemon_obj, created = Pokemon.objects.update_or_create(
                    nome = data['name'], 
                    defaults = {'tipos': tipos, 'habilidades': habilidades, 'basestats': basestats},
                )
                self.object = pokemon_obj
            except Exception:
                form.add_error('nome', 'Erro ao processar dados da API')
                return self.form_invalid(form)
        else:
            form.add_error('nome', 'Pokemon não encontrado na API')
            return self.form_invalid(form)
        
        return super() .form_valid(form)

class PokemonListView(ListView):
    model = Pokemon
    template_name = 'pokemon/list.html'
    context_object_name = 'pokemon'

class PokemonDetailView(DetailView):
    model = Pokemon
    template_name = 'pokemon/detail.html'
    context_object_name = 'pokemon'

class PokemonDeleteView(DeleteView):
    model = Pokemon
    template_name = 'pokemon/delete.html'
    success_url = reverse_lazy('list')
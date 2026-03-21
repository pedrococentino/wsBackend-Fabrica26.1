from django import forms
from .models import Pokemon, Treinadores

class PokemonForm(forms.ModelForm):
    class Meta:
        model = Pokemon
        fields = ['nome']
        widgets = {'nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite o nome'})}
        labels = {'nome': 'Nome do pokemon'}

class TreinadorForm(forms.ModelForm):
    class Meta:
        model = Treinadores
        fields = ['nome', 'idade', 'pokemon',]
        widgets = {'nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite o nome'}),
            'idade': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Digite a idade'}),
            'pokemon': forms.Select(attrs={'class': 'form-control'}),
            }
        labels = {'nome': 'Nome do treinador',
                  'idade': 'Idade do treinador',
                  'pokemon': 'pokemon do treinador',
                 }

from django.db import models

class Pokemon(models.Model):
    nome = models.CharField(max_length=12)
    tipos = models.CharField(max_length=50)
    habilidades = models.CharField(max_length=50)
    basestats = models.IntegerField()

    def __str__(self):
        return self.nome
    
class Treinadores(models.Model):
    nome = models.CharField(max_length=100)
    idade = models.IntegerField()
    pokemon = models.ForeignKey(Pokemon, on_delete= models.CASCADE)
    
    def __str__(self):
        return self.nome
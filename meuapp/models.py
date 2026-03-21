from django.db import models

class Pokemon(models.Model):
    nome = models.CharField(max_length=12)
    tipos = models.CharField(max_length=50)
    habilidades = models.CharField(max_length=50)
    basestats = models.IntegerField(max_length=4)

    def __str__(self):
        return self.nome
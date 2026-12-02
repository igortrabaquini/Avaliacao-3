from django.db import models

class Filme(models.Model):
    # CharField guarda textos curtos; IntegerField guarda números inteiros;
    # BooleanField guarda verdadeiro/falso.
    titulo = models.CharField(max_length=100)
    genero = models.CharField(max_length=50)
    ano = models.IntegerField()
    assistido = models.BooleanField(default=False)

    def __str__(self):
        # É o nome exibido no Django Admin e em representações do objeto.
        return f"{self.titulo} ({self.ano})"

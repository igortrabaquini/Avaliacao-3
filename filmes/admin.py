from django.contrib import admin
from .models import Filme

@admin.register(Filme)
class FilmeAdmin(admin.ModelAdmin):
    # Colunas e filtros que facilitam a administração dos filmes.
    list_display = ("titulo", "genero", "ano", "assistido")
    list_filter = ("genero", "ano", "assistido")
    search_fields = ("titulo",)

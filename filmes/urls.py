"""Rotas do app filmes."""
from django.urls import path
from . import views

urlpatterns = [
    path("", views.pagina_inicial, name="pagina_inicial"),
    path("api/filmes/", views.lista_cria_filmes, name="lista_cria_filmes"),
    path("api/filmes/<int:filme_id>/", views.detalhe_filme, name="detalhe_filme"),
]

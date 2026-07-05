from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("configuracoes/", views.configuracoes, name="configuracoes"),
    path("membros/", views.membro_lista, name="membro_lista"),
    path("membros/novo/", views.membro_criar, name="membro_criar"),
    path("membros/<int:pk>/", views.membro_detalhe, name="membro_detalhe"),
    path("membros/<int:pk>/editar/", views.membro_editar, name="membro_editar"),
    path("membros/<int:pk>/excluir/", views.membro_excluir, name="membro_excluir"),
    path("eventos/", views.evento_lista, name="evento_lista"),
    path("eventos/novo/", views.evento_criar, name="evento_criar"),
]

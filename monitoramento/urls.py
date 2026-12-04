from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import (
    AvaliacaoNeurologicaViewSet,
    PacienteViewSet,
    ProfissionalViewSet,
    SinalOuSintomaViewSet,
)

# O DefaultRouter cria as rotas REST padrão (GET, POST, PUT, PATCH, DELETE)
# e também gera a rota raiz da API navegável do DRF.
router = DefaultRouter()
router.register(r'pacientes', PacienteViewSet, basename='paciente')
router.register(r'profissionais', ProfissionalViewSet, basename='profissional')
router.register(r'avaliacoes', AvaliacaoNeurologicaViewSet, basename='avaliacao')
router.register(r'sintomas', SinalOuSintomaViewSet, basename='sintoma')

urlpatterns = [
    path('', include(router.urls)),
]
from rest_framework.routers import DefaultRouter
from api.views import FundoImobiliarioViewSet

# Define o namespace da aplicação
app_name = 'api'

# Instancia o roteador padrão do DRF
router = DefaultRouter(trailing_slash=False)

# Registra o ViewSet associado ao prefixo 'fundos'
router.register(r'fundos', FundoImobiliarioViewSet)

# Disponibiliza as rotas geradas pelo Router
urlpatterns = router.urls
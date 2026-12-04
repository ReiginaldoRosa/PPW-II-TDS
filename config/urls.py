from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    # Expõe todos os endpoints versionados em /api/v1/ (ex.: /api/v1/pacientes/)
    path('api/v1/', include('monitoramento.urls')),
    # Habilita login/logout na interface navegável do DRF quando testada no navegador
    path('api-auth/', include('rest_framework.urls')),
]
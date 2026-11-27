"""
URL configuration for fundsfinder project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
     # Rotas versionadas da API
    path('api/v1/', include('api.urls', namespace='api')),
    
    # Autenticação por sessão para a Browsable API
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
    
    # Painel administrativo do Djang
    path('admin/', admin.site.urls),
]

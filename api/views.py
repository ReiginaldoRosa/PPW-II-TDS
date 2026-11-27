from rest_framework import viewsets, permissions
from django_filters.rest_framework import DjangoFilterBackend

from api.models import FundoImobiliario
from api.serializers import FundoImobiliarioSerializer


class FundoImobiliarioViewSet(viewsets.ModelViewSet):
    """
    ViewSet que fornece automaticamente as ações padrão de um CRUD completo
    (Create, Read, Update, Delete) para o modelo FundoImobiliario.
    """

    # Define os registros disponibilizados pela API
    queryset = FundoImobiliario.objects.all()

    # Define o Serializer utilizado para converter e validar os dados
    serializer_class = FundoImobiliarioSerializer

    # Restringe o acesso aos usuários autenticados
    permission_classes = [permissions.IsAuthenticated]

    filter_backends = [DjangoFilterBackend]
    
    filterset_fields = ['codigo', 'setor']
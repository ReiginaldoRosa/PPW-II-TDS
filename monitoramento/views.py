from rest_framework import permissions, viewsets
from .models import AvaliacaoNeurologica, Paciente, Profissional, SinalOuSintoma
from .serializers import (
    AvaliacaoNeurologicaSerializer,
    PacienteSerializer,
    ProfissionalSerializer,
    SinalOuSintomaSerializer,
)


class PacienteViewSet(viewsets.ModelViewSet):
    # ViewSet CRUD completo para /api/v1/pacientes/
    serializer_class = PacienteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Paciente.objects.all()
        # Filtro opcional por status ativo (?ativo=true ou ?ativo=false)
        ativo = self.request.query_params.get('ativo')
        if ativo is not None:
            if ativo.lower() in ('true', '1'):
                queryset = queryset.filter(ativo=True)
            elif ativo.lower() in ('false', '0'):
                queryset = queryset.filter(ativo=False)

        # Filtro opcional por tipo de AVC (?tipo_avc=isquemico)
        tipo_avc = self.request.query_params.get('tipo_avc')
        if tipo_avc:
            queryset = queryset.filter(tipo_avc=tipo_avc)

        return queryset


class ProfissionalViewSet(viewsets.ModelViewSet):
    # ViewSet CRUD completo para /api/v1/profissionais/
    serializer_class = ProfissionalSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Profissional.objects.all()
        # Filtro opcional por especialidade (?especialidade=Fisioterapia)
        especialidade = self.request.query_params.get('especialidade')
        if especialidade:
            queryset = queryset.filter(especialidade__icontains=especialidade)
        return queryset


class AvaliacaoNeurologicaViewSet(viewsets.ModelViewSet):
    # ViewSet CRUD completo para /api/v1/avaliacoes/
    serializer_class = AvaliacaoNeurologicaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # select_related otimiza a consulta SQL trazendo paciente e profissional juntos
        queryset = AvaliacaoNeurologica.objects.select_related('paciente', 'profissional').all()

        # Filtro por UUID do paciente (?paciente=<uuid>)
        paciente_id = self.request.query_params.get('paciente')
        if paciente_id:
            queryset = queryset.filter(paciente_id=paciente_id)

        # Filtro por UUID do profissional (?profissional=<uuid>)
        profissional_id = self.request.query_params.get('profissional')
        if profissional_id:
            queryset = queryset.filter(profissional_id=profissional_id)

        return queryset


class SinalOuSintomaViewSet(viewsets.ModelViewSet):
    # ViewSet CRUD completo para /api/v1/sintomas/
    serializer_class = SinalOuSintomaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = SinalOuSintoma.objects.select_related('avaliacao').all()

        # Critério 1: categoria do sintoma (?categoria=motor)
        categoria = self.request.query_params.get('categoria')
        if categoria:
            queryset = queryset.filter(categoria=categoria)

        # Critério 2: intensidade mínima (?intensidade_min=7)
        intensidade_min = self.request.query_params.get('intensidade_min')
        if intensidade_min and intensidade_min.isdigit():
            queryset = queryset.filter(intensidade__gte=int(intensidade_min))

        # Critério 3 (bônus): filtrar sintomas de uma avaliação específica (?avaliacao=<uuid>)
        avaliacao_id = self.request.query_params.get('avaliacao')
        if avaliacao_id:
            queryset = queryset.filter(avaliacao_id=avaliacao_id)

        return queryset
from rest_framework import serializers
from .models import AvaliacaoNeurologica, Paciente, Profissional, SinalOuSintoma


class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        # Expõe todos os campos do modelo Paciente no JSON
        fields = [
            'id',
            'nome_ficticio',
            'data_nascimento',
            'tipo_avc',
            'data_evento_avc',
            'ativo',
        ]
        # O 'id' em UUID é gerado automaticamente pelo banco; não deve ser alterado no POST/PUT
        read_only_fields = ['id']

    def validate(self, attrs):
        # Validação de regra de negócio: a data do AVC não pode ser anterior ao nascimento.
        # Considera também valores já salvos quando for uma atualização parcial (PATCH).
        data_nascimento = attrs.get(
            'data_nascimento',
            getattr(self.instance, 'data_nascimento', None),
        )
        data_evento_avc = attrs.get(
            'data_evento_avc',
            getattr(self.instance, 'data_evento_avc', None),
        )
        if data_nascimento and data_evento_avc and data_evento_avc < data_nascimento:
            raise serializers.ValidationError(
                {'data_evento_avc': 'A data do evento AVC não pode ser anterior à data de nascimento.'}
            )
        return attrs


class ProfissionalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profissional
        fields = [
            'id',
            'nome',
            'registro_profissional',
            'especialidade',
            'ativo',
        ]
        read_only_fields = ['id']


class AvaliacaoNeurologicaSerializer(serializers.ModelSerializer):
    class Meta:
        model = AvaliacaoNeurologica
        fields = [
            'id',
            'paciente',
            'profissional',
            'data_avaliacao',
            'resumo_clinico',
        ]
        read_only_fields = ['id']


class SinalOuSintomaSerializer(serializers.ModelSerializer):
    class Meta:
        model = SinalOuSintoma
        fields = [
            'id',
            'avaliacao',
            'categoria',
            'descricao',
            'intensidade',
            'registrado_em',
        ]
        # 'id' e 'registrado_em' são preenchidos automaticamente pelo sistema
        read_only_fields = ['id', 'registrado_em']
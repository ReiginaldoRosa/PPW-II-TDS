from django.contrib import admin
from .models import AvaliacaoNeurologica, Paciente, Profissional, SinalOuSintoma


# O decorator @admin.register conecta cada tabela ao painel administrativo
# do Django (/admin), facilitando cadastrar e conferir dados fictícios nos testes.


@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    # Colunas visíveis na tabela de listagem
    list_display = ('nome_ficticio', 'tipo_avc', 'data_evento_avc', 'ativo')
    # Barra lateral de filtros rápidos
    list_filter = ('tipo_avc', 'ativo')
    # Caixa de busca no topo da listagem
    search_fields = ('nome_ficticio',)


@admin.register(Profissional)
class ProfissionalAdmin(admin.ModelAdmin):
    list_display = ('nome', 'registro_profissional', 'especialidade', 'ativo')
    list_filter = ('especialidade', 'ativo')
    search_fields = ('nome', 'registro_profissional')


@admin.register(AvaliacaoNeurologica)
class AvaliacaoNeurologicaAdmin(admin.ModelAdmin):
    list_display = ('paciente', 'profissional', 'data_avaliacao')
    list_filter = ('data_avaliacao', 'profissional')
    # Duplo underline (__) permite buscar por um campo da tabela relacionada
    search_fields = ('paciente__nome_ficticio', 'resumo_clinico')


@admin.register(SinalOuSintoma)
class SinalOuSintomaAdmin(admin.ModelAdmin):
    list_display = ('categoria', 'intensidade', 'avaliacao', 'registrado_em')
    list_filter = ('categoria', 'intensidade')
    search_fields = ('descricao',)
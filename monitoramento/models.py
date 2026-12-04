import uuid
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


# Cada classe abaixo vira uma tabela no banco de dados (via ORM do Django).
# O 'id' em UUID gera identificadores únicos aleatórios em vez de 1, 2, 3...,
# evitando que alguém adivinhe o próximo ID pela URL da API.


class Paciente(models.Model):
    # Lista fechada de opções válidas para o campo 'tipo_avc'.
    # O primeiro valor vai para o banco; o segundo aparece legível na interface.
    class TipoAVC(models.TextChoices):
        ISQUEMICO = 'isquemico', 'Isquêmico'
        HEMORRAGICO = 'hemorragico', 'Hemorrágico'
        NAO_ESPECIFICADO = 'nao_especificado', 'Não especificado'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nome_ficticio = models.CharField('Nome fictício', max_length=120)
    data_nascimento = models.DateField('Data de nascimento')
    tipo_avc = models.CharField(
        'Tipo de AVC',
        max_length=30,
        choices=TipoAVC.choices,
        default=TipoAVC.NAO_ESPECIFICADO,
    )
    data_evento_avc = models.DateField('Data do evento AVC')
    ativo = models.BooleanField('Ativo', default=True)

    # Configurações extras da tabela (nomes no painel Admin e ordenação padrão)
    class Meta:
        verbose_name = 'Paciente'
        verbose_name_plural = 'Pacientes'
        ordering = ['nome_ficticio']

    # Define como o registro aparece em texto no painel Admin e nos logs
    def __str__(self):
        return f'{self.nome_ficticio} ({self.get_tipo_avc_display()})'


class Profissional(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nome = models.CharField('Nome', max_length=120)
    # unique=True impede cadastrar dois profissionais com o mesmo registro
    registro_profissional = models.CharField(
        'Registro profissional',
        max_length=40,
        unique=True,
    )
    especialidade = models.CharField('Especialidade', max_length=80)
    ativo = models.BooleanField('Ativo', default=True)

    class Meta:
        verbose_name = 'Profissional'
        verbose_name_plural = 'Profissionais'
        ordering = ['nome']

    def __str__(self):
        return f'{self.nome} - {self.especialidade} ({self.registro_profissional})'


class AvaliacaoNeurologica(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # ForeignKey cria relacionamento 1:N (um paciente -> várias avaliações).
    # on_delete=CASCADE: se o paciente for apagado, suas avaliações vão junto.
    # related_name='avaliacoes': permite acessar paciente.avaliacoes.all().
    paciente = models.ForeignKey(
        Paciente,
        on_delete=models.CASCADE,
        related_name='avaliacoes',
        verbose_name='Paciente',
    )
    # on_delete=PROTECT: impede apagar um profissional que já tenha avaliações,
    # protegendo o histórico contra exclusão acidental.
    profissional = models.ForeignKey(
        Profissional,
        on_delete=models.PROTECT,
        related_name='avaliacoes',
        verbose_name='Profissional',
    )
    data_avaliacao = models.DateTimeField('Data e hora da avaliação')
    # blank=True permite deixar o resumo clínico vazio ao cadastrar
    resumo_clinico = models.TextField('Resumo clínico', blank=True)

    class Meta:
        verbose_name = 'Avaliação Neurológica'
        verbose_name_plural = 'Avaliações Neurológicas'
        # O sinal '-' ordena da avaliação mais recente para a mais antiga
        ordering = ['-data_avaliacao']

    def __str__(self):
        return f'Avaliação de {self.paciente.nome_ficticio} em {self.data_avaliacao:%d/%m/%Y %H:%M}'


class SinalOuSintoma(models.Model):
    class Categoria(models.TextChoices):
        MOTOR = 'motor', 'Motor'
        FALA = 'fala', 'Fala'
        COGNITIVO = 'cognitivo', 'Cognitivo'
        FADIGA = 'fadiga', 'Fadiga'
        TONTURA = 'tontura', 'Tontura'
        CEFALEIA = 'cefaleia', 'Cefaleia'
        OUTRO = 'outro', 'Outro'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # Relacionamento 1:N: uma avaliação pode ter vários sinais ou sintomas
    avaliacao = models.ForeignKey(
        AvaliacaoNeurologica,
        on_delete=models.CASCADE,
        related_name='sintomas',
        verbose_name='Avaliação neurológica',
    )
    categoria = models.CharField(
        'Categoria',
        max_length=30,
        choices=Categoria.choices,
    )
    descricao = models.TextField('Descrição')
    # Validators garantem no Django e na API que o número fique entre 1 e 10
    intensidade = models.IntegerField(
        'Intensidade (1 a 10)',
        validators=[MinValueValidator(1), MaxValueValidator(10)],
    )
    # auto_now_add=True preenche automaticamente data e hora na criação do registro
    registrado_em = models.DateTimeField('Registrado em', auto_now_add=True)

    class Meta:
        verbose_name = 'Sinal ou Sintoma'
        verbose_name_plural = 'Sinais ou Sintomas'
        ordering = ['-registrado_em']

    def __str__(self):
        return f'{self.get_categoria_display()} (intensidade {self.intensidade})'
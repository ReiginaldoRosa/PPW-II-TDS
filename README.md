# NeuroAVC Monitor

API REST desenvolvida com **Django** e **Django REST Framework (DRF)** para acompanhamento estruturado e monitoramento de indicadores e sintomas pós-AVC utilizando **dados exclusivamente fictícios/simulados** para fins acadêmicos e de demonstração.

## Funcionalidades e Arquitetura
* **Modelagem relacional (`monitoramento/models.py`):** entidades `Paciente`, `Profissional`, `AvaliacaoNeurologica` e `SinalOuSintoma` com chaves primárias em `UUID`, `TextChoices` e validadores de intensidade (`1` a `10`).
* **Endpoints REST (`DefaultRouter` em `/api/v1/`):**
  * `/api/v1/pacientes/`
  * `/api/v1/profissionais/`
  * `/api/v1/avaliacoes/`
  * `/api/v1/sintomas/`
* **Autenticação e permissões:** rotas protegidas por `IsAuthenticated` (`SessionAuthentication` e `BasicAuthentication`).
* **Filtros via query parameters (`get_queryset()`):**
  * Pacientes: `?ativo=true|false`, `?tipo_avc=isquemico|hemorragico|...`
  * Profissionais: `?especialidade=...`
  * Avaliações: `?paciente=<uuid>`, `?profissional=<uuid>`
  * Sintomas: `?categoria=...`, `?intensidade_min=<1..10>`, `?avaliacao=<uuid>`

## Como executar localmente

1. Clone o repositório e acesse a pasta do projeto:
   ```bash
   git clone <URL_DO_SEU_REPOSITORIO>
   cd neuroavc-monitor
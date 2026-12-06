# NeuroAVC Monitor

API REST desenvolvida com **Django** e **Django REST Framework (DRF)** para acompanhamento estruturado e monitoramento de indicadores e sintomas pós-AVC utilizando **dados exclusivamente fictícios/simulados** para fins acadêmicos e de demonstração.

- **API em produção:** `https://neuroavc-monitor.onrender.com/api/v1/`
- **Repositório / Branch:** `https://github.com/ReiginaldoRosa/PPW-II-TDS.git` (branch `neuroavc-monitor`)

## Funcionalidades e Arquitetura
- **Modelagem relacional (`monitoramento/models.py`):** entidades `Paciente`, `Profissional`, `AvaliacaoNeurologica` e `SinalOuSintoma` com chaves primárias em `UUID`, `TextChoices` e validadores de intensidade (`1` a `10`).
- **Endpoints REST (`DefaultRouter` em `/api/v1/`):**
  - `/api/v1/pacientes/`
  - `/api/v1/profissionais/`
  - `/api/v1/avaliacoes/`
  - `/api/v1/sintomas/`
  > Observação: a API é exposta sob `/api/v1/`, portanto acessos diretos à raiz `/` retornam `404 Not Found`.
- **Autenticação e permissões:** rotas protegidas por `IsAuthenticated` (`SessionAuthentication` e `BasicAuthentication`).
- **Filtros via query parameters (`get_queryset()`):**
  - Pacientes: `?ativo=true|false`, `?tipo_avc=isquemico|hemorragico|...`
  - Profissionais: `?especialidade=...`
  - Avaliações: `?paciente=<uuid>`, `?profissional=<uuid>`
  - Sintomas: `?categoria=...`, `?intensidade_min=<1..10>`, `?avaliacao=<uuid>`
- **Banco de dados e deploy (Render):**
  - **Produção:** PostgreSQL (`neuroavc-db`) na Render conectado via variável de ambiente `DATABASE_URL` (`dj-database-url` e `psycopg[binary]`), com Gunicorn e WhiteNoise.
  - **Desenvolvimento local:** SQLite (`db.sqlite3`) quando `DATABASE_URL` não está definida.

## Como executar localmente

1. Clone o repositório e acesse o branch do projeto:
   ```bash
   git clone [https://github.com/ReiginaldoRosa/PPW-II-TDS.git](https://github.com/ReiginaldoRosa/PPW-II-TDS.git)
   cd PPW-II-TDS
   git checkout neuroavc-monitor
# API-REST

API de gerenciamento de tarefas usando FastAPI, PostgreSQL, SQLAlchemy e Alembic.

## Requisitos

- Python 3.12+
- Docker com Docker Compose
- Git

## Configuração local

1. Crie o ambiente virtual e instale dependências:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Crie o `.env` a partir do exemplo e altere a senha:

   ```bash
   cp .env.example .env
   ```

3. Inicie o banco:

   ```bash
   docker compose up -d db
   ```

4. Gere a primeira migração (após conferir a configuração do banco):

   ```bash
   alembic revision --autogenerate -m "create tasks table"
   alembic upgrade head
   ```

5. Inicie a API:

   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

No Codespaces, abra a porta 8000 pela aba **Ports**. Documentação: `/docs`.

## Endpoints

- `GET /health` — saúde básica do processo
- `GET /ready` — verifica conexão com o banco
- `POST /tasks/` — cria tarefa
- `GET /tasks/` — lista tarefas (`skip`, `limit`)
- `GET /tasks/{task_id}` — consulta tarefa
- `PATCH /tasks/{task_id}` — atualiza parcialmente
- `DELETE /tasks/{task_id}` — exclui tarefa

## Testes

```bash
pytest
```

## Segurança e produção

- Nunca comite `.env` ou credenciais.
- Configure `DATABASE_URL` usando o gerenciador de segredos do ambiente de deploy.
- Use HTTPS, monitore logs e configure backups do PostgreSQL.
- Revise a migração gerada antes de aplicar em produção.
- Esta base é um ponto de partida; antes de uso público, acrescente autenticação/autorização se houver dados por usuário, limites de requisição e monitoramento.

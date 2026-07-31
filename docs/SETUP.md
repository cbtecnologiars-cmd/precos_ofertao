# Pricing Intelligence — Setup do Ambiente

Guia para continuar o desenvolvimento em outro computador, a partir do que já está no GitHub (`https://github.com/cbtecnologiars-cmd/precos_ofertao`).

---

## Estado atual do projeto (2026-07-31)

- Documentação completa em `docs/`: `PRODUCT.md`, `ARCHITECTURE.md`, `DATABASE.md`, `ROADMAP.md`.
- Estrutura de pastas de `backend/`, `frontend/`, `database/`, `docker/`, `tests/` criada.
- Backend FastAPI funcional, mas só com o endpoint `/health` (testado e validado localmente).
- Models SQLAlchemy de `empresas` e `usuarios` criados.
- Alembic configurado, com a migration inicial escrita à mão (`empresas`, `usuarios`, extensão PostGIS) — **ainda não aplicada em nenhum banco**, porque não havia PostgreSQL/Docker disponíveis na máquina onde foi desenvolvido.
- Frontend: só a estrutura de pastas, nenhum código React ainda.
- **Nenhuma funcionalidade de negócio está pronta ainda** (sem login, cadastros, pesquisa de preços ou dashboard). Estamos na Fase 1 do `ROADMAP.md`.

---

## Passo 1 — Clonar o repositório

```powershell
git clone https://github.com/cbtecnologiars-cmd/precos_ofertao.git
cd precos_ofertao
```

## Passo 2 — Pré-requisitos a instalar na nova máquina

- **Git** (para clonar/commitar).
- **Python 3.12** (o venv foi criado com 3.12; evite 3.13+ até validar compatibilidade das libs).
- **Node.js LTS** (quando começar o frontend).
- **Docker Desktop** (recomendado) *ou* **PostgreSQL 17 + extensão PostGIS** instalados localmente.

Se tiver `winget` disponível:
```powershell
winget install --id Python.Python.3.12
winget install --id Docker.DockerDesktop
```

## Passo 3 — Backend: ambiente virtual e dependências

```powershell
cd backend
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Passo 4 — Configurar variáveis de ambiente

Copie `.env.example` para `.env` na raiz do projeto e ajuste se necessário:

```powershell
cp ..\.env.example ..\.env
```

## Passo 5 — Subir o banco de dados

**Opção A — Docker (recomendado, já tem `docker-compose.yml` pronto na raiz):**
```powershell
cd ..
docker compose up -d
```

**Opção B — PostgreSQL instalado localmente:** crie manualmente um banco `pricing_intelligence` com usuário/senha batendo com o `.env`, e habilite a extensão PostGIS (`CREATE EXTENSION postgis;`) — ou deixe a migration inicial fazer isso (ela já contém esse comando).

## Passo 6 — Aplicar as migrations

```powershell
cd backend
.\.venv\Scripts\alembic.exe upgrade head
```

Isso deve criar as tabelas `empresas` e `usuarios` no banco. **Este passo ainda não foi testado** — se der erro, o mais provável é falta de conexão com o banco (revisar `.env`) ou a extensão PostGIS não disponível na imagem/instalação usada.

## Passo 7 — Rodar e validar o backend

```powershell
.\.venv\Scripts\uvicorn.exe app.main:app --reload
```

Testar no navegador:
- `http://127.0.0.1:8000/health`
- `http://127.0.0.1:8000/docs`

---

## Próximas etapas de desenvolvimento (conforme `ROADMAP.md`)

Depois de validar o banco, seguir a partir da **Fase 2** do roadmap:

1. Criar `schemas/`, `services/` e `repositories/` para `usuarios` e implementar autenticação JWT (login).
2. Criar models/migrations de `categorias`, `marcas`, `produtos`.
3. CRUD de Produtos, Categorias e Marcas (API).
4. Criar models/migrations de `concorrentes`, `lojas_concorrentes`, `lojas`.
5. Seed inicial dos concorrentes monitorados: Viezzer, Macromix, Fort Atacadista, Via Atacadista, Rissul, Unisuper.
6. Só depois disso entra a Fase 3 (pesquisa de preços — a funcionalidade de comparação em si).

Ver detalhamento completo em `docs/ROADMAP.md`.

---

## Preparação para o VPS

Como o destino final é um VPS, vale já ir alinhando estas decisões (podem ser resolvidas antes ou depois de terminar a Fase 2, não bloqueiam o desenvolvimento local):

- [ ] Escolher o provedor de VPS e o tamanho da instância (mínimo sugerido: 2 vCPU / 4GB RAM para rodar Postgres + backend + frontend).
- [ ] Escolher o SO do VPS (recomendado: Ubuntu LTS).
- [ ] Definir domínio (se houver) e certificado SSL (Let's Encrypt via Nginx/Certbot).
- [ ] Confirmar que o VPS terá Docker + Docker Compose instalados — o mesmo `docker-compose.yml` usado localmente serve de base para produção, com um `docker-compose.prod.yml` separado depois para adicionar o backend, frontend buildado e Nginx.
- [ ] Definir estratégia de backup do PostgreSQL (crítico, pois vai guardar histórico de preços).
- [ ] Gerar um `SECRET_KEY` de produção (diferente do `.env.example`) e nunca commitar `.env` real no Git.

O fluxo de deploy documentado em `ARCHITECTURE.md` (seção "Deploy") é:
```
Docker → Servidor Linux → PostgreSQL → Nginx → Internet
```

Quando chegar a hora, o ideal é containerizar também o backend (Dockerfile) e o frontend (build estático servido pelo Nginx), e usar GitHub Actions (ou deploy manual via SSH) para publicar a partir do `main`.

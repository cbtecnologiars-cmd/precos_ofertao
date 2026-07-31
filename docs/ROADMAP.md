# Pricing Intelligence — Roadmap

Versão: 1.0

---

## Objetivo

Definir a ordem de execução do projeto, do ambiente inicial até o MVP e as evoluções futuras, com base no que já está definido em `PRODUCT.md`, `ARCHITECTURE.md` e `DATABASE.md`.

Princípio geral: **banco de dados e cadastros antes de IA**. A IA só entra depois de existir histórico real de preços para analisar.

---

## Fase 0 — Preparação do Ambiente

- [ ] Instalar VS Code, Git, Python 3.13, Node.js LTS, PostgreSQL 17, Docker Desktop.
- [ ] Criar repositório `pricing-intelligence` no GitHub.
- [ ] Criar estrutura de pastas (`backend/`, `frontend/`, `database/`, `docs/`, `docker/`, `tests/`).
- [ ] Versionar `PRODUCT.md`, `ARCHITECTURE.md`, `DATABASE.md`, `ROADMAP.md` em `docs/`.
- [ ] Configurar `docker-compose.yml` (PostgreSQL + PostGIS).

---

## Fase 1 — Fundação (Backend + Auth)

- [ ] Configurar projeto FastAPI (`core/config.py`, `core/database.py`).
- [ ] Configurar Alembic e gerar migrations iniciais a partir de `DATABASE.md` (`empresas`, `usuarios`).
- [ ] Implementar autenticação JWT (`core/security.py`, `core/jwt.py`).
- [ ] Implementar perfis de permissão: administrador, comprador, gerente, consulta.
- [ ] Configurar projeto React + TypeScript + Vite + Bootstrap.
- [ ] Tela de Login integrada à API.

**Entregável:** login funcional com controle de acesso por perfil.

---

## Fase 2 — Cadastros Base

- [ ] Migrations e models: `categorias`, `marcas`, `produtos`.
- [ ] CRUD de Produtos, Categorias e Marcas (API + telas).
- [ ] Migrations e models: `concorrentes`, `lojas_concorrentes`, `lojas` (próprias).
- [ ] CRUD de Concorrentes e Lojas, com localização (lat/long).
- [ ] Seed inicial dos concorrentes monitorados: Viezzer, Macromix, Fort Atacadista, Via Atacadista, Rissul, Unisuper.

**Entregável:** base cadastral completa para começar a registrar pesquisas de preço.

---

## Fase 3 — Pesquisa de Preços (núcleo do produto)

- [ ] Migrations e models: `fontes_coleta`, `pesquisas`, `pesquisa_itens`, `precos_proprios`.
- [ ] Tela de pesquisa: Produto → Meu preço → Preço concorrente → Salvar.
- [ ] Registro da origem/fonte de cada preço coletado (URL, tipo de fonte).
- [ ] Histórico de preços por produto e por concorrente.
- [ ] Comparação simples entre concorrentes na tela de pesquisa.

**Entregável:** equipe de compras já consegue registrar e consultar preços manualmente, com histórico.

---

## Fase 4 — Dashboard e Indicadores

- [ ] Views de apoio (`vw_comparativo_concorrentes`, `vw_evolucao_precos`, `vw_ranking_competitividade`).
- [ ] Dashboard: comparativo entre concorrentes.
- [ ] Dashboard: evolução histórica de preços.
- [ ] Dashboard: produtos acima/abaixo da média.
- [ ] Dashboard: ranking de competitividade.

**Entregável:** diretoria e gerência comercial com visão consolidada, sem depender de planilhas.

---

## Fase 5 — Motor de Precificação (regras, sem IA)

- [ ] Migrations e models: `regras_precificacao`.
- [ ] Cadastro de margem mínima/máxima por produto ou global.
- [ ] Marcação de produtos KVI (alta sensibilidade de preço).
- [ ] Definição de concorrente prioritário por produto/categoria.
- [ ] Serviço `precificacao_service.py` aplicando as regras sobre os dados coletados.

**Entregável:** sugestão de preço baseada em regras determinísticas, ainda sem IA.

---

## Fase 6 — Inteligência Artificial

- [ ] Integração com OpenAI API (`ia_service.py`).
- [ ] Migrations e models: `sugestoes_preco`.
- [ ] Geração de sugestões de preço com justificativa textual.
- [ ] Fluxo de aceite/rejeição da sugestão pelo usuário (auditável).
- [ ] Questionamentos inteligentes de apoio à decisão (chat/insights no dashboard).

**Entregável:** sugestões de precificação com IA, treinadas sobre dados reais já acumulados.

---

## Fase 7 — Automação de Coleta

- [ ] Scraping automatizado dos sites dos concorrentes (Playwright/BeautifulSoup), respeitando termos de uso.
- [ ] Agendamento periódico de coleta.
- [ ] OCR de encartes/PDFs (`ocr_service.py`, PaddleOCR/OpenCV).
- [ ] Importação de preços via Excel/PDF manual.
- [ ] Marcação de confiabilidade e revisão manual de itens coletados automaticamente.

**Entregável:** redução do trabalho manual de pesquisa de preços.

---

## Fase 8 — Escala e Integrações

- [ ] `logs_auditoria` para rastreabilidade completa.
- [ ] API para integração com ERP (importação de custos).
- [ ] Evolução multi-tenant real (onboarding de novas empresas além do Ofertão).
- [ ] Dashboards avançados / relatórios exportáveis.
- [ ] Aplicação mobile.

**Entregável:** produto pronto para operar como SaaS, se essa direção for confirmada.

---

## Fora de Escopo por Enquanto

- Múltiplas empresas simultâneas em produção (a arquitetura já prevê via `empresa_id`, mas o uso inicial é só o Ofertão).
- OCR e scraping automatizado antes de haver processo manual validado.
- IA antes de existir histórico real de preços no banco.

# Pricing Intelligence — Arquitetura do Sistema

Versão: 1.0

---

## Objetivo

Definir a arquitetura de software do sistema Pricing Intelligence.

A arquitetura deve permitir:

- Fácil manutenção.
- Escalabilidade.
- Separação entre regras de negócio e interface.
- Integração futura com ERP.
- Integração futura com IA.
- Evolução para modelo SaaS (multi-tenant).

Abordagem escolhida: **monólito modular** em FastAPI. Sem microsserviços no início — mais simples de manter e capaz de crescer bastante antes de exigir divisão.

---

## Arquitetura Geral

```
                React + TypeScript
                        │
                  REST API (HTTPS)
                        │
                 FastAPI (Python)
                        │
        ┌───────────────┼────────────────┐
        │               │                │
   Services       Repositories      Authentication
        │               │                │
        └───────────────┼────────────────┘
                        │
                 PostgreSQL
                        │
                   PostGIS
```

## Arquitetura em Camadas

```
Frontend
   ↓
API
   ↓
Services (regras de negócio)
   ↓
Repositories (acesso a dados)
   ↓
Banco de Dados
```

---

## Frontend

**Tecnologias:** React, TypeScript, Vite, Bootstrap, Axios, React Router.

**Responsável por:**

- Login
- Dashboard
- Cadastros
- Pesquisa de preços
- Relatórios

> O Frontend **não** acessa o banco diretamente. Toda comunicação passa pela API.

---

## Backend

**Tecnologias:** Python, FastAPI, SQLAlchemy, Alembic, Pydantic, JWT.

**Responsável por:**

- Regras de negócio
- Autenticação e autorização
- Consultas e agregações
- Integrações externas
- IA (sugestão de preços)
- OCR (leitura de encartes)

---

## Banco de Dados

**PostgreSQL** + extensão **PostGIS**.

Motivos:

- Bom desempenho em consultas relacionais e analíticas.
- Suporte nativo a consultas geográficas (lojas/concorrentes próximos).
- Escalável para grandes volumes.
- Adequado para série histórica de preços.

---

## Estrutura do Projeto

```
precos_ofertao/
├── backend/
├── frontend/
├── database/
├── docs/
├── docker/
└── tests/
```

### Backend

```
backend/
└── app/
    ├── api/
    ├── models/
    ├── schemas/
    ├── services/
    ├── repositories/
    ├── core/
    ├── utils/
    └── main.py
```

**api/** — rotas HTTP, um arquivo por domínio:

```
auth.py
produtos.py
concorrentes.py
pesquisas.py
dashboard.py
usuarios.py
configuracoes.py
```

**models/** — entidades ORM (SQLAlchemy):

```
produto.py
categoria.py
marca.py
usuario.py
empresa.py
concorrente.py
pesquisa.py
pesquisa_item.py
```

**schemas/** — contratos de entrada/saída (Pydantic):

```
produto_schema.py
usuario_schema.py
pesquisa_schema.py
concorrente_schema.py
```

**services/** — regra de negócio vive aqui:

```
produto_service.py
pesquisa_service.py
dashboard_service.py
precificacao_service.py
ia_service.py
ocr_service.py
```

**repositories/** — camada responsável por acessar o banco:

```
produto_repository.py
pesquisa_repository.py
usuario_repository.py
```

**core/** — configurações globais:

```
config.py
security.py
database.py
jwt.py
logging.py
```

**utils/**

```
helpers.py
validators.py
constants.py
```

### Frontend

```
frontend/
└── src/
    ├── components/   (Navbar, Sidebar, Card, Tabela, Modal, Filtros, Mapa)
    ├── pages/        (Dashboard, Produtos, Concorrentes, Pesquisas, Relatórios, Usuários, Configurações)
    ├── layouts/
    ├── hooks/
    ├── services/
    ├── routes/
    ├── assets/
    └── App.tsx
```

---

## Fluxo da Aplicação

```
Usuário → React → FastAPI → Service → Repository → PostgreSQL
```

---

## Módulo de Coleta de Dados

Hoje a busca de preços é feita na internet, mas o sistema deve prever múltiplas fontes desde já, todas padronizadas por este módulo:

```
Coleta
├── Scraping (Playwright, BeautifulSoup, Requests)
├── APIs
├── PDF
├── OCR (PaddleOCR, OpenCV)
├── Importação Excel
└── Pesquisa Manual
```

---

## Motor de Regras (Precificação)

Módulo dedicado — o "cérebro" da aplicação — em vez de lógica de precificação espalhada pelo sistema:

```
Motor de Regras
   ↓
Margem mínima
   ↓
Margem máxima
   ↓
Concorrentes prioritários
   ↓
Produtos KVI
   ↓
Promoções
   ↓
Sugestão de preço
```

---

## Segurança

- JWT para autenticação.
- Senhas com hash (bcrypt).
- HTTPS em produção.
- Perfis de permissão:
  - Administrador
  - Comprador
  - Gerente
  - Consulta

---

## Escalabilidade (Multi-Tenant)

O sistema deverá suportar futuramente:

- Múltiplas empresas.
- Múltiplas lojas.
- Múltiplos usuários.
- Milhares de produtos.
- Milhões de registros históricos.

Toda tabela deverá possuir a coluna `empresa_id` para viabilizar a arquitetura multi-tenant sem reescrever a aplicação.

---

## Funcionalidades Futuras

```
OCR  → Leitura automática de encartes
IA   → Sugestão de preços
ERP  → Importação de custos
API  → Integração externa
```

---

## Deploy

**Fase inicial (desenvolvimento local):**

```
VS Code → Docker Desktop → PostgreSQL Local
```

**Fase futura (produção):**

```
Docker → Servidor Linux → PostgreSQL → Nginx → Internet
```

---

## Princípios

- Separação de responsabilidades.
- Código reutilizável.
- Baixo acoplamento, alta coesão.
- Documentação obrigatória.
- Testes automatizados.
- Escalabilidade desde a primeira versão.

---

## Próximo Documento Recomendado

Antes de iniciar a implementação, criar `DATABASE.md` com todas as tabelas, relacionamentos e índices — essencial dado o volume de histórico de preços, concorrentes, múltiplas lojas e análises previstas.

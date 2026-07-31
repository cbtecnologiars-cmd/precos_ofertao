# Pricing Intelligence — Modelo de Dados

Versão: 1.0

---

## Objetivo

Definir a estrutura do banco de dados do sistema Pricing Intelligence: tabelas, relacionamentos, índices e convenções.

Banco: **PostgreSQL** + extensão **PostGIS** (consultas geográficas entre lojas próprias e concorrentes).

---

## Convenções

- Chave primária: `id BIGSERIAL`.
- Toda tabela de negócio possui `empresa_id` (prepara o sistema para multi-tenant/SaaS, conforme `ARCHITECTURE.md`).
- Exclusão lógica via coluna `ativo BOOLEAN DEFAULT TRUE` (evita apagar histórico).
- Timestamps padrão: `criado_em TIMESTAMP DEFAULT now()`, `atualizado_em TIMESTAMP`.
- Valores monetários: `NUMERIC(10,2)`. Percentuais/margens: `NUMERIC(5,2)`.
- Coordenadas geográficas: `geography(Point, 4326)` (PostGIS).
- Nomes de tabelas e colunas em `snake_case`, no singular quando representam conceito e no plural para a tabela (`produto` → `produtos`).

---

## Diagrama de Entidades (visão geral)

```mermaid
erDiagram
    EMPRESAS ||--o{ USUARIOS : possui
    EMPRESAS ||--o{ PRODUTOS : possui
    EMPRESAS ||--o{ LOJAS : possui
    EMPRESAS ||--o{ CONCORRENTES : monitora
    EMPRESAS ||--o{ PESQUISAS : registra

    CATEGORIAS ||--o{ CATEGORIAS : subcategoria
    CATEGORIAS ||--o{ PRODUTOS : classifica
    MARCAS ||--o{ PRODUTOS : classifica

    CONCORRENTES ||--o{ LOJAS_CONCORRENTES : possui
    FONTES_COLETA ||--o{ PESQUISA_ITENS : origem

    PRODUTOS ||--o{ PESQUISAS : referencia
    PRODUTOS ||--o{ PRECOS_PROPRIOS : historico
    PRODUTOS ||--o{ REGRAS_PRECIFICACAO : configura
    PRODUTOS ||--o{ SUGESTOES_PRECO : gera

    LOJAS ||--o{ PRECOS_PROPRIOS : pratica

    PESQUISAS ||--o{ PESQUISA_ITENS : contem
    CONCORRENTES ||--o{ PESQUISA_ITENS : cotado_em
    LOJAS_CONCORRENTES ||--o{ PESQUISA_ITENS : cotado_em

    USUARIOS ||--o{ PESQUISAS : realiza
    USUARIOS ||--o{ LOGS_AUDITORIA : gera
```

---

## Tabelas

### empresas

Tenant do sistema (multi-tenant).

| Coluna | Tipo | Observação |
|---|---|---|
| id | BIGSERIAL PK | |
| nome | VARCHAR(150) | NOT NULL |
| cnpj | VARCHAR(20) | UNIQUE |
| ativo | BOOLEAN | DEFAULT TRUE |
| criado_em | TIMESTAMP | DEFAULT now() |

---

### usuarios

| Coluna | Tipo | Observação |
|---|---|---|
| id | BIGSERIAL PK | |
| empresa_id | BIGINT FK → empresas | NOT NULL |
| nome | VARCHAR(150) | NOT NULL |
| email | VARCHAR(150) | UNIQUE, NOT NULL |
| senha_hash | VARCHAR(255) | bcrypt |
| perfil | VARCHAR(20) | CHECK: `administrador`, `comprador`, `gerente`, `consulta` |
| ativo | BOOLEAN | DEFAULT TRUE |
| criado_em | TIMESTAMP | DEFAULT now() |
| atualizado_em | TIMESTAMP | |

Índices: `UNIQUE(email)`, `INDEX(empresa_id)`.

---

### categorias

| Coluna | Tipo | Observação |
|---|---|---|
| id | BIGSERIAL PK | |
| empresa_id | BIGINT FK → empresas | NOT NULL |
| nome | VARCHAR(100) | NOT NULL |
| categoria_pai_id | BIGINT FK → categorias | NULL (permite hierarquia) |
| ativo | BOOLEAN | DEFAULT TRUE |

---

### marcas

| Coluna | Tipo | Observação |
|---|---|---|
| id | BIGSERIAL PK | |
| empresa_id | BIGINT FK → empresas | NOT NULL |
| nome | VARCHAR(100) | NOT NULL |
| ativo | BOOLEAN | DEFAULT TRUE |

---

### produtos

| Coluna | Tipo | Observação |
|---|---|---|
| id | BIGSERIAL PK | |
| empresa_id | BIGINT FK → empresas | NOT NULL |
| nome | VARCHAR(200) | NOT NULL |
| descricao | TEXT | |
| categoria_id | BIGINT FK → categorias | NULL |
| marca_id | BIGINT FK → marcas | NULL |
| codigo_barras | VARCHAR(14) | EAN-13/EAN-8, único por empresa |
| unidade_medida | VARCHAR(10) | UN, KG, L, CX... |
| kvi | BOOLEAN | DEFAULT FALSE — produto "Key Value Item" (alta sensibilidade de preço) |
| ativo | BOOLEAN | DEFAULT TRUE |
| criado_em | TIMESTAMP | DEFAULT now() |

Índices: `UNIQUE(empresa_id, codigo_barras)`, `INDEX(categoria_id)`, `INDEX(marca_id)`.

---

### lojas

Lojas próprias (prevê expansão multi-loja do Ofertão).

| Coluna | Tipo | Observação |
|---|---|---|
| id | BIGSERIAL PK | |
| empresa_id | BIGINT FK → empresas | NOT NULL |
| nome | VARCHAR(150) | NOT NULL |
| endereco | VARCHAR(255) | |
| cidade | VARCHAR(100) | |
| localizacao | geography(Point,4326) | lat/long |
| ativo | BOOLEAN | DEFAULT TRUE |

Índice espacial: `GIST(localizacao)`.

---

### concorrentes

| Coluna | Tipo | Observação |
|---|---|---|
| id | BIGSERIAL PK | |
| empresa_id | BIGINT FK → empresas | NOT NULL |
| nome | VARCHAR(150) | NOT NULL (ex.: Viezzer, Macromix, Fort Atacadista, Via Atacadista, Rissul, Unisuper) |
| site_url | VARCHAR(255) | fonte de coleta padrão |
| ativo | BOOLEAN | DEFAULT TRUE |

---

### lojas_concorrentes

Unidades físicas de cada concorrente (necessário para comparação por proximidade via PostGIS).

| Coluna | Tipo | Observação |
|---|---|---|
| id | BIGSERIAL PK | |
| concorrente_id | BIGINT FK → concorrentes | NOT NULL |
| nome | VARCHAR(150) | |
| endereco | VARCHAR(255) | |
| cidade | VARCHAR(100) | |
| localizacao | geography(Point,4326) | lat/long |
| ativo | BOOLEAN | DEFAULT TRUE |

Índice espacial: `GIST(localizacao)`.

---

### fontes_coleta

Padroniza a origem de cada preço coletado (módulo de Coleta de Dados do `ARCHITECTURE.md`).

| Coluna | Tipo | Observação |
|---|---|---|
| id | BIGSERIAL PK | |
| nome | VARCHAR(100) | NOT NULL |
| tipo | VARCHAR(20) | CHECK: `scraping`, `api`, `pdf`, `ocr`, `excel`, `manual` |
| descricao | VARCHAR(255) | |

---

### pesquisas

Representa uma sessão de pesquisa de preço para um produto.

| Coluna | Tipo | Observação |
|---|---|---|
| id | BIGSERIAL PK | |
| empresa_id | BIGINT FK → empresas | NOT NULL |
| produto_id | BIGINT FK → produtos | NOT NULL |
| usuario_id | BIGINT FK → usuarios | NOT NULL |
| data_pesquisa | TIMESTAMP | DEFAULT now() |
| observacao | TEXT | |

Índices: `INDEX(produto_id)`, `INDEX(empresa_id, data_pesquisa)`.

---

### pesquisa_itens

Cada preço de concorrente coletado dentro de uma pesquisa — base do histórico e dos comparativos do dashboard.

| Coluna | Tipo | Observação |
|---|---|---|
| id | BIGSERIAL PK | |
| pesquisa_id | BIGINT FK → pesquisas | NOT NULL |
| concorrente_id | BIGINT FK → concorrentes | NOT NULL |
| loja_concorrente_id | BIGINT FK → lojas_concorrentes | NULL |
| fonte_id | BIGINT FK → fontes_coleta | NOT NULL |
| preco | NUMERIC(10,2) | NOT NULL |
| url_origem | TEXT | link da fonte pública consultada |
| data_coleta | TIMESTAMP | DEFAULT now() |
| confiavel | BOOLEAN | DEFAULT TRUE — flag para revisão manual |

Índices: `INDEX(pesquisa_id)`, `INDEX(concorrente_id, data_coleta)` (evolução histórica por concorrente).

---

### precos_proprios

Histórico de preço/custo/margem praticados pelo Ofertão.

| Coluna | Tipo | Observação |
|---|---|---|
| id | BIGSERIAL PK | |
| empresa_id | BIGINT FK → empresas | NOT NULL |
| produto_id | BIGINT FK → produtos | NOT NULL |
| loja_id | BIGINT FK → lojas | NOT NULL |
| preco | NUMERIC(10,2) | NOT NULL |
| custo | NUMERIC(10,2) | |
| margem | NUMERIC(5,2) | calculada: `(preco - custo) / preco` |
| data_vigencia | DATE | NOT NULL |
| criado_em | TIMESTAMP | DEFAULT now() |

Índices: `INDEX(produto_id, data_vigencia)`.

---

### regras_precificacao

Configuração do Motor de Regras (`ARCHITECTURE.md`).

| Coluna | Tipo | Observação |
|---|---|---|
| id | BIGSERIAL PK | |
| empresa_id | BIGINT FK → empresas | NOT NULL |
| produto_id | BIGINT FK → produtos | NULL — `NULL` = regra global |
| margem_minima | NUMERIC(5,2) | |
| margem_maxima | NUMERIC(5,2) | |
| concorrente_prioritario_id | BIGINT FK → concorrentes | NULL |
| ativo | BOOLEAN | DEFAULT TRUE |

---

### sugestoes_preco

Saída do motor de precificação/IA.

| Coluna | Tipo | Observação |
|---|---|---|
| id | BIGSERIAL PK | |
| empresa_id | BIGINT FK → empresas | NOT NULL |
| produto_id | BIGINT FK → produtos | NOT NULL |
| preco_sugerido | NUMERIC(10,2) | NOT NULL |
| margem_estimada | NUMERIC(5,2) | |
| justificativa | TEXT | texto gerado pela IA/motor de regras |
| gerado_em | TIMESTAMP | DEFAULT now() |
| aceito | BOOLEAN | NULL até revisão humana |
| usuario_revisao_id | BIGINT FK → usuarios | NULL |

---

### logs_auditoria

Rastreabilidade de alterações sensíveis (preços, cadastros, permissões).

| Coluna | Tipo | Observação |
|---|---|---|
| id | BIGSERIAL PK | |
| empresa_id | BIGINT FK → empresas | NOT NULL |
| usuario_id | BIGINT FK → usuarios | NOT NULL |
| acao | VARCHAR(50) | `create`, `update`, `delete` |
| entidade | VARCHAR(50) | nome da tabela afetada |
| entidade_id | BIGINT | |
| dados_anteriores | JSONB | |
| dados_novos | JSONB | |
| criado_em | TIMESTAMP | DEFAULT now() |

---

## Views para o Dashboard (futuro)

Consultas consolidadas para evitar lógica pesada no backend:

- `vw_comparativo_concorrentes` — último preço por produto/concorrente.
- `vw_evolucao_precos` — série histórica agregada por produto.
- `vw_ranking_competitividade` — posição do Ofertão frente aos concorrentes por produto/categoria.

---

## Estratégia Multi-Tenant

- Toda query de negócio filtra por `empresa_id` na camada de `repositories/`.
- Nenhuma tabela de negócio deve ser consultada sem esse filtro — evita vazamento de dados entre empresas quando o sistema evoluir para SaaS.

---

## Próximos Passos

1. Traduzir estas tabelas em migrations do Alembic.
2. Criar os `models/` do SQLAlemy espelhando esta estrutura (ver `ARCHITECTURE.md`).
3. Popular `fontes_coleta` e `concorrentes` com os dados iniciais (Viezzer, Macromix, Fort Atacadista, Via Atacadista, Rissul, Unisuper).

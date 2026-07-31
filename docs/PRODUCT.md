# Pricing Intelligence

Sistema inteligente para comparar preços da região de Canoas, focado inicialmente nos concorrentes localizados próximos ao Supermercado Ofertão.

---

# Objetivo

Desenvolver uma aplicação web para auxiliar o Supermercado Ofertão na tomada de decisão sobre precificação, comparando seus preços com os principais concorrentes da região de Canoas.

Inicialmente, o sistema será exclusivo para uso interno da equipe de compras do Ofertão.

---

# Público

Supermercado Ofertão – Canoas/RS

Usuários iniciais:

- Equipe de Compras
- Gerência Comercial
- Diretoria

---

# Concorrentes Monitorados

Inicialmente o sistema deverá monitorar apenas:

- Viezzer
- Macromix
- Fort Atacadista
- Via Atacadista
- Rissul
- Unisuper

A aplicação deverá permitir a inclusão de novos concorrentes futuramente.

---

# Funcionalidades

## Pesquisa de preços

- Buscar preços em fontes públicas e confiáveis.
- Registrar a origem da informação.
- Armazenar histórico de preços.
- Comparar preços entre concorrentes.

## Inteligência de Precificação

- Sugerir preços de venda.
- Gerar indicadores de competitividade.
- Auxiliar na definição da estratégia de preços.
- Realizar questionamentos inteligentes para apoiar a tomada de decisão.

## Dashboard

- Comparativo entre concorrentes.
- Evolução histórica dos preços.
- Produtos acima e abaixo da média.
- Ranking de competitividade.

---

# Tecnologias

## Front-end

- React
- TypeScript
- Vite
- Bootstrap 5
- Axios
- React Router

## Back-end

- Python 3
- FastAPI
- SQLAlchemy
- Pydantic
- Alembic

## Banco de Dados

- PostgreSQL
- PostGIS (consultas geográficas)

## Inteligência Artificial

- OpenAI API
- Motor de regras de precificação

## Coleta de Dados

- Playwright
- BeautifulSoup
- Requests

## OCR (Futuro)

- PaddleOCR
- OpenCV

## Mapas

- Leaflet
- OpenStreetMap

## Segurança

- JWT
- Hash de senhas com bcrypt

## Infraestrutura

- Docker
- Docker Compose
- Git
- GitHub

## Ambiente de Desenvolvimento

- Visual Studio Code
- Python
- Node.js LTS
- PostgreSQL
- Docker Desktop

---

# Arquitetura

Aplicação Web

```
React
        │
        ▼
FastAPI
        │
        ▼
PostgreSQL
        │
        ▼
Motor de Precificação
        │
        ▼
Inteligência Artificial
```

---

# Escalabilidade

A aplicação será desenvolvida inicialmente para uso interno do Supermercado Ofertão.

Desde o início, a arquitetura deverá permitir evolução para um modelo SaaS, suportando múltiplas empresas sem necessidade de reescrever a aplicação.

---

# Objetivos Futuros

- OCR para leitura automática de encartes.
- Comparação automática de preços.
- Importação de arquivos PDF.
- API para integração com ERP.
- Dashboards avançados.
- Aplicação mobile.
- Inteligência Artificial para recomendações de precificação.
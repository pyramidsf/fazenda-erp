# FrutiSys

Sistema ERP voltado para a gestão de pomares, com funcionalidades para controle de estoque, monitoramento da produção, organização de insumos e apoio à tomada de decisão no ambiente agrícola.

## Módulos
- **Dashboard** — visão geral com fluxo de caixa e alertas
- **Financeiro** — lançamentos de receitas e despesas, categorias, fluxo mensal
- **Estoque** — itens, movimentações (entrada/saída/ajuste), alertas de mínimo
- **Recursos Humanos** — funcionários, registro de ponto, cálculo de folha
- **Produção Agrícola** — talhões, safras, aplicações de campo

## Instalação rápida

### 1. Pré-requisitos
- Python 3.12 
- pip

### 2. Instalar versão 3.12 do Python e ativar ambeinte virtual

```bash
brew install python@3.12
/opt/homebrew/bin/python3.12 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar dependências
```bash
cd app
pip install -r requirements.txt
```

### 3. Rodar o sistema
```bash
python run.py
```

### 4. Acessar
Abra o navegador em: **http://localhost:8000**

A documentação da API estará em: http://localhost:8000/docs

---

## Estrutura do projeto

```
app/
├── run.py                  # Inicializador
├── requirements.txt
├── fazenda.db              # Banco SQLite (criado automaticamente)
├── backend/
│   ├── main.py             # FastAPI app
│   ├── database.py         # Conexão e sessão SQLAlchemy
│   ├── models.py           # Modelos do banco de dados
│   ├── schemas.py          # Schemas Pydantic (validação)
│   └── routers/
│       ├── dashboard.py
│       ├── financeiro.py
│       ├── estoque.py
│       ├── rh.py
│       └── producao.py
└── frontend/
    └── index.html          # Interface completa (SPA)
```

---

## Banco de dados

O sistema usa **SQLite** por padrão — o arquivo `fazenda.db` é criado automaticamente na primeira execução. Não requer configuração.

Para migrar para PostgreSQL, altere a variável de ambiente:
```bash
DATABASE_URL=postgresql://usuario:senha@localhost/fazenda python run.py
```

---

## Backup

Basta copiar o arquivo `fazenda.db` — ele contém todos os dados.

---

## API REST

Todos os endpoints estão documentados em `/docs` (Swagger UI).

Exemplos:
- `GET /api/dashboard/resumo` — resumo do dashboard
- `GET /api/financeiro/lancamentos` — lista lançamentos
- `POST /api/estoque/itens` — cadastra item no estoque
- `GET /api/rh/folha/4/2025` — calcula folha de abril/2025

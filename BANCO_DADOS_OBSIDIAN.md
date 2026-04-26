---
title: Banco de Dados - PECCAI API
tags: [banco-de-dados, fastapi, sqlalchemy, sqlite]
created: 2026-04-26
---

# Banco de Dados - PECCAI API

## 1. Visao Geral

- Banco atual: SQLite
- URL de conexao: `sqlite:///./peccai.db`
- Arquivo fisico esperado: `peccai.db` na raiz do projeto
- ORM: SQLAlchemy
- Base declarativa usada pelos modelos: `Base` de `fast_peccai_api/database.py`

## 2. Entidades

As tabelas mapeadas no arquivo `fast_peccai_api/model.py` sao:

1. `categoria`
2. `estabelecimento`
3. `menu`
4. `pedido`
5. `item_pedido`
6. `pagamento`

---

## 3. Dicionario de Dados

### 3.1 Tabela `categoria`

- `id`: Integer, PK, autoincrement
- `nome`: String, not null

Relacionamentos:
- 1:N com `menu` (`categoria.menus`)

### 3.2 Tabela `estabelecimento`

- `id`: Integer, PK, autoincrement
- `nome_loja`: String, not null
- `chave_pix`: String, not null
- `nome_titular`: String, not null
- `email`: String, unique, index, not null
- `password_hash`: String, not null
- `created_at`: DateTime, default `now()` no banco

Relacionamentos:
- 1:N com `menu` (`estabelecimento.menus`)
- 1:N com `pedido` (`estabelecimento.pedidos`)

### 3.3 Tabela `menu`

- `id`: Integer, PK, autoincrement
- `nome`: String, not null
- `preco`: Numeric(10,2), not null
- `url_imagem`: String, nullable
- `descricao`: String, nullable
- `is_disponivel`: Boolean, default `True`
- `created_at`: DateTime, default `now()` no banco
- `updated_at`: DateTime, atualiza com `now()` em update
- `id_categoria`: Integer, FK -> `categoria.id`, not null
- `id_estabelecimento`: Integer, FK -> `estabelecimento.id`, not null

Relacionamentos:
- N:1 com `categoria` (`menu.categoria`)
- N:1 com `estabelecimento` (`menu.estabelecimento`)
- 1:N com `item_pedido` (`menu.itens_pedido`)

### 3.4 Tabela `pedido`

- `id`: Integer, PK, autoincrement
- `id_estabelecimento`: Integer, FK -> `estabelecimento.id`, not null
- `created_at`: DateTime, default `now()` no banco

Relacionamentos:
- N:1 com `estabelecimento` (`pedido.estabelecimento`)
- 1:N com `item_pedido` (`pedido.itens`)
- 1:N com `pagamento` (`pedido.pagamentos`)

### 3.5 Tabela `item_pedido`

- `id`: Integer, PK, autoincrement
- `id_pedido`: Integer, FK -> `pedido.id`, not null
- `id_menu`: Integer, FK -> `menu.id`, not null
- `quantidade`: Integer, not null
- `subtotal`: Numeric(10,2), not null

Relacionamentos:
- N:1 com `pedido` (`item_pedido.pedido`)
- N:1 com `menu` (`item_pedido.menu`)

### 3.6 Tabela `pagamento`

- `id`: Integer, PK, autoincrement
- `id_pedido`: Integer, FK -> `pedido.id`, not null
- `valor`: Numeric(10,2), not null
- `status_pagamento`: String, not null (ex.: `pendente`, `pago`)
- `data_hora`: DateTime, default `now()` no banco

Relacionamentos:
- N:1 com `pedido` (`pagamento.pedido`)

---

## 4. Diagrama ER (Mermaid)

```mermaid
erDiagram
    CATEGORIA ||--o{ MENU : classifica
    ESTABELECIMENTO ||--o{ MENU : oferece
    ESTABELECIMENTO ||--o{ PEDIDO : recebe
    PEDIDO ||--o{ ITEM_PEDIDO : contem
    MENU ||--o{ ITEM_PEDIDO : compoe
    PEDIDO ||--o{ PAGAMENTO : possui

    CATEGORIA {
        INT id PK
        STRING nome
    }

    ESTABELECIMENTO {
        INT id PK
        STRING nome_loja
        STRING chave_pix
        STRING nome_titular
        STRING email UK
        STRING password_hash
        DATETIME created_at
    }

    MENU {
        INT id PK
        STRING nome
        NUMERIC preco
        STRING url_imagem
        STRING descricao
        BOOLEAN is_disponivel
        DATETIME created_at
        DATETIME updated_at
        INT id_categoria FK
        INT id_estabelecimento FK
    }

    PEDIDO {
        INT id PK
        INT id_estabelecimento FK
        DATETIME created_at
    }

    ITEM_PEDIDO {
        INT id PK
        INT id_pedido FK
        INT id_menu FK
        INT quantidade
        NUMERIC subtotal
    }

    PAGAMENTO {
        INT id PK
        INT id_pedido FK
        NUMERIC valor
        STRING status_pagamento
        DATETIME data_hora
    }
```

---

## 5. Observacoes Tecnicas

- `updated_at` em `menu` possui apenas `onupdate=now()`, ou seja, pode iniciar como `NULL` no insert.
- `status_pagamento` esta como String livre; pode ser interessante futuramente usar enum para consistencia.
- O arquivo `peccai.db` so aparece apos a criacao efetiva das tabelas (ex.: `Base.metadata.create_all(bind=engine)`).

# Mermaid ER图代码

```mermaid
erDiagram
    USER ||--o{ INBOUND_RECORD : "创建"
    USER ||--o{ OUTBOUND_RECORD : "创建"
    MEDICINE ||--o{ INBOUND_RECORD : "包含"
    MEDICINE ||--o{ OUTBOUND_RECORD : "包含"
    MEDICINE ||--o{ INVENTORY : "存储"
    WAREHOUSE ||--o{ INBOUND_RECORD : "对应"
    WAREHOUSE ||--o{ OUTBOUND_RECORD : "对应"
    WAREHOUSE ||--o{ INVENTORY : "包含"

    USER {
        int id PK
        varchar username
        varchar password
        varchar role
        datetime created_at
    }

    MEDICINE {
        int id PK
        varchar name
        varchar code
        varchar category
        varchar specification
        varchar manufacturer
        decimal unit_price
        varchar unit
        date expiry_date
        varchar storage_condition
        text description
        datetime created_at
        datetime updated_at
    }

    WAREHOUSE {
        int id PK
        varchar name
        varchar location
        int capacity
        datetime created_at
    }

    INBOUND_RECORD {
        int id PK
        int medicine_id FK
        int warehouse_id FK
        int quantity
        varchar batch_no
        varchar supplier
        varchar operator
        text remark
        datetime created_at
    }

    OUTBOUND_RECORD {
        int id PK
        int medicine_id FK
        int warehouse_id FK
        int quantity
        varchar receiver
        varchar purpose
        varchar operator
        text remark
        datetime created_at
    }

    INVENTORY {
        int id PK
        int medicine_id FK
        int warehouse_id FK
        int quantity
        int min_stock
        int max_stock
        datetime updated_at
    }
```

## 单独实体的Mermaid代码

### 1. 用户实体

```mermaid
erDiagram
    USER {
        int id PK
        varchar username
        varchar password
        varchar role
        datetime created_at
    }
    USER ||--o{ INBOUND_RECORD : "创建"
    USER ||--o{ OUTBOUND_RECORD : "创建"
```

### 2. 药品实体

```mermaid
erDiagram
    MEDICINE {
        int id PK
        varchar name
        varchar code
        varchar category
        varchar specification
        varchar manufacturer
        decimal unit_price
        varchar unit
        date expiry_date
        varchar storage_condition
        text description
        datetime created_at
        datetime updated_at
    }
    MEDICINE ||--o{ INBOUND_RECORD : "包含"
    MEDICINE ||--o{ OUTBOUND_RECORD : "包含"
    MEDICINE ||--o{ INVENTORY : "存储"
```

### 3. 仓库实体

```mermaid
erDiagram
    WAREHOUSE {
        int id PK
        varchar name
        varchar location
        int capacity
        datetime created_at
    }
    WAREHOUSE ||--o{ INBOUND_RECORD : "对应"
    WAREHOUSE ||--o{ OUTBOUND_RECORD : "对应"
    WAREHOUSE ||--o{ INVENTORY : "包含"
```

### 4. 入库记录实体

```mermaid
erDiagram
    INBOUND_RECORD {
        int id PK
        int medicine_id FK
        int warehouse_id FK
        int quantity
        varchar batch_no
        varchar supplier
        varchar operator
        text remark
        datetime created_at
    }
    USER ||--o{ INBOUND_RECORD : "创建"
    MEDICINE ||--o{ INBOUND_RECORD : "包含"
    WAREHOUSE ||--o{ INBOUND_RECORD : "对应"
```

### 5. 出库记录实体

```mermaid
erDiagram
    OUTBOUND_RECORD {
        int id PK
        int medicine_id FK
        int warehouse_id FK
        int quantity
        varchar receiver
        varchar purpose
        varchar operator
        text remark
        datetime created_at
    }
    USER ||--o{ OUTBOUND_RECORD : "创建"
    MEDICINE ||--o{ OUTBOUND_RECORD : "包含"
    WAREHOUSE ||--o{ OUTBOUND_RECORD : "对应"
```

### 6. 库存实体

```mermaid
erDiagram
    INVENTORY {
        int id PK
        int medicine_id FK
        int warehouse_id FK
        int quantity
        int min_stock
        int max_stock
        datetime updated_at
    }
    MEDICINE ||--o{ INVENTORY : "存储"
    WAREHOUSE ||--o{ INVENTORY : "包含"
```

```mermaid
erDiagram
    MEDICINE ||--o{ BATCH : has
    CUSTOMER ||--o{ PRESCRIPTION : receives
    MEDICINE ||--o{ PRESCRIPTION : prescribed
    CUSTOMER ||--o{ ORDERS : places
    ORDERS ||--|{ ORDER_ITEMS : contains
    BATCH ||--o{ ORDER_ITEMS : supplies
    PRESCRIPTION ||--o{ ORDER_ITEMS : supports

    MEDICINE {
        int medicine_id PK
        string medicine_name
        string category
        boolean chronic_care
    }

    BATCH {
        int batch_id PK
        int medicine_id FK
        string batch_number
        date expiry_date
        int stock_quantity
    }

    CUSTOMER {
        int customer_id PK
        string customer_name
        string email
        string phone
    }

    PRESCRIPTION {
        int prescription_id PK
        int customer_id FK
        int medicine_id FK
        date prescribed_date
        int refill_interval_days
        int refills_allowed
        int refills_used
    }

    ORDERS {
        int order_id PK
        int customer_id FK
        date order_date
        string status
    }

    ORDER_ITEMS {
        int item_id PK
        int order_id FK
        int batch_id FK
        int prescription_id FK
        int quantity
        real unit_price
    }

    HOLIDAYS {
        int holiday_id PK
        date holiday_date
        string holiday_name
    }
```

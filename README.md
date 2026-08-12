# Supply Chain Management API

## 1. Create MySQL database

```sql
CREATE DATABASE supply_chain_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

## 2. Configure database

Open `app/database.py` and change:

```text
mysql+pymysql://root:123456@localhost/supply_chain_db
```

to match your MySQL username/password.

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 4. Run API

From the project root:

```bash
uvicorn app.main:app --reload
```

Swagger:

```text
http://127.0.0.1:8000/docs
```

## API endpoints

- POST `/warehouses`
- GET `/warehouses/{warehouse_id}`
- PATCH `/packages/{package_id}`
- DELETE `/waybills/{waybill_id}`

## Relationship

```text
Warehouse 1 --- N Package 1 --- 1 Waybill
```

The Package-Waybill relationship uses:

- `uselist=False`
- `package_id unique=True`

All write operations use transaction rollback on exceptions.

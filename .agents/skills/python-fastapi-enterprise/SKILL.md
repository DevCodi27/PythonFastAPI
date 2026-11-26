---
name: python-fastapi-enterprise
description: >-
  Enterprise FastAPI backend architecture: Clean Layered Architecture (Routers -> Services -> Repositories),
  Pydantic v2 schemas, Dependency Injection (Depends), async SQLAlchemy 2.0, and JWT Authentication.
---

# Enterprise FastAPI Backend Architecture

## 1. Clean Layered Architecture

```mermaid
flowchart TD
    Client["Client / HTTP Request"] --> Router["FastAPI Router / Endpoint\n(Dependency Injection, Route Params)"]
    Router --> SchemaValidation["Pydantic v2 Schema Validation\n(Request Deserialization & Constraints)"]
    SchemaValidation --> Service["Service Layer\n(Domain Business Rules, Workflows, Calculations)"]
    Service --> Repository["Repository Layer\n(Data Persistence: Async SQLAlchemy 2.0)"]
    Repository --> Database[(PostgreSQL / SQLite Database)]
```

### 1. Routers
- Focus exclusively on HTTP transport: URL routing, calling service dependencies via `Depends()`, and returning typed Pydantic responses.
- No direct ORM database queries inside router functions.

### 2. Pydantic v2 Schemas
- Strict data contracts for request and response serialization.
- Fast validation written in Rust (Pydantic Core).

```python
from pydantic import BaseModel, Field, ConfigDict

class ItemBaseSchema(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    sku: str = Field(..., pattern=r"^[A-Z]{2}-\d{3,6}$")
    unit_price: float = Field(..., gt=0)

class ItemCreateSchema(ItemBaseSchema):
    initial_quantity: int = Field(default=0, ge=0)

class ItemResponseSchema(ItemBaseSchema):
    id: str
    quantity_on_hand: int
    model_config = ConfigDict(from_attributes=True)
```

### 3. Service Layer
- Houses business calculations, stock reservations, order validation, and orchestration across multiple repositories.

### 4. Async SQLAlchemy 2.0 Repositories
- Interface-driven data access using `AsyncSession`.

```python
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Sequence, Optional

class InventoryRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_sku(self, sku: str) -> Optional[InventoryItemModel]:
        stmt = select(InventoryItemModel).where(InventoryItemModel.sku == sku)
        result = await self._session.execute(stmt)
        return result.scalars().first()
```

---

## 2. Common Pitfalls & Anti-Patterns

- ❌ **Leaking ORM Models directly into Router Responses**: Returning SQLAlchemy models without Pydantic schemas risks leaking sensitive fields (e.g., password hashes) and triggers lazy loading exceptions outside the active session.
- ❌ **Blocking Synchronous Code in `async def` Endpoints**: Calling synchronous I/O functions (e.g., `requests.get` or `time.sleep`) inside an `async def` endpoint blocks the entire asyncio event loop! Use `httpx.AsyncClient` or define as normal `def` (which FastAPI runs in an external thread pool).
- ❌ **N+1 Queries in SQLAlchemy**: Iterating through parent records and querying related children in a loop. Use `selectinload` or `joinedload` in the query statement.

---

## 3. Interview Questions & Evaluation Criteria

1. **Why does calling a blocking synchronous function in an `async def` FastAPI endpoint degrade performance?**
   - *Model Answer*: An `async def` function runs on the single asyncio event loop thread. If a synchronous blocking call (like `time.sleep()` or `time-consuming I/O`) is executed, the entire event loop is blocked, preventing any other concurrent requests or coroutines from executing.
2. **How does FastAPI's `Depends()` dependency injection system facilitate unit testing?**
   - *Model Answer*: `Depends()` allows dependencies (such as database sessions, auth verifiers, or repositories) to be declared declaratively. In unit/integration tests, dependencies can be swapped out cleanly using `app.dependency_overrides[get_db] = get_mock_db` without modifying production code.
3. **What is the difference between `selectinload` and `joinedload` in SQLAlchemy?**
   - *Model Answer*: `joinedload` uses a SQL `LEFT OUTER JOIN` to fetch the related objects in the same query; best for 1-to-1 relationships. `selectinload` executes a second `SELECT ... WHERE id IN (...)` query using the IDs retrieved from the first query; best for 1-to-many relationships to avoid multiplying rows via Cartesian products.

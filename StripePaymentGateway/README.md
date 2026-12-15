# Stripe Payment Gateway — Python & FastAPI Mastery Project

A production-grade **FastAPI + Stripe Payment Gateway** built step-by-step to master every concept in our **Python & FastAPI Training Curriculum**:

- **Module 1 (Python Fundamentals)**: `Decimal` & integer minor-unit `Money`, `Enum`, `match`/`case`, `:=`, dict/set O(1) lookups, `*args`/`**kwargs`, custom domain exception hierarchy with `raise ... from err`.
- **Module 2 (Modern OOP, Dunders & Context Managers)**: `@dataclass(frozen=True, slots=True)`, `__repr__`/`__eq__`/`__hash__`/`__add__`, `@property`, `Protocol` (`PaymentGateway` supporting both `FakeStripeGateway` & `StripeSDKGateway`), and Context Managers (`__enter__`/`__exit__`, `@contextmanager`).
- **Module 3 (Advanced Python, Asyncio & CPython Internals)**: Generators (`yield`), closures & retry/telemetry decorators (`functools.wraps`), `asyncio`, `anyio.to_thread.run_sync` (preventing GIL/blocking calls in FastAPI).
- **Module 4 (FastAPI, Pydantic v2 & Streaming APIs)**: ASGI lifecycle, `APIRouter`, Pydantic v2 `BaseModel`/`Field`/validators, OpenAPI docs, SSE `StreamingResponse` for real-time payment events.
- **Module 5 (DI, Middleware & Clean Architecture)**: `Depends()`, `yield` dependencies, Request-ID & timing middleware, `@app.exception_handler`, Router -> Service -> Repository -> Gateway layers.
- **Module 6 (Async SQLAlchemy 2.0, Alembic & JWT Security)**: `AsyncSession`, `select()`, eager loading, Alembic migrations, Idempotency-Key persistence, Webhook HMAC verification & deduplication, JWT Auth & RBAC.
- **Module 11 (Pytest & Code Quality)**: Fixtures, `@pytest.mark.parametrize`, `AsyncMock`, `httpx.AsyncClient` + `dependency_overrides`, `ruff`, `mypy`.

## Quick Start (Tests)

```powershell
cd StripePaymentGateway
pytest
```

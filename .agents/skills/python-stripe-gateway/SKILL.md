---
name: python-stripe-gateway
description: >-
  Project-driven FastAPI + Stripe Payment Gateway training skill mapping every Python
  and FastAPI curriculum concept (Fundamentals, OOP/Dunders/Protocols, Asyncio/CPython,
  FastAPI/Pydantic v2/SSE, DI/Middleware/Clean Architecture, SQLAlchemy 2.0/Alembic/JWT,
  and Pytest) to a production-grade Stripe Payment Gateway.
---

# FastAPI Stripe Payment Gateway — Curriculum & Architecture Skill

## 1. Curriculum-to-Stripe Project Mapping

Every module from `python-curriculum` maps directly to a real production feature in `StripePaymentGateway/`:

| Curriculum Module | Python / FastAPI Concepts Taught | Stripe Payment Gateway Feature |
| :--- | :--- | :--- |
| **Module 1: Python Fundamentals** | `Decimal` vs `float`, `int` minor units (cents), `Enum`, `match`/`case`, `:=`, dict/set O(1) lookups, LEGB, `*args`/`**kwargs`, custom exception hierarchy & chaining (`from err`) | `Money` value object (minor units / `Decimal`), `Currency`, `PaymentStatus` transitions, `PaymentError` hierarchy (`CardDeclinedError`, `IdempotencyConflictError`, `WebhookSignatureError`) |
| **Module 2: Modern OOP, Dunders & Context Managers** | `@dataclass(frozen=True, slots=True)`, `__repr__`, `__eq__`, `__hash__`, `__enter__`/`__exit__`, `@contextmanager`, `Protocol` vs `ABC` | Immutable `PaymentIntentRecord` & `WebhookEvent`, `PaymentGateway` `Protocol` (swappable `StripeSDKGateway` & `FakeStripeGateway`), `IdempotencyLock` context manager |
| **Module 3: Advanced Python, Asyncio & CPython Internals** | Generators (`yield`), closures & decorators (`functools.wraps`), `asyncio`, `async`/`await`, `asyncio.gather`, `anyio.to_thread.run_sync` for sync Stripe SDK, GIL & memory/GC | Async retry + exponential backoff decorator, latency telemetry decorator, streaming payment ledger exporter (`yield`), wrapping sync `stripe` SDK without blocking the event loop |
| **Module 4: FastAPI, Pydantic v2 & Streaming APIs** | ASGI vs WSGI, `APIRouter`, path/query/header params, Pydantic v2 (`BaseModel`, `Field`, `field_validator`, `model_validator`, `ConfigDict`), OpenAPI, `StreamingResponse` (SSE) | `POST /v1/payments/intents`, `POST /v1/payments/{id}/confirm`, `POST /v1/payments/{id}/refund`, `POST /v1/webhooks/stripe`, `GET /v1/payments/stream` (SSE live status updates) |
| **Module 5: DI, Middleware & Clean Architecture** | `Depends()`, `yield` dependencies, ASGI middleware (Request-ID, timing, CORS), `@app.exception_handler`, Routers -> Services -> Repositories -> Gateways | Layered Clean Architecture, `Idempotency-Key` header dependency, webhook raw-body HMAC verification middleware/dependency, RFC 7807 / structured JSON error handlers |
| **Module 6: Async SQLAlchemy 2.0, Alembic & JWT Security** | `DeclarativeBase`, `Mapped`/`mapped_column`, `AsyncSession`, `select()`, `selectinload`/`joinedload` (N+1 prevention), Alembic migrations, OAuth2/JWT + API key RBAC, Docker | Persistent `customers`, `payment_intents`, `transactions`, `idempotency_keys`, `webhook_events` (deduplicated), JWT merchant auth & RBAC |
| **Module 7: LLMs, Models & OpenAI SDK (AI)** | `AsyncOpenAI`, `temperature=0`, Structured Outputs (Pydantic `response_format`), token streaming | AI Fraud & Dispute Risk Scorer (`FraudRiskAssessment` structured output: `score`, `decision`, `signals`) before confirming high-value payments |
| **Module 8: RAG for Payments & Compliance (AI)** | Chunking, embeddings, hybrid search (BM25 + dense vectors for exact error codes / `pi_` IDs), citations | Chargeback & Refund Policy Copilot (`POST /v1/ai/policy-qa`) grounded in Stripe dispute rules & merchant refund SOPs |
| **Module 9: Agentic AI & Tool Calling (AI)** | ReAct loop, OpenAI Tool Calling schemas, `max_iterations`, RBAC & human-in-the-loop guardrails | Payment Ops Copilot Agent (`POST /v1/ai/ops-agent`) calling read-only payment/ledger tools + RAG search, with strict policy guardrails on issuing refunds |
| **Module 10: GenAI Evals & LLM-as-a-Judge (AI)** | Golden datasets, deterministic checks, RAG Triad, `temperature=0` CoT judge rubric | `/v1/ai/evals/run` scoring fraud-decision accuracy and dispute-policy groundedness via `pytest` & LLM-as-a-Judge |
| **Module 11: Testing, Pytest & Quality** | AAA pattern, fixtures & scopes, `@pytest.mark.parametrize`, `pytest.raises`, `AsyncMock`, `httpx.AsyncClient` + `app.dependency_overrides`, `ruff`, `mypy` | Full test suite (>= 85% coverage) testing `FakeStripeGateway`, webhook signature verification, idempotency replay, AI guardrails, DB rollback isolation, and API endpoints |

---

## 2. Core Production Invariants (Payment Engineering Rules)

1. **Never use `float` for money**: Floating-point binary representation causes rounding bugs (`0.1 + 0.2 != 0.3`). Always use integer minor units (`amount_cents: int`, e.g., `$10.50` -> `1050` for USD, or `1000` for zero-decimal JPY) paired with `Decimal` for display/tax math.
2. **Idempotency is mandatory**: Network retries must never double-charge a customer. Every `POST` payment creation/capture/refund accepts an `Idempotency-Key` and stores `(key, request_hash, response_snapshot)`.
3. **Verify webhook signatures with raw bytes + constant-time compare**: Never trust unverified JSON webhook payloads. Verify `Stripe-Signature` against the **exact raw request body** using `hmac.compare_digest` (or `stripe.Webhook.construct_event`), and deduplicate by `event.id`.
4. **Never block the FastAPI event loop**: If using the synchronous `stripe` SDK inside `async def` endpoints/services, offload calls with `await anyio.to_thread.run_sync(...)` or use async HTTP (`httpx.AsyncClient`).

---

## 3. Common Pitfalls & Anti-Patterns

- ❌ Using `float` for currency amounts or taxes.
- ❌ Parsing webhook JSON (`await request.json()`) before verifying the signature on `await request.body()`.
- ❌ Calling `stripe.PaymentIntent.create(...)` directly inside a FastAPI router or inside an `async def` function without thread offloading.
- ❌ Skipping idempotency keys on mutating payment endpoints.
- ❌ Trusting client-supplied `amount` or `status` without server-side validation and state-machine checks.

---

## 4. Interview Questions & Evaluation Criteria

1. **Why does Stripe represent `$19.99` as `1999` (`int`) instead of `19.99` (`float`)?**
   - *Model Answer*: IEEE-754 binary floats cannot exactly represent base-10 fractions like `0.1`, causing cumulative rounding drift in financial ledgers. Integer minor units (or `Decimal`) guarantee exact arithmetic.
2. **How do you make a payment endpoint idempotent?**
   - *Model Answer*: Require an `Idempotency-Key` header, hash the canonical request payload, store both under a unique DB constraint, return the cached response if the same key + payload repeats, and reject with `409 Conflict` / `422` if the same key is reused with a different payload.
3. **Why must Stripe webhook verification read `await request.body()` instead of a Pydantic model?**
   - *Model Answer*: HMAC-SHA256 signatures are computed over the exact raw bytes sent by Stripe. Re-serializing parsed JSON changes whitespace/key order and breaks signature verification.

---

## 5. Trainee Progress & Dynamic Notes
- **Current Stage**: Module 1 & Module 2 Foundations (Domain Models, Exceptions, Value Objects, `PaymentGateway` `Protocol`).

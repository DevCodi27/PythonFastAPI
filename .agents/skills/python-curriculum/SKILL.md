---
name: python-curriculum
description: >-
  Unified Single-Project Python, FastAPI & GenAI Engineering Training Curriculum with daily modules,
  learning outcomes, interview prep, coding challenges, and gate criteria.
---

# Active Training Curriculum: Unified Flagship Project

- **Flagship Project**: **Enterprise AI Inventory & Knowledge Copilot** (`InventoryManagement`)
  - Evolves step-by-step from Python fundamentals CLI -> OOP & async streaming engine -> Pytest-tested Clean Architecture FastAPI backend -> SQLAlchemy 2.0 + JWT API -> OpenAI LLM + RAG + Agentic AI + LLM-as-a-Judge Evaluation Platform.
- **Built-in Interview Prep**: Every module includes real interview questions, edge-case drills, and DSA/coding patterns.

---

## Track 1: Python Core, OOP & Advanced Foundations

### Module 1: Python Fundamentals *(Completed)*
- **Skill**: `.agents/skills/python-fundamentals/SKILL.md`
- **Topics**:
  1. **Variables & Data Types**: Dynamic vs strong typing, primitives (`int`, `float`, `Decimal`, `str`, `bool`, `None`), type casting, mutability, `type()` vs `isinstance()`, `==` vs `is`, PEP 484/604/695 type hints.
  2. **Conditions & Loops**: `if`/`elif`/`else`, truthiness, `match`/`case`, `for`/`while`, `range`, `enumerate`, `zip`, `break`/`continue`/`else`, walrus operator `:=`.
  3. **List, Dictionary & Set**: Comprehensions, hashing, O(1) lookup, slicing, choosing the right structure.
  4. **Functions & Arguments**: Positional/keyword, mutable default argument pitfall, `*args`/`**kwargs`, `/` & `*`, LEGB scope.
  5. **Basic OOPs**: `class`, `__init__`, `self`, instance vs class attributes, `@property`, basic inheritance.
  6. **Exception Handling**: `try`/`except`/`else`/`finally`, exception chaining (`from err`), custom domain exception hierarchy.
- **Project Build**: Typed inventory record & document ingestion parser with custom exceptions.
- **Interview Prep & DSA**: Mutable vs immutable, `is` vs `==`, mutable defaults, *Two Sum* (dict lookup).

### Module 2: Modern OOP, Dunder Protocols & Context Managers *(Active)*
- **Skill**: `.agents/skills/python-oop-dunder/SKILL.md`
- **Topics**: `@dataclass`, `__repr__`, `__str__`, `__eq__`, `__hash__`, `__slots__`, `Protocol` & ABCs (swappable LLM/VectorStore interfaces), Context Managers (`__enter__`/`__exit__`, `@contextmanager`).
- **Project Build**: Domain models (`InventoryItem`, `DocumentChunk`, `EvalResult`), atomic transaction context manager, and `LLMProvider` `Protocol`.
- **Interview Prep & DSA**: Dunder methods, `__slots__`, `Protocol` vs ABC, *Valid Palindrome*.

### Module 3: Advanced Python, Asyncio & CPython Internals
- **Skill**: `.agents/skills/python-cpython-internals/SKILL.md`
- **Topics**: Iterators & Generators (`yield`, `yield from`, streaming chunks/tokens), Closures & Decorators (`functools.wraps`, retry/backoff & latency decorators), `asyncio` (`async`/`await`, `asyncio.gather`, async generators), CPython GIL vs I/O-bound LLM calls, memory/GC basics.
- **Project Build**: Streaming document chunker generator, async retry/telemetry decorator for API calls.
- **Interview Prep & DSA**: Generator memory benefits, GIL impact on FastAPI/OpenAI calls, closures & late binding, *Contains Duplicate*.

---

## Track 2: Enterprise FastAPI Backend & Persistence

### Module 4: FastAPI, Pydantic v2 & Streaming APIs
- **Skill**: `.agents/skills/python-fastapi-enterprise/SKILL.md`
- **Topics**: ASGI vs WSGI, Starlette + FastAPI routes, path/query params, Pydantic v2 (`BaseModel`, `Field`, validators, serialization), OpenAPI docs, `StreamingResponse` (SSE) for token streaming.
- **Project Build**: REST + SSE API endpoints for inventory CRUD, document upload, and chat streaming.
- **Interview Prep**: ASGI vs WSGI, Pydantic v1 vs v2, how FastAPI validates requests.

### Module 5: Dependency Injection, Middleware & Clean Architecture
- **Skill**: `.agents/skills/python-fastapi-enterprise/SKILL.md`
- **Topics**: `Depends()`, sub-dependencies, `yield` dependencies for DB/HTTP client lifecycle, CORS/correlation-ID/timing middleware, `@app.exception_handler`, Routers -> Services -> Repositories -> AI Providers.
- **Project Build**: Layered clean architecture refactor with centralized error responses and structured logging.
- **Interview Prep**: `Depends()` lifecycle, middleware vs dependencies, repository pattern benefits.

### Module 6: Async SQLAlchemy 2.0, Alembic & JWT Security
- **Skill**: `.agents/skills/python-fastapi-enterprise/SKILL.md`
- **Topics**: SQLAlchemy 2.0 (`DeclarativeBase`, `select()`, `AsyncSession`), relationships & N+1 prevention (`selectinload`, `joinedload`), Alembic migrations, OAuth2 + JWT + password hashing + RBAC dependencies, Docker multi-stage build.
- **Project Build**: Persistent DB for items, ingested docs, chat history, and eval runs; JWT-protected admin/user endpoints; Dockerfile.
- **Interview Prep**: N+1 queries, `AsyncSession` concurrency, JWT stateless auth & RBAC.

---

## Track 3: GenAI Engineering (OpenAI, LLMs, RAG, Agents & Evals)

### Module 7: LLMs, Models & OpenAI SDK Foundations
- **Skill**: `.agents/skills/python-genai-engineering/SKILL.md`
- **Topics**: Tokens, context windows, `temperature` vs `top_p`, model families & cost/latency tradeoffs (`gpt-4o`, `gpt-4o-mini`, reasoning models, embeddings), `AsyncOpenAI`, Structured Outputs (Pydantic `response_format`), token streaming.
- **Project Build**: Async OpenAI client wrapper + structured intent/metadata extractor + streaming `/chat` endpoint.
- **Interview Prep**: Temperature/top_p, structured outputs vs JSON mode, handling rate limits & retries.

### Module 8: RAG (Retrieval-Augmented Generation)
- **Skill**: `.agents/skills/python-genai-engineering/SKILL.md`
- **Topics**: Document loading & chunking strategies (size, overlap, metadata), OpenAI embeddings, vector similarity (cosine) + vector stores, hybrid search (BM25 + dense vectors for exact SKUs), reranking, grounded prompting & citations.
- **Project Build**: `/documents/ingest` & `/copilot/rag` pipeline indexing warehouse SOPs & product manuals with source citations.
- **Interview Prep**: RAG vs fine-tuning, chunking tradeoffs, why pure vector search misses SKUs/IDs, mitigating hallucinations.

### Module 9: Agentic AI & Tool Calling
- **Skill**: `.agents/skills/python-genai-engineering/SKILL.md`
- **Topics**: Workflows vs Agents, OpenAI Function/Tool Calling schemas, ReAct loop (`Reason -> Act -> Observe`), multi-step tool execution, agent state/memory, `max_iterations` caps, guardrails & RBAC on mutating tools.
- **Project Build**: Copilot Agent that decides whether to search RAG docs, query live SQLAlchemy inventory/order tools, or trigger stock alerts safely.
- **Interview Prep**: Tool calling lifecycle, preventing infinite loops, securing mutating agent tools.

### Module 10: GenAI Evaluation & LLM-as-a-Judge
- **Skill**: `.agents/skills/python-genai-engineering/SKILL.md`
- **Topics**: Golden datasets, deterministic checks (schema validity, Recall@K, tool-call accuracy), RAG Triad (Context Relevance, Groundedness, Answer Relevance), LLM-as-a-Judge rubrics (`temperature=0`, CoT reasoning + Pydantic score), position/verbosity/self-enhancement biases.
- **Project Build**: `/evals/run` service scoring RAG & Agent responses via LLM-as-a-Judge and persisting eval metrics to DB.
- **Interview Prep**: How to evaluate a RAG/Agent system, RAG Triad, LLM-as-a-Judge biases & mitigations.

---

## Track 4: Final Testing, Pytest & Code Quality

### Module 11: Unit Testing, Pytest & Code Quality *(Deferred to Last)*
- **Topics**: AAA pattern, Pytest fixtures & scopes, `@pytest.mark.parametrize`, `pytest.raises`, `unittest.mock` (`AsyncMock`, `patch`) for mocking OpenAI/DB calls, FastAPI `TestClient` / `httpx.AsyncClient`, running GenAI evals in `pytest`, `ruff`, `mypy`.
- **Project Build**: End-to-end automated test suite (>= 85% coverage) across Domain/Parser, FastAPI/SQLAlchemy APIs, and `tests/evals/` with mocked LLM/repository boundaries.
- **Interview Prep & DSA**: Fixtures vs `setUp`, mocking async calls, *Best Time to Buy and Sell Stock* & *Valid Anagram*.

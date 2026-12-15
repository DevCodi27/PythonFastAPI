# Unified Python, FastAPI & GenAI Enterprise Training Roadmap

Welcome to your unified, project-driven **Python + FastAPI + GenAI Engineering** program!
Instead of isolated exercises, we build **one production-grade flagship project** from start to finish:

> **Flagship Project**: **Enterprise AI Inventory & Knowledge Copilot** (`InventoryManagement`)
> A complete system starting as a strongly typed Python CLI & parser, growing into a Clean-Architecture Async FastAPI + SQLAlchemy 2.0 + JWT backend, and culminating in an OpenAI-powered **RAG + Agentic AI + LLM-as-a-Judge Evaluation** platform — with interview prep woven into every module.

---

## 👥 The Training Team (Subagent Roster)

| Agent Name | Role | Responsibilities |
| :--- | :--- | :--- |
| **`python-trainer`** | **Lead Trainer & Coordinator** | Manages the roadmap, enforces the 7-step learning cycle, and handles Git topic branches. |
| **`python-teacher`** | **Teaching Specialist** | Delivers deep-dive lessons, live code demos, enterprise patterns, and updates topic skills. |
| **`python-tester`** | **Evaluation & Gate Examiner** | Runs quizzes, interview questions, coding challenges, and Pytest / Eval checks. |
| **`python-reviewer`** | **Principal Code Reviewer** | Audits code for PEP 8/484, Clean Architecture, async safety, GenAI guardrails, and test coverage. |
| **`python-clarifier`** | **Internals & Deep-Dive Clarifier** | Breaks down CPython internals (GIL, bytecode, memory, asyncio) and LLM/RAG/Agent mechanics. |

---

## 🔄 The 7-Step Training Cycle (Per Module)

```mermaid
flowchart LR
    A["1. Topic Skill Check/Create"] --> B["2. Teach & Live Demo\n(python-teacher)"]
    B --> C["3. Auto-Update Skill\n(Dynamic Learnings)"]
    C --> D["4. Test & Interview Prep\n(python-tester)"]
    D --> E["5. Code Review\n(python-reviewer)"]
    E --> F["6. Doubts & Deep Dive\n(python-clarifier)"]
    F --> G["7. Git Commit & Branching\n(Ready for PR)"]
```

---

## 📅 Unified Project Syllabus & Progress Tracker

### Track 1: Python Core, OOP & Advanced Foundations
- [x] **Module 1: Python Fundamentals** *(Completed — `topic/week1-day1-python-fundamentals`)*
  - *Topics*: Variables & data types, conditions & loops (`match`/`case`, `:=`), list/dict/set, functions & arguments (LEGB, `*args`/`**kwargs`), basic OOPs, exception handling.
  - *Project Build*: Typed inventory & document record parser with custom domain exceptions.
  - *Interview Prep*: Mutable vs immutable, `is` vs `==`, mutable defaults, *Two Sum*.
  - *Skill*: `.agents/skills/python-fundamentals/SKILL.md`
- [ ] **Module 2: Modern OOP, Dunder Protocols & Context Managers** *(Active — `topic/week1-day2-oop-dunder`)*
  - *Topics*: `@dataclass`, `__repr__`/`__eq__`/`__hash__`, `__slots__`, `Protocol` & ABCs, Context Managers (`__enter__`/`__exit__`, `@contextmanager`).
  - *Project Build*: Domain models, atomic transaction context manager, and swappable `LLMProvider` `Protocol`.
  - *Interview Prep*: Dunder methods, `__slots__`, `Protocol` vs ABC, *Valid Palindrome*.
  - *Skill*: `.agents/skills/python-oop-dunder/SKILL.md`
- [ ] **Module 3: Advanced Python, Asyncio & CPython Internals**
  - *Topics*: Iterators/generators (`yield`), closures & decorators (`functools.wraps`), `asyncio` & async generators, GIL vs I/O-bound LLM calls, memory/GC.
  - *Project Build*: Streaming document chunk generator & async retry/telemetry decorators.
  - *Interview Prep*: Generator RAM efficiency, GIL & asyncio, closures, *Contains Duplicate*.
  - *Skill*: `.agents/skills/python-cpython-internals/SKILL.md`
### Track 2: Enterprise FastAPI Backend & Persistence
- [ ] **Module 4: FastAPI, Pydantic v2 & Streaming APIs**
  - *Topics*: ASGI vs WSGI, routes, path/query params, Pydantic v2 models & validators, OpenAPI, `StreamingResponse` (SSE).
  - *Project Build*: Inventory & Copilot REST + SSE endpoints with Pydantic v2 schemas.
  - *Interview Prep*: ASGI vs WSGI, Pydantic v1 vs v2, automatic validation lifecycle.
  - *Skill*: `.agents/skills/python-fastapi-enterprise/SKILL.md`
- [ ] **Module 5: Dependency Injection, Middleware & Clean Architecture**
  - *Topics*: `Depends()`, yield dependencies, timing/correlation-ID/CORS middleware, `@app.exception_handler`, Router -> Service -> Repository -> Provider layers.
  - *Project Build*: Clean layered architecture refactor with centralized error handling.
  - *Interview Prep*: `Depends()` lifecycle, middleware vs dependencies, Repository pattern.
- [ ] **Module 6: Async SQLAlchemy 2.0, Alembic & JWT Security**
  - *Topics*: `DeclarativeBase`, `AsyncSession`, `select()`, eager loading (`selectinload`/`joinedload`), Alembic migrations, OAuth2/JWT + RBAC + Docker.
  - *Project Build*: Async DB for inventory, documents, chat sessions, eval runs; JWT auth; multi-stage Dockerfile.
  - *Interview Prep*: N+1 query prevention, `AsyncSession` concurrency, JWT & RBAC.

### Track 3: GenAI Engineering (OpenAI, LLMs, RAG, Agents & Evals)
- [ ] **Module 7: LLMs, Models & OpenAI SDK Foundations**
  - *Topics*: Tokens, context windows, `temperature`/`top_p`, model tradeoffs (`gpt-4o`, `gpt-4o-mini`, reasoning, embeddings), `AsyncOpenAI`, Structured Outputs (Pydantic), token streaming.
  - *Project Build*: Async OpenAI service, structured query intent classifier, streaming `/copilot/chat` endpoint.
  - *Interview Prep*: Temperature vs top-p, structured outputs, rate-limit retries.
  - *Skill*: `.agents/skills/python-genai-engineering/SKILL.md`
- [ ] **Module 8: RAG (Retrieval-Augmented Generation)**
  - *Topics*: Chunking strategies, embeddings, cosine similarity, vector stores, hybrid search (BM25 + vector for exact SKUs), reranking, grounded prompting & citations.
  - *Project Build*: Document ingestion & hybrid RAG Q&A pipeline with citations over warehouse SOPs & product specs.
  - *Interview Prep*: RAG vs fine-tuning, chunking tradeoffs, hybrid search for SKUs, hallucination control.
- [ ] **Module 9: Agentic AI & Tool Calling**
  - *Topics*: Workflows vs Agents, OpenAI Tool Calling schemas, ReAct loop, multi-step orchestration, memory/state, `max_iterations` caps, RBAC & guardrails.
  - *Project Build*: Autonomous Copilot Agent combining live SQLAlchemy inventory tools + RAG search safely.
  - *Interview Prep*: Tool calling loop, preventing infinite loops, securing mutating tools.
- [ ] **Module 10: GenAI Evaluation & LLM-as-a-Judge**
  - *Topics*: Golden datasets, deterministic checks (schema, Recall@K, tool accuracy), RAG Triad (Context Relevance, Groundedness, Answer Relevance), LLM-as-a-Judge rubrics & biases.
  - *Project Build*: Automated `/evals/run` pipeline scoring RAG & Agent responses via LLM-as-a-Judge and persisting eval metrics to DB.
  - *Interview Prep*: Evaluating RAG/Agents end-to-end, RAG Triad, Judge biases & mitigations.

### Track 4: Final Testing, Pytest & Code Quality
- [ ] **Module 11: Unit Testing, Pytest & Code Quality** *(Deferred to Last)*
  - *Topics*: AAA pattern, fixtures & scopes, `@pytest.mark.parametrize`, `pytest.raises`, `unittest.mock` (`AsyncMock`, `patch`), FastAPI `TestClient` / `httpx.AsyncClient`, `pytest` eval suite, `ruff` & `mypy`.
  - *Project Build*: Automated test suite (>= 85% coverage) across Domain/Parser, FastAPI/SQLAlchemy APIs, and `tests/evals/` with mocked AI/DB boundaries.
  - *Interview Prep*: Fixtures vs `setUp`, mocking async APIs, *Best Time to Buy and Sell Stock*, *Valid Anagram*.

---

## 🛠️ How to Interact

- **"Start Module 1"** or **"Teach me [topic]"** ➡️ Launches lesson via `python-teacher`
- **"Test me on [module]"** ➡️ Interview questions + coding challenge via `python-tester`
- **"Review my code"** ➡️ Enterprise code audit via `python-reviewer`
- **"I have a doubt on [concept]"** ➡️ Deep dive into Python/CPython/GenAI internals via `python-clarifier`
- **"Commit topic"** ➡️ Verifies tests and commits to a topic branch via `python-trainer`

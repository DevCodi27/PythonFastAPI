# Python & FastAPI Enterprise Training Roadmap

Welcome to your personalized, production-grade Python Training Program!
This curriculum is designed around a 5+ Year Senior Python Lead Trainer architecture with specialized subagents and dynamically evolving topic skills.

---

## 👥 The Training Team (Subagent Roster)

| Agent Name | Role | Responsibilities |
| :--- | :--- | :--- |
| **`python-trainer`** | **Lead Trainer & Coordinator** | Manages the syllabus, orchestrates child agents, enforces the 7-step learning cycle, and handles git workflow. |
| **`python-teacher`** | **Teaching Specialist** | Delivers deep-dive lessons, live code demos, enterprise design patterns, and initializes topic skills. |
| **`python-tester`** | **Evaluation & Gate Examiner** | Runs quizzes, syllabus interview checks, coding tasks, Pytest evaluation, and Gate 1/2 grading. |
| **`python-reviewer`** | **Principal Code Reviewer** | Conducts PR-style code audits on your code, checking PEP 8/484, Clean Architecture, Pytest tests, and performance. |
| **`python-clarifier`** | **CPython & Internals Clarifier** | Resolves doubts, breaks down CPython internals (GIL, bytecode, memory arenas, GC, asyncio event loop), and updates skills. |

---

## 🔄 The 7-Step Training Cycle (Per Topic)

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

## 📅 Active Syllabus (Previous 2-Week Curriculum On Hold)

> **Current 2-Week Enterprise Curriculum Status**: **ON HOLD** (preserved below for later resumption).

### Active Track — Day 1: Python Fundamentals
- [ ] **1. Variables and Data Types**
- [ ] **2. Conditions and Loops**
- [ ] **3. List, Dictionary, and Set**
- [ ] **4. Functions and Arguments**
- [ ] **5. Basic OOPs**
- [ ] **6. Exception Handling**
- **Skill**: `.agents/skills/python-fundamentals/SKILL.md`

---

## 📅 [ON HOLD] Original Curriculum & Progress Tracker

### Week 1: Python Core Foundations, OOP & Testing (Capstone: Inventory & Order System)

- [ ] **Day 1: Python 3.12+ Fundamentals & Type System**
  - Topics: Dynamic vs static typing, PEP 484 type annotations, mutable vs immutable types, list/dict/set comprehensions, walrus operator, pattern matching.
  - Deliverables: CLI Inventory script with strong typing and custom exceptions, LeetCode (*Two Sum*).
  - Interview Prep: Mutable vs Immutable; `is` vs `==`; How Python handles default parameters.
  - Skill: `.agents/skills/python-fundamentals/SKILL.md`

- [ ] **Day 2: Object-Oriented Python & Dunder Protocols**
  - Topics: Classes, encapsulation, `@property`, Dunder methods (`__repr__`, `__eq__`, `__hash__`), `dataclasses`, Context Managers (`__enter__`/`__exit__`).
  - Deliverables: Domain model class library with dataclasses and context manager for inventory transactions, LeetCode (*Valid Palindrome*).
  - Interview Prep: Dunder methods purpose, `@dataclass` vs standard class, Context Manager protocol.
  - Skill: `.agents/skills/python-oop-dunder/SKILL.md`

- [ ] **Day 3: Advanced Python: Iterators, Generators & Decorators**
  - Topics: Iterables vs Iterators (`__iter__`, `__next__`), `yield` and generator expressions, function & class decorators, `functools.wraps`, `itertools`.
  - Deliverables: Memory-efficient streaming CSV generator and custom performance tracking decorator, LeetCode (*Contains Duplicate*).
  - Interview Prep: Generator memory efficiency; How closures work in Python; Preserving metadata with `functools.wraps`.

- [ ] **Day 4: Unit Testing with Pytest & Tooling**
  - Topics: Pytest framework, Arrange-Act-Assert (AAA), fixtures (`scope='function'/'module'`), parameterization (`@pytest.mark.parametrize`), mocking with `unittest.mock`.
  - Deliverables: Solution with >= 5 passing Pytest unit tests covering edge cases and exception handling, LeetCode (*Best Time to Buy and Sell Stock*).
  - Interview Prep: Pytest fixtures vs unittest TestCase; Parameterized testing benefits; Mocking external dependencies.

- [ ] **Day 5: Python Checkpoint & Mini-Build (Gate 1)**
  - Topics: End-to-end CLI Inventory Management application, automated Pytest suite, boundary tests, regression bug injection and fix.
  - Deliverables: Working Inventory application with automated tests, passing >= 70% rubric.
  - LeetCode: *Valid Anagram* (Easy).

---

### Week 2: Enterprise Web API with FastAPI & Modern Python (Gate 2)

- [ ] **Day 6: FastAPI & REST API Fundamentals**
  - Topics: HTTP verbs, path and query parameters, Pydantic v2 schemas for request/response validation, automatic OpenAPI / Swagger docs.
  - Deliverables: CRUD REST API for Inventory Items with Pydantic v2 models.
  - Interview Prep: Pydantic v1 vs v2 differences; Path vs Query parameters; Starlette and Pydantic foundation.

- [ ] **Day 7: Dependency Injection & Middleware in FastAPI**
  - Topics: `Depends()` mechanism, sub-dependencies, yield dependencies for DB session cleanup, custom timing & CORS middleware, structured logging with Loguru.
  - Deliverables: Custom error handling middleware and database session dependency.
  - Interview Prep: How does FastAPI DI compare to Spring / .NET?; What is a yield dependency?; Middleware execution order.

- [ ] **Day 8: Clean Layered Architecture**
  - Topics: Routers, Services, Repositories, Domain models, Separation of concerns, custom exception handlers, unified error response schemas.
  - Deliverables: Refactored layered architecture with isolated service unit tests using Pytest.
  - Interview Prep: Why use the repository pattern in Python?; Service layer responsibilities; DTO vs ORM model.

- [ ] **Day 9: Database Persistence with SQLAlchemy 2.0 & Alembic**
  - Topics: Async SQLAlchemy 2.0, Declarative Base, AsyncSession, Alembic migrations, relationship loading (selectin, joined), avoiding N+1 queries.
  - Deliverables: PostgreSQL/SQLite async database integration via SQLAlchemy 2.0 with migrations and seeded data.
  - Interview Prep: SQLAlchemy 1.4 vs 2.0 syntax; Eager vs lazy loading; Alembic migration lifecycle.

- [ ] **Day 10: Security, Authentication & Production Deployment (Gate 2)**
  - Topics: OAuth2 password flow, JWT token issuance & verification, password hashing with passlib/bcrypt, role-based dependencies, Docker multi-stage build.
  - Deliverables: Production-ready secured Inventory REST API with full test suite, Dockerfile, and Gate 2 walkthrough.
  - Passing Score: >= 70% threshold on architecture + tests + code walkthrough.

---

## 🛠️ How to Trigger Your Agents

You can interact with me anytime! Here are example commands you can say:
- **"Teach me Day 1"** ➡️ Activates the trainer & teacher agent.
- **"Test my knowledge on Day 1"** ➡️ Activates the tester agent for interview questions & coding challenges.
- **"Review my code"** ➡️ Activates the reviewer agent to audit your files against enterprise standards.
- **"I have a doubt on [concept]"** ➡️ Activates the clarifier agent for runtime / CPython deep dives.
- **"Commit topic"** ➡️ Activates the trainer to verify tests and commit your code cleanly.

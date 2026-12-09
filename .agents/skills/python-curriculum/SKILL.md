---
name: python-curriculum
description: >-
  Complete 2-Week Python and FastAPI Web API training syllabus roadmap with daily modules, learning outcomes,
  interview questions, LeetCode challenges, gate criteria, and Capstone requirements.
---

# Active Training Curriculum (Updated)

> **Status Note**: The original **2-Week Python and FastAPI Web API Training Curriculum** below is **ON HOLD** per trainee request. It is preserved verbatim so it can be resumed at any time.

## Active Syllabus: Day 1 — Python Fundamentals
- **Status**: ACTIVE
- **Skill**: `.agents/skills/python-fundamentals/SKILL.md`
- **Modules**:
  1. **Variables and Data Types** (dynamic typing, primitives `int`/`float`/`str`/`bool`/`None`, type casting, mutability basics, `type()` vs `isinstance()`, type hints)
  2. **Conditions and Loops** (`if`/`elif`/`else`, truthiness, `match`/`case`, `for`, `while`, `range()`, `enumerate()`, `zip()`, `break`/`continue`/`else`)
  3. **List, Dictionary, and Set** (`list` indexing/slicing/methods/comprehensions, `dict` key-value lookups/methods/comprehensions, `set` uniqueness/set math, choosing the right collection)
  4. **Functions and Arguments** (`def`, positional vs keyword args, default arguments & mutable default pitfall, `*args` & `**kwargs`, return values, LEGB scope)
  5. **Basic OOPs** (`class`, `__init__`, `self`, instance vs class attributes, methods, basic encapsulation & inheritance)
  6. **Exception Handling** (`try`/`except`/`else`/`finally`, catching specific exceptions, `raise`, custom exceptions)

---

# [ON HOLD] 2-Week Python and FastAPI Web API Training Curriculum

## Program Overview
- **Domain**: Inventory & Order Management System (Enterprise CLI to FastAPI REST Service)
- **Pacing**: 4–5 hours per training day (5 days Week 1, 5 days Week 2)
- **Checkpoints**: Gate 1 (Day 5) & Gate 2 (Day 10) — 70% knowledge check + working code + test suite

---

## Week 1: Python Core Foundations, OOP & Testing

### Day 1: Python 3.12+ Fundamentals & Type System
- **Core Topics**: Dynamic vs static typing; PEP 484 type hints & `typing` module (`Union`, `Optional`, `TypeVar`, `Literal`); Mutable vs Immutable types (lists vs tuples, dicts vs frozensets); Scope rules (LEGB); Comprehensions (list, dict, set); Walrus operator (`:=`); Structural pattern matching (`match`/`case`).
- **Hands-on Task**: CLI script that parses raw inventory datasets using pattern matching and typed records, throwing custom domain exceptions.
- **LeetCode**: *Two Sum* (Easy).
- **Interview Prep**: Mutable vs Immutable types; `is` vs `==`; How Python handles default function parameters.

### Day 2: Object-Oriented Python & Dunder Protocols
- **Core Topics**: Classes, attributes, methods; Encapsulation & `@property` (getters, setters, deleters); Class methods (`@classmethod`) vs Static methods (`@staticmethod`); Dunder/Magic methods: representation (`__repr__`, `__str__`), equality & hashing (`__eq__`, `__hash__`), comparison operators; `dataclasses` vs `NamedTuple` vs Pydantic; Context Managers protocol (`__enter__`, `__exit__`, `contextlib.contextmanager`).
- **Hands-on Task**: Domain models for Inventory Items, Warehouses, and StockTransactions with custom dunder methods and an atomic transaction context manager.
- **LeetCode**: *Valid Palindrome* (Easy).
- **Interview Prep**: What are Dunder methods?; Purpose of `__slots__`; Context Manager lifecycle and exception handling.

### Day 3: Advanced Python: Iterators, Generators & Decorators
- **Core Topics**: Iterables vs Iterators protocol (`__iter__`, `__next__`, `StopIteration`); Generator functions (`yield`, `yield from`) & generator expressions; Closures; Function decorators & Decorators with arguments; Class-based decorators; Preserving function signatures with `functools.wraps`; Standard library powerhouses (`itertools`, `collections`).
- **Hands-on Task**: Build a streaming CSV parser generator that streams 100,000+ stock audit records with minimal RAM, wrapped in a telemetry timing decorator.
- **LeetCode**: *Contains Duplicate* (Easy).
- **Interview Prep**: Memory advantage of generators over lists; How closures capture variables; Why is `@functools.wraps` essential?

### Day 4: Unit Testing & Tooling with Pytest
- **Core Topics**: Unit testing philosophy, AAA pattern (Arrange-Act-Assert); Pytest framework features; Fixtures (`scope='function'`, `'module'`, `'session'`), autouse fixtures; Parameterized tests (`@pytest.mark.parametrize`); Exception testing (`pytest.raises`); Mocking with `unittest.mock` (`patch`, `MagicMock`); Modern tooling: Ruff, Black, Mypy.
- **Hands-on Task**: Comprehensive Pytest test suite for inventory stock calculations with >= 85% branch coverage, parameterized boundary checks, and mocked external suppliers.
- **LeetCode**: *Best Time to Buy and Sell Stock* (Easy).
- **Interview Prep**: Pytest fixtures vs `unittest.TestCase` `setUp`; When to use `patch.object` vs `patch`; How to test asynchronous coroutines.

### Day 5: Python Checkpoint & Mini-Build (Gate 1)
- **Goal**: Validate language mastery, OOP architecture, generator efficiency, and Pytest test suite.
- **Tasks**: Structured Inventory Management CLI application with atomic file persistence, boundary condition tests, fix an injected inventory race condition with a regression test.
- **LeetCode**: *Valid Anagram* (Easy).
- **Gate 1 Evaluation**: 70% threshold on knowledge check + passing automated tests + code walkthrough without notes.

---

## Week 2: Enterprise Web API with FastAPI & Modern Python

### Day 6: FastAPI & REST API Fundamentals
- **Core Topics**: ASGI vs WSGI; Starlette and Pydantic foundations; Route operations (`@app.get`, `@app.post`, etc.); Path parameters, query parameters, headers; Pydantic v2 schemas (`BaseModel`, `Field`, model validators, serialization); Automatic interactive API documentation (Swagger UI, ReDoc).
- **Hands-on Task**: Runnable FastAPI service providing CRUD operations for inventory items with Pydantic v2 validation.
- **Interview Prep**: ASGI vs WSGI; Pydantic v1 vs v2 improvements; How does FastAPI validate incoming JSON automatically?

### Day 7: Dependency Injection & Middleware in FastAPI
- **Core Topics**: FastAPI Dependency Injection system (`Depends()`); Sub-dependencies and dependency caching; Yield dependencies for resource teardown (DB sessions, HTTP clients); Middleware chain (CORS, timing, correlation IDs); Centralized exception handlers (`@app.exception_handler`).
- **Hands-on Task**: Implement request correlation ID middleware, structured logging with Loguru, and database connection pooling dependencies.
- **Interview Prep**: How does `Depends()` manage lifecycles?; Difference between middleware and dependencies; Handling unhandled 500 exceptions cleanly.

### Day 8: Clean Layered Architecture & Business Services
- **Core Topics**: Clean Architecture in Python: Routers (presentation), Services (domain business logic), Repositories (data access), Entities (domain models); Decoupling Pydantic schemas from database models; Repository pattern with async contracts; Custom application exception hierarchy.
- **Hands-on Task**: Refactor the inventory API into layered modules with complete mock repository test coverage.
- **Interview Prep**: Benefits of separating Routers from Services; Why domain models should not depend on Web frameworks.

### Day 9: Database Persistence with SQLAlchemy 2.0 & Alembic
- **Core Topics**: SQLAlchemy 2.0 style syntax (Declarative Base, `select()`, `insert()`, `update()`); Asynchronous sessions with `asyncpg` or `aiosqlite`; Relationship mappings (1-to-many, many-to-many); Loading strategies (`selectinload`, `joinedload`) to prevent N+1 queries; Database migrations with Alembic (`alembic revision --autogenerate`, `alembic upgrade head`).
- **Hands-on Task**: Connect FastAPI to SQLite/PostgreSQL with async SQLAlchemy 2.0, write and apply Alembic migrations, and seed sample inventory categories.
- **Interview Prep**: Core vs ORM in SQLAlchemy; How to detect and prevent N+1 queries in SQLAlchemy 2.0; AsyncSession concurrency considerations.

### Day 10: Security, JWT Authentication & Gate 2 Checkpoint
- **Core Topics**: OAuth2 with Password (and hashing), Bearer JWT tokens; Generating and verifying JWT tokens with `PyJWT` or `python-jose`; Password hashing with `passlib[bcrypt]`; Role-Based Access Control (RBAC) via dependencies; Multi-stage Docker containerization with non-root user.
- **Hands-on Task**: Implement secure auth endpoints (`/auth/token`), protect inventory routes with role dependencies, write automated auth tests, and build Docker image.
- **Gate 2 Evaluation**: Database-backed, layered, tested, and secured FastAPI application walkthrough.

---
name: python-skill-manager
description: >-
  Rules and procedures for dynamically creating, structuring, and updating Python and FastAPI topic skills.
  Used by python-trainer, python-teacher, python-tester, python-reviewer, and python-clarifier to ensure
  knowledge is permanently captured and referenced during learning cycles.
---

# Python Training Skill Management System

This skill defines how knowledge skills are created, formatted, and dynamically updated during the training cycle.

## Skill Storage Convention
- All topic skills are stored in: `.agents/skills/<topic-slug>/SKILL.md`
- Example topics:
  - `python-fundamentals` (Day 1: Types, mutable vs immutable, comprehensions, pattern matching)
  - `python-oop-dunder` (Day 2: OOP, dunder methods, dataclasses, context managers)
  - `python-cpython-internals` (Day 3: CPython runtime, GIL, bytecode, memory arenas, GC)
  - `python-testing-pytest` (Day 4: Pytest, fixtures, parameterization, mocking, Mypy)
  - `python-gate1-checkpoint` (Day 5: Gate 1 CLI project, regression testing)
  - `python-fastapi-basics` (Day 6: HTTP verbs, Pydantic v2 schemas, OpenAPI)
  - `python-di-middleware` (Day 7: Depends, yield dependencies, middleware, Loguru)
  - `python-clean-architecture` (Day 8: Clean architecture, router-service-repo, DTOs)
  - `python-sqlalchemy-alembic` (Day 9: Async SQLAlchemy 2.0, Alembic migrations, N+1 queries)
  - `python-security-jwt` (Day 10: OAuth2, JWT, RBAC, bcrypt, Docker, Gate 2)

## Standard Topic Skill Format
Every topic skill must follow this structure:

```markdown
---
name: <topic-slug>
description: <Concise 1-2 sentence description of the topic>
---

# <Topic Title>

## 1. Core Concepts & Enterprise Patterns
- Core theory and definition
- Modern Python 3.12+ syntax and patterns
- Idiomatic code samples (Inventory & Order Management domain)

## 2. Common Pitfalls & Anti-Patterns
- What to avoid in production (e.g. mutable default args, bare except, GIL bottlenecks)
- Naive vs Enterprise comparison

## 3. Interview Questions & Evaluation Criteria
- Must-know interview questions with model answers
- Edge cases and evaluation rubric

## 4. Trainee Doubts & Clarifications (Dynamically Updated)
- Questions asked by the trainee and their comprehensive answers
- CPython interpreter internal details

## 5. Code Review Findings & Best Practices (Dynamically Updated)
- Specific feedback and improvements identified during code reviews
```

## Dynamic Update Protocol
1. **Teaching Phase**: When introducing a new topic, create the skill if it doesn't exist. Add new syntax patterns or tips discovered during the lesson.
2. **Clarification Phase**: Whenever the trainee asks a question or has a misconception, append the question and clarified explanation to Section 4.
3. **Review Phase**: Whenever a code review discovers an anti-pattern or refactoring opportunity, log it in Section 5 so the trainee can review it later.
4. **Testing Phase**: Add tricky edge cases or interview follow-ups to Section 3.

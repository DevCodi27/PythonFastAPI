---
name: python-fundamentals
description: >-
  Day 1 Core Topic Skill: Python 3.12+ type system, mutable vs immutable types, LEGB scoping,
  comprehensions, walrus operator, structural pattern matching, and structured exception handling.
---

# Day 1: Python 3.12+ Fundamentals & Type System

## 1. Core Concepts & Enterprise Patterns

### Variables, Dynamic Typing & Type Annotations (PEP 484 / 604 / 695)
- **Strong & Dynamic**: Python is strongly typed (no automatic implicit coercion like `'5' + 2`) but dynamically typed (variables are references to objects).
- **Type Annotations**:
  - Always use type hints in enterprise codebases: `def calculate_stock(sku: str, quantity: int) -> float: ...`
  - Prefer modern Python 3.10+ union syntax `X | Y` and `X | None` over `Union[X, Y]` / `Optional[X]`.
  - Key `typing` constructs:
    - `Literal["RESTOCK", "RESERVE", "AUDIT"]` to constrain valid constant choices.
    - `Final[str]` to mark constants that type checkers forbid reassigning.
    - `TypeVar("T")` (or Python 3.12 PEP 695 `def first[T](items: list[T]) -> T | None:` and `type SkuMap = dict[str, InventoryItem]`) for generic helpers and clean aliases.
  - Validated at build/lint time with `mypy` or `pyright`.
- **Mutable vs Immutable Types**:
  - **Immutable**: `int`, `float`, `str`, `tuple`, `frozenset`, `bytes`. Once created, their value cannot change in memory; operations produce new objects. Safe as dict keys and set members (`RESTRICTED_SKUS: frozenset[str] = frozenset({"HAZ-001"})`).
  - **Mutable**: `list`, `dict`, `set`, `bytearray`, standard `@dataclass`. Can be modified in place. Passing a mutable object to a function allows in-place mutation!
- **Equality (`==`) vs Identity (`is`)**:
  - `==`: Compares object values via `__eq__`.
  - `is`: Compares memory addresses (identity via `id()`). Always use `is` when comparing against singleton `None`.

### Scope Rules (LEGB)
- Python resolves names in **LEGB** order:
  1. **L (Local)**: Inside the current function/lambda.
  2. **E (Enclosing)**: Inside outer enclosing functions (closures).
  3. **G (Global)**: Module-level namespace.
  4. **B (Built-in)**: Python built-ins (`len`, `sum`, `ValueError`).
- Avoid mutating module globals (`global`) — pass dependencies explicitly. Never shadow built-ins with local variable names like `list`, `dict`, `id`, or `sum`.

### Comprehensions & Idiomatic Control Flow
- Prefer comprehensions over manual `for` loops with `.append()`:
  - List comprehension: `[item.sku for item in items if item.quantity > 0]`
  - Dict comprehension: `{item.sku: item for item in items}`
  - Set comprehension: `{item.category for item in items if item.quantity > 0}`
  - Generator expression: `(item.unit_price for item in items)` (lazy evaluation)
- **The Walrus Operator (`:=`)**:
  - Assigns values to variables as part of a larger expression.
  - Useful for regex matches or while-reading streams.

```python
# Enterprise Walrus & Pattern Matching Example
import re
from typing import Optional

def parse_item_code(code: str) -> Optional[dict[str, str]]:
    if match := re.match(r"^(?P<prefix>[A-Z]{2})-(?P<num>\d{4})$", code):
        return match.groupdict()
    return None

def categorize_stock(level: int) -> str:
    match level:
        case 0:
            return "OUT_OF_STOCK"
        case l if l < 10:
            return "CRITICAL_LOW"
        case l if 10 <= l <= 50:
            return "ADEQUATE"
        case _:
            return "SURPLUS"
```

### Structured Error Handling
- Never use bare `except:`. It catches `SystemExit`, `KeyboardInterrupt`, and makes debugging impossible.
- Use `try / except / else / finally` cleanly: `else` runs only when no exception occurs in `try`; `finally` always runs for cleanup.
- Preserve original tracebacks with exception chaining: `raise InvalidRecordFormatException(...) from err`.
- Define custom application exceptions subclassing `Exception`.

```python
class InventoryBaseException(Exception):
    """Base exception for all inventory domain errors."""
    def __init__(self, message: str, code: str = "INVENTORY_ERROR") -> None:
        super().__init__(message)
        self.code = code

class InsufficientStockException(InventoryBaseException):
    def __init__(self, sku: str, requested: int, current: int) -> None:
        super().__init__(
            f"Insufficient stock for SKU '{sku}'. Requested {requested}, available {current}.",
            code="INSUFFICIENT_STOCK",
        )
        self.sku = sku
        self.requested = requested
        self.current = current
```

---

## 2. Common Pitfalls & Anti-Patterns

- ❌ **Mutable Default Arguments**: `def add_item(item, items=[])`: The default list is created once when the function is defined, sharing state across all calls! Always use `def add_item(item, items: list | None = None)`.
- ❌ **Bare `except:` Catch-All**: Catches system signals and masks genuine bugs like `NameError` or `TypoError`.
- ❌ **Modifying Collections While Iterating**: `for item in items: if item.expired: items.remove(item)` causes skipped elements. Always iterate over a copy or use a comprehension.
- ❌ **Overusing `is` for Value Equality**: `if a is 1000:` works for small cached integers (-5 to 256) but fails unpredictably for larger numbers. Always use `==`.

---

## 3. Interview Questions & Evaluation Criteria

1. **Why is using a mutable object as a default function argument an anti-pattern in Python?**
   - *Model Answer*: Default parameter values are evaluated once at function definition time (when the module is loaded), not at invocation time. If a mutable object like a list or dictionary is modified, subsequent calls to that function will retain the modified state across executions.
2. **What is the difference between `is` and `==` in Python?**
   - *Model Answer*: `==` checks value equality by calling the object's `__eq__` method, comparing if two objects hold equivalent contents. `is` checks reference/identity equality, comparing whether both operands point to the exact same memory address (`id(a) == id(b)`).
3. **What is structural pattern matching in Python 3.10+ and how does it differ from traditional switch statements?**
   - *Model Answer*: Structural pattern matching (`match`/`case`) not only checks values, but also inspects the structure and shape of objects (sequences, mappings, dataclass instances), unpacks variables within patterns, and allows guard clauses (`if`) for complex branch logic.

---

## 4. Trainee Doubts & Clarifications (Dynamically Updated)
- *(To be populated dynamically as trainee doubts are resolved by `python-clarifier`.)*

---

## 5. Code Review Findings & Best Practices (Dynamically Updated)

### Day 1 Review (`InventoryManagement` — `models.py`, `parser.py`, `test_inventory.py`)
- **Exhaustive `match`/`case` Branches**: Always include a `case _:` fallback (raising a domain exception or returning explicitly) inside functions using `match` — falling off the end silently returns `None` and triggers downstream `AttributeError` / `mypy` return errors.
- **`bool` Is a Subclass of `int` in Pattern Matching**: `case {"delta": int(delta)} if delta > 0:` matches `delta=True` (`True == 1 > 0`). Always guard integer patterns with `not isinstance(delta, bool)` when rejecting non-integer inputs.
- **Validate `math.isfinite()` on `float` Inputs**: `float("nan")` and `float("inf")` parse without raising `ValueError`, and `float("nan") < 0` evaluates to `False`. Always validate `math.isfinite(price)` before range checks.
- **Align `requires-python` with PEP 695 Syntax**: `type Alias = ...` statements require Python 3.12+. Ensure `pyproject.toml` specifies `requires-python = ">=3.12"` when using PEP 695 aliases.
- **Modern 3.11+ Stdlib & Domain Invariants**:
  - Prefer `enum.StrEnum` over `class MyEnum(str, Enum)` and `datetime.UTC` (`datetime.now(UTC)`) over `timezone.utc`.
  - Enforce domain invariants (non-empty strings, non-negative numbers) in dataclass `__post_init__`, not only in external parsers.
  - Accept `collections.abc.Sequence` / `Iterable` instead of invariant `list[T]` for read-only collection parameters.
- **No Uncovered Modules**: Every module (especially parsers and boundary error handlers) must have unit tests using `pytest` fixtures and `@pytest.mark.parametrize` before committing; indentation or dead-code defects hide wherever test coverage is 0%.

---
name: python-fundamentals
description: >-
  Day 1 Core Topic Skill: Python 3.12+ Fundamentals covering Variables & Data Types, Conditions & Loops,
  List/Dictionary/Set, Functions & Arguments, Basic OOPs, and Exception Handling.
---

# Day 1: Python Fundamentals

> **Syllabus Scope**:
> 1. Variables and Data Types
> 2. Conditions and Loops
> 3. List, Dictionary, and Set
> 4. Functions and Arguments
> 5. Basic OOPs
> 6. Exception Handling

---

## 1. Core Concepts & Enterprise Patterns

### 1. Variables and Data Types
- **Strong & Dynamic Typing**: Python is strongly typed (no automatic implicit coercion like `'5' + 2`) and dynamically typed (variables are name bindings/references to objects in memory, not fixed boxes).
- **Core Built-in Data Types**:
  - `int`: Arbitrary-precision integers (`quantity = 50`).
  - `float`: Double-precision floating-point numbers (`unit_price = 19.99`). *(Note: use `decimal.Decimal` for exact financial calculations.)*
  - `str`: Immutable Unicode text (`sku = "ELEC-1001"`). Supports f-strings (`f"{sku}: {quantity}"`).
  - `bool`: `True` or `False` (subclass of `int`).
  - `None` (`NoneType`): Represents absence of a value.
- **Type Checking & Casting**:
  - `int("42")`, `float("3.14")`, `str(100)`, `bool(value)`.
  - Prefer `isinstance(x, int)` over `type(x) == int` because `isinstance` respects inheritance.
- **Type Annotations (PEP 484 / 604 / 695)**:
  - Use type hints in modern Python: `def calculate_stock(sku: str, quantity: int) -> float: ...`
  - Modern union syntax: `X | Y` and `X | None`.
  - Useful `typing` constructs: `Literal["RESTOCK", "RESERVE", "AUDIT"]`, `Final[str]`, Python 3.12 generics (`def first[T](items: list[T]) -> T | None:`), and `type` aliases (`type SkuMap = dict[str, int]`).
- **Mutable vs Immutable Types**:
  - **Immutable**: `int`, `float`, `str`, `bool`, `tuple`, `frozenset`, `bytes`. Cannot be modified in place; operations create new objects. Safe as dict keys and set members.
  - **Mutable**: `list`, `dict`, `set`, `bytearray`, standard classes/dataclasses. Can be modified in place.
- **Equality (`==`) vs Identity (`is`)**:
  - `==` compares values (`__eq__`).
  - `is` compares memory identity (`id(a) == id(b)`). Always use `is None` / `is not None`.

### 2. Conditions and Loops
- **Conditional Statements (`if` / `elif` / `else`)**:
  - Evaluates truthiness (`bool(x)`). Falsy values: `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `set()`.
  - Prefer idiomatic truthiness checks (`if items:` instead of `if len(items) > 0:`).
  - Conditional expression (ternary): `status = "IN_STOCK" if qty > 0 else "OUT_OF_STOCK"`.
- **Structural Pattern Matching (`match` / `case`, Python 3.10+)**:
  - Matches values, object shapes, and supports guard clauses (`case l if l < 10:`).
- **Loops (`for` and `while`)**:
  - `for` iterates directly over any iterable (`for sku in skus:`).
  - Helpful built-ins:
    - `range(start, stop, step)` for numeric sequences.
    - `enumerate(items, start=1)` for `(index, value)` pairs instead of manual index counters.
    - `zip(skus, prices)` to iterate over multiple sequences in lockstep.
  - `while` repeats while a condition holds; always ensure a termination condition or `break`.
  - Loop control: `break` (exit loop), `continue` (skip to next iteration), `for ... else` / `while ... else` (`else` runs only if the loop completed normally without hitting `break`).
- **Walrus Operator (`:=`)**:
  - Assigns and evaluates in one expression, useful in `if` and `while` conditions.

```python
import re

def parse_item_code(code: str) -> dict[str, str] | None:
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

### 3. List, Dictionary, and Set
- **List (`list[T]`)**: Ordered, mutable, allows duplicates.
  - Indexing (`items[0]`, `items[-1]`) & slicing (`items[1:4]`).
  - Common methods: `.append()`, `.extend()`, `.insert()`, `.pop()`, `.remove()`, `.sort()`, `sorted(items)`.
  - List comprehension: `[item.sku for item in items if item.quantity > 0]`.
- **Dictionary (`dict[K, V]`)**: Key-value mapping, ordered by insertion (3.7+), O(1) average lookup. Keys must be hashable (immutable).
  - Safe access: `stock.get("SKU-1", 0)` instead of `stock["SKU-1"]` when key may be missing.
  - Updating/iterating: `.keys()`, `.values()`, `.items()`, `.setdefault()`, `|` merge operator (`merged = d1 | d2`).
  - Dict comprehension: `{item.sku: item.quantity for item in items}`.
- **Set (`set[T]`)**: Unordered, mutable collection of unique, hashable items. O(1) average membership testing (`if sku in active_skus:`).
  - Common methods: `.add()`, `.discard()` (safe if missing), `.remove()` (raises `KeyError` if missing).
  - Set operations: union (`a | b`), intersection (`a & b`), difference (`a - b`), symmetric difference (`a ^ b`).
  - Set comprehension: `{item.category for item in items}`.
  - Note: `{}` creates an empty `dict`, NOT an empty `set` — use `set()`.

### 4. Functions and Arguments
- **Defining Functions**: Use `def`, clear parameter/return type annotations, and docstrings. Functions without an explicit `return` return `None`.
- **Argument Passing**:
  - **Positional arguments**: Matched by position.
  - **Keyword arguments**: Matched by parameter name (`create_order(sku="A1", qty=5)`), improving readability.
  - **Default parameters**: `def reserve(sku: str, qty: int = 1) -> None:` (must come after non-default parameters).
  - **Variadic arguments**:
    - `*args`: Packs extra positional arguments into a `tuple` in `def`; `*iterable` unpacks positional arguments at call sites.
    - `**kwargs`: Packs extra keyword arguments into a `dict` in `def`; `**mapping` unpacks keyword arguments at call sites.
  - **Positional-only (`/`) & Keyword-only (`*`) markers**:
    - `def update_stock(sku: str, /, qty: int = 1, *, strict: bool = True) -> None:`
    - Full parameter order: `(pos_only, /, pos_or_kw, *args, kw_only, **kwargs)` (cannot combine bare `*` with `*args`).
- **Scope Rules (LEGB)**:
  - Python resolves names in **L (Local) -> E (Enclosing) -> G (Global) -> B (Built-in)** order.
  - Use `nonlocal` inside closures to rebind an enclosing variable (otherwise `count += 1` raises `UnboundLocalError` because assignment marks `count` local at compile time).
  - Avoid mutating module globals (`global`); pass dependencies explicitly and never shadow built-ins (`list`, `dict`, `id`, `str`, `sum`).

### 5. Basic OOPs
- **Classes & Objects**: A `class` is a blueprint; an instance is a concrete object created from it.
- **`__init__` & `self`**:
  - `__init__(self, ...)` initializes a newly created instance's state.
  - `self` refers to the specific instance on which a method is called.
- **Attributes & Methods**:
  - **Instance attributes**: Defined on `self` inside `__init__` (unique per object).
  - **Class attributes**: Defined on the class body (shared across all instances, e.g., constants like `DEFAULT_CURRENCY = "USD"`).
  - **Instance methods**: Functions inside a class taking `self` as first parameter.
- **Core OOP Pillars (Basics)**:
  - **Encapsulation**: Grouping data and behavior together; convention uses `_attr` for internal/protected attributes and `@property` for controlled access/validation.
  - **Inheritance**: `class PerishableItem(InventoryItem):` reuses and extends parent behavior using `super().__init__(...)`.
  - **Polymorphism**: Different classes implementing the same method signature (e.g., `calculate_discount()`) can be used interchangeably.

```python
class InventoryItem:
    """Represents a stock item in a warehouse."""
    warehouse_region: str = "US-EAST"

    def __init__(self, sku: str, name: str, quantity: int = 0) -> None:
        self.sku = sku
        self.name = name
        self._quantity = quantity

    @property
    def quantity(self) -> int:
        return self._quantity

    def restock(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Restock amount must be positive.")
        self._quantity += amount

    def __repr__(self) -> str:
        return f"InventoryItem(sku={self.sku!r}, quantity={self._quantity})"
```

### 6. Exception Handling
- **Structured Error Handling**:
  - `try`: Code that might raise an exception.
  - `except SpecificError as err`: Handle specific, expected errors cleanly. Never use bare `except:`.
  - `else`: Runs only if no exception occurred in `try`.
  - `finally`: Always runs (cleanup/resource release), whether an exception occurred or not.
- **Raising & Custom Exceptions**:
  - Validate preconditions early and `raise` meaningful exceptions (`ValueError`, `KeyError`, or domain-specific subclasses of `Exception`).
  - Preserve root cause with exception chaining: `raise InvalidRecordFormatException(...) from err`.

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
- ❌ **Bare `except:` Catch-All**: Catches `SystemExit` and `KeyboardInterrupt` and masks genuine bugs like `NameError` or `TypeError`.
- ❌ **Modifying Collections While Iterating**: `for item in items: if item.expired: items.remove(item)` causes skipped elements. Always iterate over a copy or use a comprehension.
- ❌ **Overusing `is` for Value Equality**: `if a is 1000:` works only for small cached integers (-5 to 256) and fails unpredictably for larger numbers. Always use `==` (except `is None`).
- ❌ **Using `{}` for an Empty Set**: `{}` creates an empty `dict`; always use `set()`.
- ❌ **Mutable Class Attributes Used as Instance Defaults**: Defining `tags = []` on a class body shares the same list across every instance; initialize mutable fields inside `__init__`.

---

## 3. Interview Questions & Evaluation Criteria

1. **Why is using a mutable object as a default function argument an anti-pattern in Python?**
   - *Model Answer*: Default parameter values are evaluated once at function definition time (when the module is loaded), not at invocation time. If a mutable object like a list or dictionary is modified, subsequent calls to that function will retain the modified state across executions.
2. **What is the difference between `is` and `==` in Python?**
   - *Model Answer*: `==` checks value equality by calling the object's `__eq__` method, comparing if two objects hold equivalent contents. `is` checks reference/identity equality, comparing whether both operands point to the exact same memory address (`id(a) == id(b)`).
3. **When would you choose a `list`, `dict`, or `set`?**
   - *Model Answer*: Use a `list` for ordered sequences that allow duplicates and index-based access; a `dict` for key-value associations with O(1) lookup by key; and a `set` for deduplication, fast O(1) membership checks, and mathematical set operations.
4. **What is the difference between `*args` and `**kwargs`?**
   - *Model Answer*: `*args` packs extra positional arguments into a `tuple`, while `**kwargs` packs extra keyword arguments into a `dict`.
5. **What is `self` in a Python class, and what does `__init__` do?**
   - *Model Answer*: `self` is the explicit reference to the current instance passed automatically to instance methods. `__init__` is the initializer method called right after object creation to set up instance attributes.
6. **What is structural pattern matching in Python 3.10+ and how does it differ from traditional switch statements?**
   - *Model Answer*: Structural pattern matching (`match`/`case`) not only checks values, but also inspects the structure and shape of objects (sequences, mappings, dataclass instances), unpacks variables within patterns, and allows guard clauses (`if`) for complex branch logic.

---

## 4. Trainee Doubts & Clarifications (Dynamically Updated)

### Enterprise Signatures (`/` and `*`), `*args`/`**kwargs`, LEGB & Mutable Defaults
1. **Why use positional-only (`/`) and keyword-only (`*`) markers?**
   - `/` (positional-only) prevents callers from coupling to internal parameter names (allowing safe renames later) and prevents `**kwargs` key collisions (e.g., `def record_event(event_name: str, /, **metadata)` lets a caller pass `event_name="..."` inside `metadata` without `TypeError: got multiple values`).
   - `*` (keyword-only) eliminates "boolean blindness" at call sites by forcing callers to name flags (`strict=False` instead of bare `False`). Keyword-only parameters can also be required (no default).
   - **Strict parameter order**: `(pos_only, /, pos_or_kw, *args, kw_only, **kwargs)` — `*args` and bare `*` are mutually exclusive because `*args` already transitions to keyword-only parameters.
2. **How do `*args` and `**kwargs` differ between `def` and call sites?**
   - In `def`: `*args` **packs** extra positional arguments into a `tuple`, and `**kwargs` **packs** extra keyword arguments into a `dict`.
   - At a call site (`fn(*items, **mapping)`): `*` **unpacks** an iterable into positional arguments, and `**` **unpacks** a mapping into keyword arguments (commonly used together in decorators/wrappers to forward `fn(*args, **kwargs)`).
3. **Why does incrementing an enclosing variable inside a nested function raise `UnboundLocalError`?**
   - Python determines variable scopes at **compile time**, not line by line. Any assignment (`=`, `+=`, `for x in ...`) inside a function marks that name as **Local** across the entire function body. Writing `count += 1` without `nonlocal count` reads local `count` before assignment, raising `UnboundLocalError`.
   - Use `nonlocal` for isolated closure state; avoid `global` in enterprise code because module globals leak shared state across requests and unit tests. Also avoid shadowing built-ins (`list`, `dict`, `id`, `str`) since Local/Global scopes are searched before Built-in (`L -> E -> G -> B`).
4. **Why do mutable default arguments leak state across calls, and why `is None` instead of `or []`?**
   - `def` is executed once at module load time; default expressions (`tags=[]`) are evaluated **once** and stored in `fn.__defaults__` (or `fn.__kwdefaults__` for keyword-only defaults). Every call omitting `tags` shares and mutates that exact same list object.
   - Always use `tags: list[str] | None = None` and check `if tags is not None:` (not `if tags:` or `tags or []`), because an empty list `[]` passed by a caller is falsy and would be silently replaced instead of respected. Use `list(tags)` when you need a defensive copy.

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
- **Shadowed `match` Branches & Unused Normalized Locals**: Avoid merging distinct operations like `("RESTOCK" | "SELL")` in a single pattern unless the branch body switches on `op`, and verify normalized variables (e.g., `normalized_sku`) are actually used in subsequent lookups.
- **Mis-Indented `__main__` Blocks After `return`**: Keep `if __name__ == "__main__":` at module top level; indenting it inside a function after `return` turns the script entrypoint into silent dead code.

---
name: python-oop-dunder
description: >-
  Object-Oriented Programming in modern Python: Classes, encapsulation with @property,
  dunder/magic methods (__repr__, __eq__, __hash__, __enter__/__exit__), dataclasses, and Protocols.
---

# Object-Oriented Python & Dunder Protocols

## 1. Core Concepts & Protocols

### Classes, Encapsulation & Properties
- In Python, encapsulation is idiomatic: prefix private attributes with `_` (convention) or `__` (name mangling).
- Use `@property` instead of Java-style `get_value()` and `set_value()` methods.

```python
class Warehouse:
    def __init__(self, name: str, max_capacity: int) -> None:
        self.name = name
        self._max_capacity = max_capacity
        self._current_occupancy = 0

    @property
    def max_capacity(self) -> int:
        return self._max_capacity

    @property
    def available_capacity(self) -> int:
        return self._max_capacity - self._current_occupancy

    def store(self, units: int) -> None:
        if units > self.available_capacity:
            raise ValueError(f"Cannot store {units} units. Available: {self.available_capacity}")
        self._current_occupancy += units
```

### Essential Dunder (Double Underscore) Methods
- **Representation**:
  - `__str__`: Readable string for end users (called by `str()` and `print()`).
  - `__repr__`: Unambiguous developer representation (called by REPL, logging, and fallback for `str`).
- **Equality & Hashing**:
  - `__eq__`: Value equality comparison.
  - `__hash__`: Generates integer hash for using instances as dictionary keys or in `set`s.
  - *Rule*: If you override `__eq__`, you must also override `__hash__` (or set `__hash__ = None` if mutable).
- **Context Managers (`with` statement)**:
  - `__enter__`: Acquires resource, returns target for `as`.
  - `__exit__(exc_type, exc_val, exc_tb)`: Cleans up resource. Returns `True` to suppress exceptions or `False`/`None` to propagate.

```python
class StockLock:
    """Atomic stock lock context manager."""
    def __init__(self, sku: str) -> None:
        self.sku = sku
        self.acquired = False

    def __enter__(self) -> "StockLock":
        # Simulate acquiring atomic lock
        self.acquired = True
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.acquired = False
        # Do not suppress exceptions
```

### Modern Dataclasses (PEP 557)
- Automatically generates `__init__`, `__repr__`, `__eq__`, and optionally `__hash__`.
- Use `frozen=True` for immutable value objects!

```python
from dataclasses import dataclass, field
from datetime import datetime, timezone

@dataclass(frozen=True, slots=True)
class StockAuditEntry:
    sku: str
    counted_quantity: int
    auditor_id: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
```

---

## 2. Common Pitfalls & Anti-Patterns

- ❌ **Overriding `__eq__` Without `__hash__`**: Makes the class unhashable, causing `TypeError: unhashable type` when placed in a `set` or used as a `dict` key.
- ❌ **Using `type()` Instead of `isinstance()` for Polymorphism**: `type(x) == Parent` breaks inheritance and subclasses. Always use `isinstance(x, Parent)`.
- ❌ **Silent Exception Suppression in `__exit__`**: Returning `True` unconditionally in `__exit__` swallows all exceptions (even critical bugs), masking errors.

---

## 3. Interview Questions & Evaluation Criteria

1. **What is the difference between `__str__` and `__repr__` in Python?**
   - *Model Answer*: `__str__` is intended to provide an informal, user-friendly string representation of an object. `__repr__` is intended to provide an unambiguous, detailed representation primarily for debugging, often resembling valid Python code that could recreate the object.
2. **What happens under the hood when a class uses `slots=True` in a `@dataclass` or `__slots__`?**
   - *Model Answer*: Python objects normally store instance attributes in a dynamic dictionary (`__dict__`). Defining `__slots__` tells CPython to allocate a fixed-size array of attribute pointers directly in the C struct, eliminating the per-instance dictionary, saving significant memory, and speeding up attribute access.
3. **How does the Context Manager protocol ensure safe resource deallocation in Python?**
   - *Model Answer*: The `with` statement guarantees that the `__exit__` method is called even if an exception occurs within the block. `__exit__` receives any exception details, cleans up resources (closing files, releasing locks, rolling back transactions), and decides whether to propagate or suppress the exception.

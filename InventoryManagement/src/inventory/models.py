import math
import uuid
from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import StrEnum


class ItemCategory(StrEnum):
    """Supported inventory item categories."""

    ELECTRONICS = "ELECTRONICS"
    FURNITURE = "FURNITURE"
    STATIONERY = "STATIONERY"
    HARDWARE = "HARDWARE"


@dataclass(slots=True)
class InventoryItem:
    """Domain entity representing an inventory SKU and its current stock."""

    name: str
    sku: str
    category: ItemCategory
    unit_price: float
    quantity_on_hand: int = 0
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    def __post_init__(self) -> None:
        if not self.name or not self.name.strip():
            raise ValueError("Item name cannot be empty.")
        if not self.sku or not self.sku.strip():
            raise ValueError("Item SKU cannot be empty.")
        if isinstance(self.unit_price, bool) or not math.isfinite(self.unit_price) or self.unit_price < 0:
            raise ValueError("Unit price must be a finite non-negative number.")
        if (
            isinstance(self.quantity_on_hand, bool)
            or not isinstance(self.quantity_on_hand, int)
            or self.quantity_on_hand < 0
        ):
            raise ValueError("Quantity on hand must be a non-negative integer.")

    def update_stock(self, delta: int) -> None:
        """Update inventory stock with type and boundary checks."""
        if isinstance(delta, bool) or not isinstance(delta, int):
            raise TypeError(f"delta must be an int, got {type(delta).__name__}")
        new_quantity = self.quantity_on_hand + delta
        if new_quantity < 0:
            raise ValueError(
                f"Insufficient stock for SKU '{self.sku}'. "
                f"Current: {self.quantity_on_hand}, Requested delta: {delta}"
            )
        self.quantity_on_hand = new_quantity

    @property
    def total_valuation(self) -> float:
        """Compute valuation for this item stock."""
        return round(self.unit_price * self.quantity_on_hand, 2)

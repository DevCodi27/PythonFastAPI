from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Optional
import uuid


class ItemCategory(str, Enum):
    ELECTRONICS = "ELECTRONICS"
    FURNITURE = "FURNITURE"
    STATIONERY = "STATIONERY"
    HARDWARE = "HARDWARE"


@dataclass
class InventoryItem:
    name: str
    sku: str
    category: ItemCategory
    unit_price: float
    quantity_on_hand: int = 0
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def update_stock(self, delta: int) -> None:
        """Update inventory stock with boundary checks."""
        new_quantity = self.quantity_on_hand + delta
        if new_quantity < 0:
            raise ValueError(f"Insufficient stock for SKU '{self.sku}'. Current: {self.quantity_on_hand}, Requested delta: {delta}")
        self.quantity_on_hand = new_quantity

    @property
    def total_valuation(self) -> float:
        """Compute valuation for this item stock."""
        return round(self.unit_price * self.quantity_on_hand, 2)

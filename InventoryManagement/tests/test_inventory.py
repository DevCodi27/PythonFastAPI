import pytest
from inventory.models import InventoryItem, ItemCategory


def test_inventory_item_creation():
    item = InventoryItem(
        name="Ergonomic Keyboard",
        sku="KB-001",
        category=ItemCategory.ELECTRONICS,
        unit_price=120.50,
        quantity_on_hand=10,
    )
    assert item.name == "Ergonomic Keyboard"
    assert item.sku == "KB-001"
    assert item.quantity_on_hand == 10
    assert item.total_valuation == 1205.00


def test_update_stock_success():
    item = InventoryItem(
        name="Office Chair",
        sku="CH-002",
        category=ItemCategory.FURNITURE,
        unit_price=250.00,
        quantity_on_hand=5,
    )
    item.update_stock(3)
    assert item.quantity_on_hand == 8
    assert item.total_valuation == 2000.00


def test_update_stock_insufficient_raises_value_error():
    item = InventoryItem(
        name="Desk Lamp",
        sku="LP-003",
        category=ItemCategory.HARDWARE,
        unit_price=45.00,
        quantity_on_hand=2,
    )
    with pytest.raises(ValueError, match="Insufficient stock"):
        item.update_stock(-5)

import math
from typing import Any

import pytest
from inventory.models import InventoryItem, ItemCategory
from inventory.parser import RawRecord, process_dataset


@pytest.fixture
def sample_item() -> InventoryItem:
    return InventoryItem(
        name="Office Chair",
        sku="CH-002",
        category=ItemCategory.FURNITURE,
        unit_price=250.00,
        quantity_on_hand=5,
    )


def test_inventory_item_creation() -> None:
    # Arrange & Act
    item = InventoryItem(
        name="Ergonomic Keyboard",
        sku="KB-001",
        category=ItemCategory.ELECTRONICS,
        unit_price=120.50,
        quantity_on_hand=10,
    )

    # Assert
    assert item.name == "Ergonomic Keyboard"
    assert item.sku == "KB-001"
    assert item.category == ItemCategory.ELECTRONICS
    assert item.quantity_on_hand == 10
    assert item.total_valuation == 1205.00


def test_update_stock_restock_and_sell_to_zero(sample_item: InventoryItem) -> None:
    # Act
    sample_item.update_stock(3)
    assert sample_item.quantity_on_hand == 8
    assert sample_item.total_valuation == 2000.00

    sample_item.update_stock(-8)

    # Assert
    assert sample_item.quantity_on_hand == 0
    assert sample_item.total_valuation == 0.00


def test_update_stock_insufficient_raises_value_error(sample_item: InventoryItem) -> None:
    # Act & Assert
    with pytest.raises(ValueError, match="Insufficient stock"):
        sample_item.update_stock(-10)


@pytest.mark.parametrize("bad_delta", [True, False, 1.5, "3"])
def test_update_stock_rejects_non_int_and_bool(sample_item: InventoryItem, bad_delta: Any) -> None:
    # Act & Assert
    with pytest.raises(TypeError, match="delta must be an int"):
        sample_item.update_stock(bad_delta)


@pytest.mark.parametrize(
    ("kwargs", "expected_msg"),
    [
        ({"name": "   "}, "Item name cannot be empty"),
        ({"sku": ""}, "Item SKU cannot be empty"),
        ({"unit_price": -1.0}, "Unit price"),
        ({"unit_price": math.nan}, "Unit price"),
        ({"unit_price": math.inf}, "Unit price"),
        ({"quantity_on_hand": -1}, "Quantity on hand"),
        ({"quantity_on_hand": True}, "Quantity on hand"),
    ],
)
def test_inventory_item_post_init_rejects_invalid_values(kwargs: dict[str, Any], expected_msg: str) -> None:
    # Arrange
    defaults: dict[str, Any] = {
        "name": "Desk Lamp",
        "sku": "LP-003",
        "category": ItemCategory.HARDWARE,
        "unit_price": 45.00,
        "quantity_on_hand": 2,
    }
    defaults.update(kwargs)

    # Act & Assert
    with pytest.raises(ValueError, match=expected_msg):
        InventoryItem(**defaults)


def test_process_dataset_parses_restocks_and_sells_with_normalization() -> None:
    # Arrange
    records: tuple[RawRecord, ...] = (
        " kb-001 | Ergonomic Keyboard | electronics | 120.50 | 10 ",
        "CH-002|Office Chair|FURNITURE|250.00|5",
        {"op": "RESTOCK", "sku": " kb-001 ", "delta": 5},
        {"op": "SELL", "sku": "ch-002", "delta": 5},
    )

    # Act
    catalog, errors = process_dataset(records)

    # Assert
    assert errors == []
    assert catalog["KB-001"].quantity_on_hand == 15
    assert catalog["KB-001"].total_valuation == 1807.50
    assert catalog["CH-002"].quantity_on_hand == 0
    assert catalog["CH-002"].total_valuation == 0.00


def test_process_dataset_captures_domain_and_duplicate_errors() -> None:
    # Arrange
    records: list[RawRecord] = [
        "KB-001|Keyboard|ELECTRONICS|100.0|5",
        "KB-001|Duplicate Keyboard|ELECTRONICS|999.0|99",
        {"op": "SELL", "sku": "KB-001", "delta": 10},
        {"op": "RESTOCK", "sku": "XX-999", "delta": 3},
    ]

    # Act
    catalog, errors = process_dataset(records)

    # Assert
    assert len(errors) == 3
    assert "already exists in catalog" in errors[0]
    assert "Insufficient stock" in errors[1]
    assert "does not exist in catalog" in errors[2]
    assert catalog["KB-001"].name == "Keyboard"
    assert catalog["KB-001"].quantity_on_hand == 5


@pytest.mark.parametrize(
    "bad_record",
    [
        "BAD-LINE|MissingFields",
        "   ",
        "INVALID|Keyboard|ELECTRONICS|10.0|1",
        "KB-001|   |ELECTRONICS|10.0|1",
        "KB-001|Keyboard|FOOD|10.0|1",
        "KB-001|Keyboard|ELECTRONICS|not-a-float|1",
        "KB-001|Keyboard|ELECTRONICS|10.0|1.5",
        "KB-001|Keyboard|ELECTRONICS|-5.0|1",
        "KB-001|Keyboard|ELECTRONICS|10.0|-1",
        "KB-001|Keyboard|ELECTRONICS|nan|1",
        "KB-001|Keyboard|ELECTRONICS|inf|1",
        {"op": "RESTOCK", "sku": "KB-001", "delta": True},
        {"op": "SELL", "sku": "KB-001", "delta": 0},
        {"op": "SELL", "sku": "KB-001", "delta": -2},
        {"op": "UNKNOWN", "sku": "KB-001", "delta": 2},
        12345,
    ],
)
def test_process_dataset_rejects_malformed_records(bad_record: Any) -> None:
    # Act
    catalog, errors = process_dataset([bad_record])

    # Assert
    assert catalog == {}
    assert len(errors) == 1
    assert "Invalid record" in errors[0]

from collections.abc import Callable, Iterable

from inventory.models import InventoryItem

def reconcile_warehouse(primary_skus: Iterable[str], backup_skus: Iterable[str],/) -> dict[str, str[str]]:
    primary_set = {sku.strip().upper() for sku in primary_skus if sku.strip()}
    backup_set = {backup.strip().upper() for backup in backup_skus if backup.strip()}

    return {
        "only_primary": primary_set - backup_set,
        "in_both": primary_set & backup_set,
        "all_skus": primary_set | backup_set
    }


def make_sku_auditor(catalog: dict[str, InventoryItem]) -> Callable[...,list[str]]:
    audit_run: int = 0

    def audit(*sku: str, include_zero_stack: bool = False, **note: str) -> list[str]:
        nonlocal audit_run
        audit_run += 1

        warnings: list[str] = []
        note_suffix = (
            f"({', '.join(f'{k}={v}' for k,v in note.items())})" if note else ""
        )

        for raw_sku in sku:
            sku = raw_sku.strip().upper()
            item = catalog.get(sku)
            if item is None:
                warnings.append(f"[run {audit_run}] Unknown SKU: {sku}{note_suffix}")
            elif include_zero_stack and item.quantity_on_hand == 0:
                warnings.append(f"[run {audit_run}] Zero stock of SKU: {sku}{note_suffix}")

        return warnings
    return audit

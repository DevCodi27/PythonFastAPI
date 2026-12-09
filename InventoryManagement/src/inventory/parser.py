import re
from typing import Final, Literal
from inventory.models import InventoryItem, ItemCategory

SKU_REGE: Final[re.Pattern[str]] = re.compile(r"^[A-Z]{2,4}-\d{3,4}$")
type RawRecord = str | dict[str,object]
type Catlog = dict[str, InventoryItem]
Operation = Literal["RESTOCK","SELL"]

class InventoryBaseException(Exception):
    """Base exception of all inventory domain errors."""

    def __init__(self, message: str, code: str = "INVENTORY_ERROR")->None:
        super().__init__(message)
        self.code = code

class InventoryRecordFormatException(InventoryBaseException):
    """Raised when a raw record cannot be parsed or fails validation."""

    def __init__(self, raw_record: RawRecord, reason: str) -> None:
        super().__init__(f"Invalid record ({reason}): {raw_record!r}", code="INVALID_RECORD")
        self.raw_record = raw_record

class UnknownSkuException(InventoryBaseException):                                                             
    """Raised when an operation targets a SKU not present in the catalog."""                                   
                                                                                                                
    def __init__(self, sku: str) -> None:                                                                      
        super().__init__(f"SKU '{sku}' does not exist in catalog.", code="UNKNOWN_SKU")                        
        self.sku = sku 

def _parse_category(raw_category: str, raw_record: RawRecord) -> ItemCategory:
    try:
        return ItemCategory(raw_category.strip().upper())
    except ValueError as err:
        raise InventoryRecordFormatException(raw_record, f"unknown category {raw_category!r}") from err

def _parse_pipe_record(line: str) -> InventoryItem:
    parts = [part.strip() for part in line.split("|")]
    match parts:
        case [sku, name, raw_cat, raw_price, raw_qty]:
            if not (sku_match := SKU_REGE.match(sku.upper())):
                raise InventoryRecordFormatException(line, f"Invalid SKU format {sku!r}")

            category = _parse_category(raw_cat, line)
            try:
                price = float(raw_price)
                qty = int(raw_qty)
            except ValueError as err:
                raise InventoryRecordFormatException(line, "price must be float and qty must be int") from err

            if price < 0 or qty < 0:                                                                           
                raise InventoryRecordFormatException(line, "price and quantity cannot be negative")

            return InventoryItem(
                name=name,
                sku=sku_match.group(0),
                category=category,
                unit_price=price,
                quantity_on_hand=qty,
            )

def process_dataset(records: list[RawRecord]) -> tuple[Catlog, list[str]]:                                    
    """Parse heterogeneous inventory records into a SKU-indexed catalog and error log."""                      
    catalog: Catlog = {}                                                                                      
    errors: list[str] = []                                                                                     
                                                                                                                
    for record in records:                                                                                     
        try:                                                                                                   
            match record:                                                                                      
                case str(line) if line.strip():                                                                
                    item = _parse_pipe_record(line)                                                            
                    catalog[item.sku] = item                                                                   
                                                                                                                
                case {"op": ("RESTOCK" | "SELL") as op, "sku": str(sku), "delta": int(delta)} if (
                    not isinstance(delta, bool) and delta > 0
                    ):
                    normalized_sku = sku.strip().upper()                 
                    if (item := catalog.get(sku)) is None:                                                     
                        raise UnknownSkuException(sku)                                                         
                    item.update_stock(delta)                                                                   
                                                                                                                
                case {"op": "SELL", "sku": str(sku), "delta": int(delta)} if delta > 0:                        
                    if (item := catalog.get(sku)) is None:                                                     
                        raise UnknownSkuException(sku)                                                         
                    item.update_stock(-delta)                                                                  
                                                                                                                
                case _:                                                                                        
                    raise InventoryRecordFormatException(record, "unsupported record shape or invalid values")   
                                                                                                                
        except (InventoryBaseException, ValueError) as err:                                                    
            errors.append(str(err))                                                                            
                                                                                                                
    return catalog, errors                                                                                     
                                                                                                                   
                                                                                                                   
    if __name__ == "__main__":                                                                                     
        sample_data: list[RawRecord] = [                                                                           
            "KB-001|Ergonomic Keyboard|ELECTRONICS|120.50|10",                                                     
            "CH-002|Office Chair|FURNITURE|250.00|5",                                                              
            {"op": "RESTOCK", "sku": "KB-001", "delta": 5},                                                        
            {"op": "SELL", "sku": "CH-002", "delta": 10},      # Triggers insufficient stock                       
            "BAD-LINE|MissingFields",                           # Triggers InvalidRecordFormatException            
            {"op": "RESTOCK", "sku": "XX-999", "delta": 3},     # Triggers UnknownSkuException                     
        ]                                                                                                          
                                                                                                                   
        catalog, error_log = process_dataset(sample_data)                                                          
                                                                                                                   
        # Comprehension summary                                                                                    
        valuations: dict[str, float] = {sku: item.total_valuation for sku, item in catalog.items()}                
        print("Catalog valuations:", valuations)                                                                   
        print("Errors captured:", error_log)

        
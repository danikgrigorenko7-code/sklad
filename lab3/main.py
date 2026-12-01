from typing import Dict, List

def receive(stock: Dict[str, dict], sku: str, name: str, qty: int) -> None:
    if qty <= 0:
        raise ValueError("qty must be > 0")
    if sku in stock:
        stock[sku]["qty"] += qty
    else:
        stock[sku] = {"name": name, "qty": qty}

def issue(stock: Dict[str, dict], sku: str, qty: int) -> None:
    if qty <= 0:
        raise ValueError("qty must be > 0")
    if sku not in stock:
        raise KeyError("unknown sku")
    if stock[sku]["qty"] < qty:
        raise ValueError("not enough stock")
    stock[sku]["qty"] -= qty

def remaining(stock: Dict[str, dict], sku: str) -> int:
    if sku not in stock:
        raise KeyError("unknown sku")
    return stock[sku]["qty"]

def below_threshold(stock: Dict[str, dict], threshold: int) -> List[str]:
    return sorted(sku for sku, item in stock.items() if item["qty"] < threshold)

def total_units(stock: Dict[str, dict]) -> int:
    return sum(item["qty"] for item in stock.values())

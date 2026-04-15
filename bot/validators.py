import re
from typing import Optional

def validate_symbol(symbol: str) -> str:
    """Validates the trading symbol (e.g., BTCUSDT)."""
    if not symbol or not re.match(r"^[A-Z0-9]{3,12}$", symbol.upper()):
        raise ValueError(f"Invalid symbol format: {symbol}. Example: BTCUSDT")
    return symbol.upper()

def validate_side(side: str) -> str:
    """Validates the order side."""
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError(f"Invalid side: {side}. Must be BUY or SELL.")
    return side

def validate_order_type(order_type: str) -> str:
    """Validates the order type."""
    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError(f"Invalid order type: {order_type}. Support: MARKET, LIMIT.")
    return order_type

def validate_quantity(quantity: float) -> float:
    """Validates the order quantity."""
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")
    return float(quantity)

def validate_price(price: Optional[float], order_type: str) -> Optional[float]:
    """Validates the price, required for LIMIT orders."""
    if order_type.upper() == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("Price is required and must be greater than zero for LIMIT orders.")
        return float(price)
    return None

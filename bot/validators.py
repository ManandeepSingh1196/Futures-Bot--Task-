import re
from typing import Tuple, Optional

def validate_symbol(symbol: str) -> bool:
    """Validate symbol format (e.g., BTCUSDT). Must be uppercase alphanumeric."""
    if not symbol:
        return False
    return bool(re.match(r'^[A-Z0-9]{3,20}$', symbol))

def validate_side(side: str) -> bool:
    """Validate order side is either BUY or SELL."""
    return side.upper() in ["BUY", "SELL"]

def validate_order_type(order_type: str) -> bool:
    """Validate order type is either MARKET or LIMIT."""
    return order_type.upper() in ["MARKET", "LIMIT"]

def validate_quantity(quantity: float) -> bool:
    """Validate quantity is a positive number."""
    try:
        q = float(quantity)
        return q > 0
    except (ValueError, TypeError):
        return False

def validate_price(price: Optional[float], order_type: str) -> Tuple[bool, str]:
    """
    Validate price based on order type.
    Must be a positive float if LIMIT. For MARKET, price is ignored.
    """
    if order_type.upper() == "LIMIT":
        if price is None:
            return False, "Price is required for LIMIT orders."
        try:
            p = float(price)
            if p <= 0:
                return False, "Price must be greater than 0."
        except (ValueError, TypeError):
            return False, "Price must be a valid number."
            
    return True, ""

def validate_all(symbol: str, side: str, order_type: str, quantity: float, price: Optional[float]) -> Tuple[bool, str]:
    """Run all validations and return result and error message if any."""
    if not validate_symbol(symbol):
        return False, f"Invalid symbol: {symbol}"
    
    if not validate_side(side):
        return False, f"Invalid side: {side}. Must be BUY or SELL."
        
    if not validate_order_type(order_type):
        return False, f"Invalid order type: {order_type}. Must be MARKET or LIMIT."
        
    if not validate_quantity(quantity):
        return False, f"Invalid quantity: {quantity}. Must be > 0."
        
    price_valid, price_msg = validate_price(price, order_type)
    if not price_valid:
        return False, price_msg
        
    return True, "Validation successful"

"""Input validation utilities for trading bot."""
from typing import Tuple


class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass


def validate_symbol(symbol: str) -> str:
    """
    Validate trading symbol.
    
    Args:
        symbol: Trading pair symbol (e.g., BTCUSDT)
        
    Returns:
        Uppercase symbol
        
    Raises:
        ValidationError: If symbol is invalid
    """
    if not symbol or not isinstance(symbol, str):
        raise ValidationError("Symbol must be a non-empty string")
    
    symbol = symbol.upper().strip()
    
    if not symbol.endswith('USDT'):
        raise ValidationError("Symbol must end with USDT for USDT-M futures")
    
    if len(symbol) < 5:
        raise ValidationError("Symbol appears to be too short")
    
    return symbol


def validate_side(side: str) -> str:
    """
    Validate order side.
    
    Args:
        side: Order side (BUY/SELL)
        
    Returns:
        Uppercase side
        
    Raises:
        ValidationError: If side is invalid
    """
    if not side or not isinstance(side, str):
        raise ValidationError("Side must be a non-empty string")
    
    side = side.upper().strip()
    
    if side not in ['BUY', 'SELL']:
        raise ValidationError("Side must be either BUY or SELL")
    
    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate order type.
    
    Args:
        order_type: Type of order (MARKET/LIMIT)
        
    Returns:
        Uppercase order type
        
    Raises:
        ValidationError: If order type is invalid
    """
    if not order_type or not isinstance(order_type, str):
        raise ValidationError("Order type must be a non-empty string")
    
    order_type = order_type.upper().strip()
    
    if order_type not in ['MARKET', 'LIMIT']:
        raise ValidationError("Order type must be either MARKET or LIMIT")
    
    return order_type


def validate_quantity(quantity: float) -> float:
    """
    Validate order quantity.
    
    Args:
        quantity: Order quantity
        
    Returns:
        Validated quantity
        
    Raises:
        ValidationError: If quantity is invalid
    """
    try:
        quantity = float(quantity)
    except (TypeError, ValueError):
        raise ValidationError("Quantity must be a valid number")
    
    if quantity <= 0:
        raise ValidationError("Quantity must be greater than 0")
    
    return quantity


def validate_price(price: float) -> float:
    """
    Validate order price.
    
    Args:
        price: Order price
        
    Returns:
        Validated price
        
    Raises:
        ValidationError: If price is invalid
    """
    try:
        price = float(price)
    except (TypeError, ValueError):
        raise ValidationError("Price must be a valid number")
    
    if price <= 0:
        raise ValidationError("Price must be greater than 0")
    
    return price


def validate_order_params(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None
) -> Tuple[str, str, str, float, float]:
    """
    Validate all order parameters.
    
    Args:
        symbol: Trading symbol
        side: Order side
        order_type: Order type
        quantity: Order quantity
        price: Order price (required for LIMIT orders)
        
    Returns:
        Tuple of validated parameters
        
    Raises:
        ValidationError: If any parameter is invalid
    """
    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_quantity(quantity)
    
    if order_type == 'LIMIT':
        if price is None:
            raise ValidationError("Price is required for LIMIT orders")
        price = validate_price(price)
    
    return symbol, side, order_type, quantity, price

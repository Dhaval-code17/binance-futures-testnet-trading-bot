from typing import Optional

from bot.exceptions import ValidationError

# Allowed values
VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_LIMIT"}


def validate_symbol(symbol: str) -> str:
    """
    Validates that the trading symbol is a non-empty string.

    Args:
        symbol (str): The trading pair symbol, e.g. ``"BTCUSDT"``.

    Returns:
        str: The uppercased symbol if valid.

    Raises:
        ValidationError: If the symbol is empty or not a string.
    """
    if not isinstance(symbol, str) or not symbol.strip():
        raise ValidationError("Symbol must be a non-empty string (e.g. 'BTCUSDT').")
    return symbol.strip().upper()


def validate_side(side: str) -> str:
    """
    Validates that the order side is either BUY or SELL.

    Args:
        side (str): The order direction — ``"BUY"`` or ``"SELL"``.

    Returns:
        str: The uppercased side if valid.

    Raises:
        ValidationError: If the side is not ``"BUY"`` or ``"SELL"``.
    """
    if not isinstance(side, str) or side.strip().upper() not in VALID_SIDES:
        raise ValidationError(
            f"Invalid side '{side}'. Must be one of: {', '.join(sorted(VALID_SIDES))}."
        )
    return side.strip().upper()


def validate_order_type(order_type: str) -> str:
    """
    Validates that the order type is one of the supported types.

    Supported types: ``MARKET``, ``LIMIT``, ``STOP_LIMIT``.

    Args:
        order_type (str): The order type string.

    Returns:
        str: The uppercased order type if valid.

    Raises:
        ValidationError: If the order type is not supported.
    """
    if not isinstance(order_type, str) or order_type.strip().upper() not in VALID_ORDER_TYPES:
        raise ValidationError(
            f"Invalid order type '{order_type}'. "
            f"Must be one of: {', '.join(sorted(VALID_ORDER_TYPES))}."
        )
    return order_type.strip().upper()


def validate_quantity(quantity: float) -> float:
    """
    Validates that the order quantity is a positive number.

    Args:
        quantity (float): The number of contracts/units to trade.

    Returns:
        float: The quantity if valid.

    Raises:
        ValidationError: If quantity is not a positive number.
    """
    if not isinstance(quantity, (int, float)) or isinstance(quantity, bool):
        raise ValidationError("Quantity must be a numeric value.")
    if quantity <= 0:
        raise ValidationError(f"Quantity must be greater than 0, got {quantity}.")
    return float(quantity)


def validate_price(price: float) -> float:
    """
    Validates that the order price is a positive number.

    Args:
        price (float): The limit or stop price for the order.

    Returns:
        float: The price if valid.

    Raises:
        ValidationError: If price is not a positive number.
    """
    if not isinstance(price, (int, float)) or isinstance(price, bool):
        raise ValidationError("Price must be a numeric value.")
    if price <= 0:
        raise ValidationError(f"Price must be greater than 0, got {price}.")
    return float(price)


def validate_order_inputs(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
) -> dict:
    """
    Composite validator that runs all individual validators for an order.

    Validates symbol, side, order type, and quantity unconditionally.
    Validates price only when provided (required for LIMIT and STOP_LIMIT orders).

    Args:
        symbol     (str):            Trading pair, e.g. ``"BTCUSDT"``.
        side       (str):            ``"BUY"`` or ``"SELL"``.
        order_type (str):            ``"MARKET"``, ``"LIMIT"``, or ``"STOP_LIMIT"``.
        quantity   (float):          Contract quantity — must be > 0.
        price      (float, optional): Limit/stop price — must be > 0 if provided.

    Returns:
        dict: A dictionary of sanitised and normalised order parameters::

            {
                "symbol":     "BTCUSDT",
                "side":       "BUY",
                "order_type": "LIMIT",
                "quantity":   0.01,
                "price":      30000.0,   # None for MARKET orders
            }

    Raises:
        ValidationError: If any individual validation check fails.
    """
    validated_symbol = validate_symbol(symbol)
    validated_side = validate_side(side)
    validated_order_type = validate_order_type(order_type)
    validated_quantity = validate_quantity(quantity)

    # Price is required for non-MARKET order types
    validated_price: Optional[float] = None
    if price is not None:
        validated_price = validate_price(price)
    elif validated_order_type in {"LIMIT", "STOP_LIMIT"}:
        raise ValidationError(
            f"Price is required for '{validated_order_type}' orders."
        )

    return {
        "symbol": validated_symbol,
        "side": validated_side,
        "order_type": validated_order_type,
        "quantity": validated_quantity,
        "price": validated_price,
    }

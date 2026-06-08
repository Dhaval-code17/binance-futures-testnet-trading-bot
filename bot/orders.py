import logging
from typing import Optional

from bot.client import BinanceFuturesClient
from bot.exceptions import OrderPlacementError, ValidationError
from bot.validators import validate_order_inputs, validate_price, validate_symbol


class OrderManager:
    """
    High-level order management layer for Binance Futures trading.

    Acts as a façade over BinanceFuturesClient, enforcing input validation
    before any order reaches the exchange. All operations are logged and
    failures surface as typed custom exceptions.

    Attributes:
        client (BinanceFuturesClient): The authenticated Futures API client.
        logger (logging.Logger):       Named logger for the trading bot.
    """

    def __init__(self, client: BinanceFuturesClient) -> None:
        """
        Initialises the OrderManager with an existing BinanceFuturesClient.

        Args:
            client (BinanceFuturesClient): A fully initialised Futures client.
        """
        self.client: BinanceFuturesClient = client
        self.logger: logging.Logger = logging.getLogger("trading_bot")
        self.logger.info("OrderManager initialised.")

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
    ) -> dict:
        """
        Validates inputs and places a MARKET order on Binance Futures Testnet.

        A MARKET order is executed immediately at the best available price.
        No price parameter is required.

        Args:
            symbol   (str):   Trading pair, e.g. ``"BTCUSDT"``.
            side     (str):   ``"BUY"`` or ``"SELL"``.
            quantity (float): Number of contracts — must be > 0.

        Returns:
            dict: Raw order response from Binance.

        Raises:
            ValidationError:    If any input fails validation.
            OrderPlacementError: If the exchange rejects the order.
        """
        self.logger.info(
            "OrderManager → MARKET order requested: symbol=%s side=%s quantity=%s",
            symbol, side, quantity,
        )

        params = validate_order_inputs(
            symbol=symbol,
            side=side,
            order_type="MARKET",
            quantity=quantity,
            price=None,
        )

        self.logger.info(
            "Validation passed. Forwarding MARKET order to client: %s", params
        )

        response = self.client.place_market_order(
            symbol=params["symbol"],
            side=params["side"],
            quantity=params["quantity"],
        )

        self.logger.info(
            "MARKET order confirmed: orderId=%s status=%s",
            response.get("orderId"),
            response.get("status"),
        )
        return response

    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
        time_in_force: str = "GTC",
    ) -> dict:
        """
        Validates inputs and places a LIMIT order on Binance Futures Testnet.

        A LIMIT order is placed in the order book and executed when the market
        reaches the specified price.

        Args:
            symbol        (str):   Trading pair, e.g. ``"BTCUSDT"``.
            side          (str):   ``"BUY"`` or ``"SELL"``.
            quantity      (float): Number of contracts — must be > 0.
            price         (float): Limit price — must be > 0.
            time_in_force (str):   ``"GTC"`` (default), ``"IOC"``, or ``"FOK"``.

        Returns:
            dict: Raw order response from Binance.

        Raises:
            ValidationError:    If any input fails validation.
            OrderPlacementError: If the exchange rejects the order.
        """
        self.logger.info(
            "OrderManager → LIMIT order requested: symbol=%s side=%s quantity=%s price=%s tif=%s",
            symbol, side, quantity, price, time_in_force,
        )

        params = validate_order_inputs(
            symbol=symbol,
            side=side,
            order_type="LIMIT",
            quantity=quantity,
            price=price,
        )

        self.logger.info(
            "Validation passed. Forwarding LIMIT order to client: %s", params
        )

        response = self.client.place_limit_order(
            symbol=params["symbol"],
            side=params["side"],
            quantity=params["quantity"],
            price=params["price"],
            time_in_force=time_in_force,
        )

        self.logger.info(
            "LIMIT order confirmed: orderId=%s status=%s",
            response.get("orderId"),
            response.get("status"),
        )
        return response

    def place_stop_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
        stop_price: float,
        time_in_force: str = "GTC",
    ) -> dict:
        """
        Validates inputs and places a STOP_LIMIT order on Binance Futures Testnet.

        A STOP_LIMIT order is triggered when the market hits ``stop_price``,
        at which point a LIMIT order at ``price`` is placed in the book.

        Args:
            symbol        (str):   Trading pair, e.g. ``"BTCUSDT"``.
            side          (str):   ``"BUY"`` or ``"SELL"``.
            quantity      (float): Number of contracts — must be > 0.
            price         (float): Limit price after trigger — must be > 0.
            stop_price    (float): Trigger price — must be > 0.
            time_in_force (str):   ``"GTC"`` (default), ``"IOC"``, or ``"FOK"``.

        Returns:
            dict: Raw order response from Binance.

        Raises:
            ValidationError:    If any input fails validation.
            OrderPlacementError: If the exchange rejects the order.
        """
        self.logger.info(
            "OrderManager → STOP_LIMIT order requested: "
            "symbol=%s side=%s quantity=%s price=%s stop_price=%s tif=%s",
            symbol, side, quantity, price, stop_price, time_in_force,
        )

        # Validate core order fields
        params = validate_order_inputs(
            symbol=symbol,
            side=side,
            order_type="STOP_LIMIT",
            quantity=quantity,
            price=price,
        )

        # Validate stop price independently
        validated_stop_price: float = validate_price(stop_price)

        self.logger.info(
            "Validation passed. Forwarding STOP_LIMIT order to client. "
            "params=%s stopPrice=%s", params, validated_stop_price,
        )

        response = self.client.place_stop_limit_order(
            symbol=params["symbol"],
            side=params["side"],
            quantity=params["quantity"],
            price=params["price"],
            stop_price=validated_stop_price,
            time_in_force=time_in_force,
        )

        self.logger.info(
            "STOP_LIMIT order confirmed: orderId=%s status=%s",
            response.get("orderId"),
            response.get("status"),
        )
        return response

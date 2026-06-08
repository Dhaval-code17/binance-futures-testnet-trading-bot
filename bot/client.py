import logging
from typing import Optional

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.config import BinanceConfig, load_config
from bot.exceptions import BinanceAPIError, OrderPlacementError

# Binance Futures Testnet base URLs
FUTURES_TESTNET_BASE_URL = "https://testnet.binancefuture.com"
FUTURES_TESTNET_WS_URL = "wss://stream.binancefuture.com"


class BinanceFuturesClient:
    """
    Production-grade wrapper for the Binance Futures Testnet API.

    Handles client initialization, credential loading, and exposes
    high-level methods for account queries and order management.
    All requests and responses are logged. Failures raise custom exceptions.

    Attributes:
        config (BinanceConfig): Loaded API credentials.
        logger (logging.Logger): Logger instance for the trading bot.
        client (Client): Underlying python-binance Client configured for testnet.
    """

    def __init__(self) -> None:
        """
        Initializes the BinanceFuturesClient.

        Loads credentials via load_config(), sets up the python-binance
        Client pointed at the Futures Testnet, and acquires a named logger.

        Raises:
            ConfigurationError: If required environment variables are missing.
        """
        self.logger: logging.Logger = logging.getLogger("trading_bot")
        self.config: BinanceConfig = load_config()

        self.client: Client = Client(
            api_key=self.config.api_key,
            api_secret=self.config.secret_key,
            testnet=True,
        )
        # Override base URLs to point at the Futures Testnet
        self.client.FUTURES_URL = FUTURES_TESTNET_BASE_URL + "/fapi"
        self.client.FUTURES_TESTNET_URL = FUTURES_TESTNET_BASE_URL + "/fapi"

        self.logger.info("BinanceFuturesClient initialised — connected to Futures Testnet.")

    # ------------------------------------------------------------------
    # Connection
    # ------------------------------------------------------------------

    def test_connection(self) -> bool:
        """
        Pings the Binance Futures Testnet to verify connectivity.

        Returns:
            bool: True if the ping succeeds, False otherwise.
        """
        self.logger.info("Testing connection to Binance Futures Testnet…")
        try:
            response = self.client.futures_ping()
            self.logger.info("Ping successful. Response: %s", response)
            return True
        except (BinanceAPIException, BinanceRequestException) as exc:
            self.logger.error("Ping failed: %s", exc)
            return False

    # ------------------------------------------------------------------
    # Account
    # ------------------------------------------------------------------

    def get_account_info(self) -> dict:
        """
        Retrieves Futures account information from the Testnet.

        Returns:
            dict: Account information payload returned by Binance.

        Raises:
            BinanceAPIError: If the API request fails.
        """
        self.logger.info("Requesting Futures account information…")
        try:
            response = self.client.futures_account()
            self.logger.info(
                "Account info retrieved. totalWalletBalance=%s USDT",
                response.get("totalWalletBalance"),
            )
            return response
        except (BinanceAPIException, BinanceRequestException) as exc:
            self.logger.error("Failed to retrieve account info: %s", exc)
            raise BinanceAPIError(
                message=f"Failed to retrieve account info: {exc}",
                status_code=getattr(exc, "status_code", None),
            ) from exc

    # ------------------------------------------------------------------
    # Orders
    # ------------------------------------------------------------------

    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
    ) -> dict:
        """
        Places a MARKET order on Binance Futures Testnet.

        Args:
            symbol   (str):   Trading pair, e.g. ``"BTCUSDT"``.
            side     (str):   ``"BUY"`` or ``"SELL"``.
            quantity (float): Contract quantity to trade.

        Returns:
            dict: Order response payload returned by Binance.

        Raises:
            OrderPlacementError: If the order cannot be placed.
        """
        self.logger.info(
            "Placing MARKET order — symbol=%s side=%s quantity=%s",
            symbol, side, quantity,
        )
        try:
            response = self.client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type="MARKET",
                quantity=quantity,
            )
            self.logger.info(
                "MARKET order placed successfully. orderId=%s status=%s",
                response.get("orderId"),
                response.get("status"),
            )
            return response
        except (BinanceAPIException, BinanceRequestException) as exc:
            self.logger.error(
                "MARKET order failed — symbol=%s side=%s quantity=%s error=%s",
                symbol, side, quantity, exc,
            )
            raise OrderPlacementError(
                f"Failed to place MARKET order for {symbol}: {exc}"
            ) from exc

    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
        time_in_force: str = "GTC",
    ) -> dict:
        """
        Places a LIMIT order on Binance Futures Testnet.

        Args:
            symbol        (str):   Trading pair, e.g. ``"BTCUSDT"``.
            side          (str):   ``"BUY"`` or ``"SELL"``.
            quantity      (float): Contract quantity to trade.
            price         (float): Limit price for the order.
            time_in_force (str):   Time-in-force policy (default: ``"GTC"``).

        Returns:
            dict: Order response payload returned by Binance.

        Raises:
            OrderPlacementError: If the order cannot be placed.
        """
        self.logger.info(
            "Placing LIMIT order — symbol=%s side=%s quantity=%s price=%s tif=%s",
            symbol, side, quantity, price, time_in_force,
        )
        try:
            response = self.client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type="LIMIT",
                quantity=str(quantity),
                price=str(price),
                timeInForce=time_in_force,
            )
            self.logger.info(
                "LIMIT order placed successfully. orderId=%s status=%s",
                response.get("orderId"),
                response.get("status"),
            )
            return response
        except (BinanceAPIException, BinanceRequestException) as exc:
            self.logger.error(
                "LIMIT order failed — symbol=%s side=%s quantity=%s price=%s error=%s",
                symbol, side, quantity, price, exc,
            )
            raise OrderPlacementError(
                f"Failed to place LIMIT order for {symbol} at {price}: {exc}"
            ) from exc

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
        Places a STOP / STOP_LIMIT order on Binance Futures Testnet.

        The order sits dormant until the market touches ``stop_price``, at
        which point a LIMIT order at ``price`` is submitted to the book.

        Args:
            symbol        (str):   Trading pair, e.g. ``"BTCUSDT"``.
            side          (str):   ``"BUY"`` or ``"SELL"``.
            quantity      (float): Number of contracts to trade.
            price         (float): Limit price activated after the stop trigger.
            stop_price    (float): Trigger price that activates the order.
            time_in_force (str):   Time-in-force policy (default: ``"GTC"``).

        Returns:
            dict: Order response payload returned by Binance.

        Raises:
            OrderPlacementError: If the order cannot be placed.
        """
        self.logger.info(
            "Placing STOP_LIMIT order — symbol=%s side=%s quantity=%s "
            "price=%s stopPrice=%s tif=%s",
            symbol, side, quantity, price, stop_price, time_in_force,
        )
        try:
            response = self.client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type="STOP",
                quantity=str(quantity),
                price=str(price),
                stopPrice=str(stop_price),
                timeInForce=time_in_force,
            )
            self.logger.info(
                "STOP_LIMIT order placed successfully. orderId=%s status=%s",
                response.get("orderId"),
                response.get("status"),
            )
            return response
        except (BinanceAPIException, BinanceRequestException) as exc:
            self.logger.error(
                "STOP_LIMIT order failed — symbol=%s side=%s quantity=%s "
                "price=%s stopPrice=%s error=%s",
                symbol, side, quantity, price, stop_price, exc,
            )
            raise OrderPlacementError(
                f"Failed to place STOP_LIMIT order for {symbol} "
                f"at price={price} stopPrice={stop_price}: {exc}"
            ) from exc

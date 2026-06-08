class ConfigurationError(Exception):
    """Exception raised for missing or invalid configuration settings."""
    pass

class ValidationError(Exception):
    """Exception raised when input data or parameters fail validation checks."""
    pass

class BinanceAPIError(Exception):
    """
    Exception raised when the Binance API returns an error response.
    
    Attributes:
        message (str): The error message returned by the API.
        status_code (int, optional): The HTTP or API status code.
    """
    def __init__(self, message: str, status_code: int = None):
        super().__init__(message)
        self.message = message
        self.status_code = status_code

class OrderPlacementError(Exception):
    """Exception raised when an order cannot be placed on the exchange."""
    pass

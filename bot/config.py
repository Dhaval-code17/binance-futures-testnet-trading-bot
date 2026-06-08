import os
from dataclasses import dataclass
from typing import Optional
from dotenv import load_dotenv
from bot.exceptions import ConfigurationError

@dataclass(frozen=True)
class BinanceConfig:
    """
    Configuration dataclass for Binance API credentials.
    
    Attributes:
        api_key: The Binance API key.
        secret_key: The Binance API secret key.
    """
    api_key: str
    secret_key: str

def load_config() -> BinanceConfig:
    """
    Loads configuration from environment variables and returns a BinanceConfig instance.
    
    Loads environment variables from a .env file using python-dotenv.
    Validates the presence of required Binance API credentials.
    
    Returns:
        BinanceConfig: An instance containing the validated configuration.
        
    Raises:
        ConfigurationError: If any required environment variable is missing.
    """
    load_dotenv()
    
    api_key: Optional[str] = os.getenv("BINANCE_API_KEY")
    secret_key: Optional[str] = os.getenv("BINANCE_SECRET_KEY")
    
    missing_vars = []
    if not api_key:
        missing_vars.append("BINANCE_API_KEY")
    if not secret_key:
        missing_vars.append("BINANCE_SECRET_KEY")
        
    if missing_vars:
        raise ConfigurationError(
            f"Missing required environment variables: {', '.join(missing_vars)}"
        )
        
    return BinanceConfig(
        api_key=api_key,
        secret_key=secret_key
    )

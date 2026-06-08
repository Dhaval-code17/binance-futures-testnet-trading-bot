import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

def setup_logging(log_level: int = logging.INFO) -> logging.Logger:
    """
    Configures professional logging for the trading bot.
    
    Creates a 'logs' directory if it doesn't exist.
    Sets up a RotatingFileHandler to write logs to 'logs/trading_bot.log',
    keeping up to 5 backups (rotating at 5 MB each).
    Also enables console logging.
    
    Args:
        log_level (int): The base logging level (default: logging.INFO).
        
    Returns:
        logging.Logger: The configured root logger.
    """
    # Auto-create logs directory
    logs_dir = Path("logs")
    logs_dir.mkdir(parents=True, exist_ok=True)
    
    log_file = logs_dir / "trading_bot.log"
    
    # Define log format: timestamp - log level - module - message
    log_format = "%(asctime)s - %(levelname)-8s - %(module)s - %(message)s"
    date_format = "%Y-%m-%d %H:%M:%S"
    formatter = logging.Formatter(fmt=log_format, datefmt=date_format)
    
    # Configure the root logger
    logger = logging.getLogger("trading_bot")
    logger.setLevel(log_level)
    
    # Clear existing handlers to prevent duplicate logs if called multiple times
    logger.handlers.clear()
    
    # Setup RotatingFileHandler (5 MB max size per file, keep 5 backups)
    file_handler = RotatingFileHandler(
        filename=log_file,
        maxBytes=5 * 1024 * 1024,
        backupCount=5,
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)
    file_handler.setLevel(log_level)
    
    # Setup Console Handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler.setLevel(log_level)
    
    # Add handlers to the logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    logger.propagate = False
    
    return logger

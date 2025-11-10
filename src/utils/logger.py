"""
Logging Utility
"""

import logging
import sys
from pathlib import Path
from typing import Dict, Any

from loguru import logger


def setup_logger(config: Dict[str, Any]) -> logging.Logger:
    """
    Setup logger with configuration.

    Args:
        config: Logging configuration

    Returns:
        Configured logger
    """
    log_level = config.get("level", "INFO")
    log_file = config.get("file", "data/logs/mixar.log")
    log_format = config.get(
        "format",
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )

    # Create log directory if it doesn't exist
    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    # Configure loguru
    logger.remove()
    logger.add(
        sys.stdout,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>",
        level=log_level,
    )
    logger.add(
        log_file,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function} - {message}",
        level=log_level,
        rotation="10 MB",
        retention="5 days",
    )

    return logger


def get_logger(name: str) -> logging.Logger:
    """
    Get logger instance.

    Args:
        name: Logger name

    Returns:
        Logger instance
    """
    return logger.bind(name=name)


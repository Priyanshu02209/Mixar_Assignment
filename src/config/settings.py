"""
Configuration Management
"""

import os
from pathlib import Path
from typing import Any, Dict

import yaml
from dotenv import load_dotenv


def load_config(config_path: str = "config.yaml") -> Dict[str, Any]:
    """
    Load configuration from YAML file and environment variables.

    Args:
        config_path: Path to configuration YAML file

    Returns:
        Dictionary containing configuration
    """
    # Load environment variables
    load_dotenv()

    # Load YAML configuration
    config_file = Path(config_path)
    if not config_file.exists():
        raise FileNotFoundError(f"Configuration file not found: {config_path}")

    with open(config_file, "r") as f:
        config = yaml.safe_load(f) or {}

    # Override with environment variables
    config = _override_with_env(config)

    return config


def _override_with_env(config: Dict[str, Any]) -> Dict[str, Any]:
    """
    Override configuration values with environment variables.

    Args:
        config: Configuration dictionary

    Returns:
        Updated configuration dictionary
    """
    # Override API settings
    if os.getenv("API_HOST"):
        config.setdefault("api", {})["host"] = os.getenv("API_HOST")
    if os.getenv("API_PORT"):
        config.setdefault("api", {})["port"] = int(os.getenv("API_PORT"))

    # Override database settings
    if os.getenv("DATABASE_URL"):
        config.setdefault("database", {})["url"] = os.getenv("DATABASE_URL")
    if os.getenv("DATABASE_ENABLED"):
        config.setdefault("database", {})["enabled"] = (
            os.getenv("DATABASE_ENABLED").lower() == "true"
        )

    # Override logging settings
    if os.getenv("LOG_LEVEL"):
        config.setdefault("logging", {})["level"] = os.getenv("LOG_LEVEL")
    if os.getenv("LOG_FILE"):
        config.setdefault("logging", {})["file"] = os.getenv("LOG_FILE")

    # Override processing settings
    if os.getenv("BATCH_SIZE"):
        config.setdefault("processing", {})["batch_size"] = int(
            os.getenv("BATCH_SIZE")
        )
    if os.getenv("MAX_WORKERS"):
        config.setdefault("processing", {})["max_workers"] = int(
            os.getenv("MAX_WORKERS")
        )

    return config


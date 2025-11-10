"""
Data Validation Module
"""

from typing import Any, Dict, List, Optional

import pandas as pd

from src.utils.logger import get_logger


class ValidationResult:
    """Result of data validation."""

    def __init__(
        self,
        is_valid: bool = True,
        errors: Optional[List[str]] = None,
    ):
        self.is_valid = is_valid
        self.errors = errors or []


class DataValidator:
    """Data validation class."""

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize DataValidator.

        Args:
            config: Validation configuration
        """
        self.config = config
        self.logger = get_logger(__name__)
        self.strict_mode = config.get("strict_mode", True)
        self.skip_invalid = config.get("skip_invalid", False)
        self.log_errors = config.get("log_errors", True)

    def validate(self, data: pd.DataFrame) -> ValidationResult:
        """
        Validate data.

        Args:
            data: DataFrame to validate

        Returns:
            ValidationResult object
        """
        errors = []

        # Check if data is empty
        if data.empty:
            errors.append("Data is empty")
            return ValidationResult(is_valid=False, errors=errors)

        # Check for missing values
        missing_values = data.isnull().sum()
        if missing_values.any():
            for col, count in missing_values.items():
                if count > 0:
                    error_msg = f"Column '{col}' has {count} missing values"
                    errors.append(error_msg)
                    if self.log_errors:
                        self.logger.warning(error_msg)

        # Check data types
        for col in data.columns:
            if data[col].dtype == "object":
                # Check for potential type issues
                pass

        is_valid = len(errors) == 0 or not self.strict_mode

        return ValidationResult(is_valid=is_valid, errors=errors)


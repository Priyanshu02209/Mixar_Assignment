"""
Tests for Data Validator
"""

import pytest
import pandas as pd

from src.data.validator import DataValidator, ValidationResult


@pytest.fixture
def sample_config():
    """Sample validation configuration."""
    return {
        "strict_mode": True,
        "skip_invalid": False,
        "log_errors": True,
    }


@pytest.fixture
def valid_data():
    """Valid sample data."""
    return pd.DataFrame(
        {
            "id": [1, 2, 3],
            "name": ["Alice", "Bob", "Charlie"],
            "age": [25, 30, 35],
        }
    )


@pytest.fixture
def invalid_data():
    """Invalid sample data with missing values."""
    return pd.DataFrame(
        {
            "id": [1, 2, None],
            "name": ["Alice", None, "Charlie"],
            "age": [25, 30, None],
        }
    )


def test_validator_initialization(sample_config):
    """Test validator initialization."""
    validator = DataValidator(sample_config)
    assert validator is not None
    assert validator.strict_mode == True


def test_validate_valid_data(valid_data, sample_config):
    """Test validation with valid data."""
    validator = DataValidator(sample_config)
    result = validator.validate(valid_data)
    assert result.is_valid == True
    assert len(result.errors) == 0


def test_validate_invalid_data(invalid_data, sample_config):
    """Test validation with invalid data."""
    validator = DataValidator(sample_config)
    result = validator.validate(invalid_data)
    assert result.is_valid == False
    assert len(result.errors) > 0


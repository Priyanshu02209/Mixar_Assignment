"""
Tests for Data Processor
"""

import pytest
from pathlib import Path
import pandas as pd

from src.data.processor import DataProcessor, ProcessingResult


@pytest.fixture
def sample_config():
    """Sample configuration for testing."""
    return {
        "data": {
            "input_dir": "data/input",
            "output_dir": "data/output",
            "supported_formats": ["csv", "json"],
        },
        "validation": {
            "strict_mode": False,
            "skip_invalid": False,
            "log_errors": True,
        },
        "processing": {
            "batch_size": 1000,
            "max_workers": 2,
        },
    }


@pytest.fixture
def sample_data():
    """Sample data for testing."""
    return pd.DataFrame(
        {
            "id": [1, 2, 3],
            "name": ["Alice", "Bob", "Charlie"],
            "age": [25, 30, 35],
        }
    )


def test_processor_initialization(sample_config):
    """Test processor initialization."""
    processor = DataProcessor(sample_config)
    assert processor is not None
    assert processor.config == sample_config


def test_processing_result():
    """Test ProcessingResult creation."""
    result = ProcessingResult(
        records_processed=100,
        records_failed=5,
        errors=["Error 1", "Error 2"],
    )
    assert result.records_processed == 100
    assert result.records_failed == 5
    assert len(result.errors) == 2


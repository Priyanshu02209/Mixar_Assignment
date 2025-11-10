"""
Data Processing Module
"""

import json
from pathlib import Path
from typing import Any, Dict, List, Optional

import pandas as pd

from src.data.transformer import DataTransformer
from src.data.validator import DataValidator
from src.utils.logger import get_logger


class ProcessingResult:
    """Result of data processing operation."""

    def __init__(
        self,
        records_processed: int = 0,
        records_failed: int = 0,
        errors: Optional[List[str]] = None,
    ):
        self.records_processed = records_processed
        self.records_failed = records_failed
        self.errors = errors or []


class DataProcessor:
    """Main data processing class."""

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize DataProcessor.

        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.logger = get_logger(__name__)
        self.validator = DataValidator(config.get("validation", {}))
        self.transformer = DataTransformer(config.get("processing", {}))

    def process_file(
        self, input_path: Path, output_path: Path
    ) -> ProcessingResult:
        """
        Process a single data file.

        Args:
            input_path: Path to input file
            output_path: Path to output directory

        Returns:
            ProcessingResult object
        """
        self.logger.info(f"Processing file: {input_path}")

        # Read data based on file extension
        data = self._read_file(input_path)

        # Validate data
        validation_result = self.validator.validate(data)
        if not validation_result.is_valid:
            self.logger.warning(
                f"Validation failed: {validation_result.errors}"
            )

        # Transform data
        transformed_data = self.transformer.transform(data)

        # Write output
        output_file = output_path / f"{input_path.stem}_processed{input_path.suffix}"
        self._write_file(transformed_data, output_file)

        return ProcessingResult(
            records_processed=len(transformed_data),
            records_failed=len(validation_result.errors),
            errors=validation_result.errors,
        )

    def process_directory(
        self, input_dir: Path, output_dir: Path
    ) -> ProcessingResult:
        """
        Process all files in a directory.

        Args:
            input_dir: Path to input directory
            output_dir: Path to output directory

        Returns:
            ProcessingResult object
        """
        self.logger.info(f"Processing directory: {input_dir}")

        # Create output directory if it doesn't exist
        output_dir.mkdir(parents=True, exist_ok=True)

        total_processed = 0
        total_failed = 0
        all_errors = []

        # Process each file
        supported_formats = self.config.get("data", {}).get(
            "supported_formats", ["csv", "json"]
        )

        for file_path in input_dir.iterdir():
            if file_path.is_file() and file_path.suffix[1:] in supported_formats:
                try:
                    result = self.process_file(file_path, output_dir)
                    total_processed += result.records_processed
                    total_failed += result.records_failed
                    all_errors.extend(result.errors)
                except Exception as e:
                    self.logger.error(f"Error processing {file_path}: {e}")
                    total_failed += 1
                    all_errors.append(str(e))

        return ProcessingResult(
            records_processed=total_processed,
            records_failed=total_failed,
            errors=all_errors,
        )

    def _read_file(self, file_path: Path) -> pd.DataFrame:
        """
        Read data from file based on extension.

        Args:
            file_path: Path to input file

        Returns:
            DataFrame containing the data
        """
        extension = file_path.suffix.lower()

        if extension == ".csv":
            return pd.read_csv(file_path)
        elif extension == ".json":
            return pd.read_json(file_path)
        elif extension == ".xlsx":
            return pd.read_excel(file_path)
        else:
            raise ValueError(f"Unsupported file format: {extension}")

    def _write_file(self, data: pd.DataFrame, output_path: Path):
        """
        Write data to file based on extension.

        Args:
            data: DataFrame to write
            output_path: Path to output file
        """
        output_path.parent.mkdir(parents=True, exist_ok=True)

        extension = output_path.suffix.lower()

        if extension == ".csv":
            data.to_csv(output_path, index=False)
        elif extension == ".json":
            data.to_json(output_path, orient="records", indent=2)
        elif extension == ".xlsx":
            data.to_excel(output_path, index=False)
        else:
            raise ValueError(f"Unsupported file format: {extension}")

        self.logger.info(f"Output written to: {output_path}")


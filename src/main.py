"""
MIXAR Main Application Entry Point
"""

import argparse
import sys
from pathlib import Path

from src.config.settings import load_config
from src.data.processor import DataProcessor
from src.utils.logger import setup_logger


def main():
    """Main application entry point."""
    parser = argparse.ArgumentParser(description="MIXAR Data Processing Application")
    parser.add_argument(
        "--config",
        type=str,
        default="config.yaml",
        help="Path to configuration file",
    )
    parser.add_argument(
        "--input",
        type=str,
        help="Input data directory or file",
    )
    parser.add_argument(
        "--output",
        type=str,
        help="Output data directory",
    )
    parser.add_argument(
        "--dev",
        action="store_true",
        help="Run in development mode",
    )

    args = parser.parse_args()

    # Load configuration
    try:
        config = load_config(args.config)
    except Exception as e:
        print(f"Error loading configuration: {e}")
        sys.exit(1)

    # Setup logger
    logger = setup_logger(config.get("logging", {}))

    # Override config with command-line arguments
    if args.input:
        config["data"]["input_dir"] = args.input
    if args.output:
        config["data"]["output_dir"] = args.output
    if args.dev:
        config["app"]["debug"] = True
        config["logging"]["level"] = "DEBUG"

    logger.info("Starting MIXAR Data Processing Application")
    logger.info(f"Configuration loaded from: {args.config}")

    try:
        # Initialize processor
        processor = DataProcessor(config)

        # Process data
        input_path = Path(config["data"]["input_dir"])
        output_path = Path(config["data"]["output_dir"])

        if input_path.is_file():
            # Process single file
            result = processor.process_file(input_path, output_path)
        elif input_path.is_dir():
            # Process directory
            result = processor.process_directory(input_path, output_path)
        else:
            logger.error(f"Input path does not exist: {input_path}")
            sys.exit(1)

        logger.info(f"Processing completed successfully")
        logger.info(f"Records processed: {result.records_processed}")
        logger.info(f"Records failed: {result.records_failed}")
        logger.info(f"Output written to: {output_path}")

    except Exception as e:
        logger.error(f"Error during processing: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()


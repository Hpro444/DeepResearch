"""
Logger Configuration Module

This module provides a helper function to configure a logger with file rotation
and optional console output. The logger is set up to handle Unicode characters
by using UTF-8 encoding for log files.

Functions:
    configure_logger(name: str) -> logging.Logger
        Configure and return a logger instance with file and console handlers.
"""
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
from project.config import Configuration


def configure_logger(name: str) -> logging.Logger:
    """Configure a logger that writes to file and optionally to console, safely for multiple instances."""
    config = Configuration()
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:  # only add handlers once
        # Ensure log directory exists
        log_dir = Path(config.log_dir)
        log_dir.mkdir(parents=True, exist_ok=True)
        log_file = log_dir / f"{name}.log"

        # File handler with rotation
        file_handler = RotatingFileHandler(log_file, maxBytes=5_000_000, backupCount=5, encoding='utf-8')
        file_formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)

        # Optional console output
        if getattr(config, "print_logs", True):
            console_handler = logging.StreamHandler()
            console_handler.setFormatter(file_formatter)
            logger.addHandler(console_handler)

    return logger

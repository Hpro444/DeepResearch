"""
Configuration package interface.

This module exposes the `Configuration` singleton for convenient imports,
allowing other modules to access application configuration via:

    from config import Configuration

rather than importing the implementation module directly.
"""

from .configuration import Configuration

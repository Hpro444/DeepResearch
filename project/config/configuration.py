"""
Configuration module.

This module defines the `Configuration` singleton class responsible for:
- Loading non-sensitive configuration values from `config.ini`
- Providing default values when configuration entries are missing
- Persisting configuration back to `config.ini`

Design decisions:
- The class is implemented as a singleton so the configuration is shared
  consistently across the entire application
"""

import configparser
import os


class Configuration:
    """
    Singleton configuration manager for the application.

    This class loads configuration from:
    1. Hardcoded defaults
    2. `config.ini` (non-sensitive values)

    The first instantiation initializes the configuration; subsequent
    instantiations return the same instance.
    """

    _instance = None

    def __new__(cls):
        """
        Create or return the singleton instance.

        Returns:
            Configuration: The singleton configuration instance.
        """
        if cls._instance is None:
            cls._instance = super(Configuration, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        """
        Initialize configuration values and load configuration files.

        Initialization runs only once due to the singleton pattern.
        """
        if self._initialized:
            return

        self._initialized = True

        # Resolve base directory (project root)
        self.root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        self.filepath = os.path.join(self.root, "config.ini")
        self.log_dir = os.path.join(self.root, "logs")
        self.config_parser = configparser.ConfigParser()

        self.local_tool_dir = os.path.join(self.root, "project", "tools", "implementation")

        # Ollama
        self.ollama_base_url = "http://192.168.1.32:11434"
        self.ollama_model = "qwen3:8b"

        # Logs
        self.print_logs = True
        # Load from config.ini or create it
        self.load()

    def load(self):
        """
        Load configuration values from `config.ini`.

        Values found in the file override defaults. Missing values
        retain their default settings. If the file does not exist,
        it is created with current defaults.
        """
        if os.path.exists(self.filepath):
            self.config_parser.read(self.filepath)

            # Ollama
            if self.config_parser.has_section('Ollama'):
                self.ollama_base_url = self.config_parser.get('Ollama', 'base_url', fallback=self.ollama_base_url)
                self.ollama_model = self.config_parser.get('Ollama', 'model', fallback=self.ollama_model)

            if self.config_parser.has_section('Logs'):
                self.print_logs = bool(self.config_parser.getboolean('Logs', 'print_logs', fallback=self.print_logs))

        else:
            self.save()

    def save(self):
        """
        Persist current configuration values to `config.ini`.

        Sensitive values such as tokens are intentionally excluded
        and must be provided via the `.env` file.
        """
        self.config_parser['Ollama'] = {
            'base_url': self.ollama_base_url,
            'model': self.ollama_model,
        }
        self.config_parser['Logs'] = {
            'print_logs': str(self.print_logs),
        }

        with open(self.filepath, 'w', encoding='utf-8') as configfile:
            self.config_parser.write(configfile)

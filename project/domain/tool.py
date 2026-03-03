"""
Tool Module

This module defines the `Tool` dataclass. It stores the tool's type,
the associated function metadata, keywords for categorization, whether
the tool is intended for user-side invocation, and the models that are
allowed to use it.
"""

from dataclasses import dataclass
from project.domain.function import Function


@dataclass
class Tool:
    """
        Represents a tool that can be invoked by the agent.

        Attributes:
            type (str): The type of the tool (e.g., "function", "service").
            function (Function): Metadata of the associated function, including
                                 name, description, and parameters.
        """
    type: str
    function: Function

    def __call__(self, *args, **kwargs):
        if self.function.fun is None:
            raise ValueError(f"The tool '{self.function.name}' has no callable assigned.")
        # Just forward args and kwargs as-is
        return self.function.fun(*args, **kwargs)

    def to_dict(self):
        """
        Serialize the Tool to a dictionary, excluding the callable.

        Returns:
            dict: Dictionary representation of the tool.
        """
        func_dict = {
            "name": self.function.name,
            "description": self.function.description,
            "parameters": self.function.parameters
        }

        return {
            "type": self.type,
            "function": func_dict
        }

"""
Function DTO Module

This module defines the `Function` dataclass for a function. It stores the function's
name, description, and its input parameters in a structured format.
"""

from dataclasses import dataclass
from typing import Dict, Optional, Callable


@dataclass
class Function:
    """
    Represents a function with a name, description, and input parameters.

    Attributes:
        name (str): The function's name.
        description (str): A brief description of the function.
        parameters (Dict): Input parameters with their expected types or schema.
        fun (Optional[Callable]): Optional Python callable for execution.
    """
    name: str
    description: str
    parameters: Dict
    fun: Optional[Callable] = None

"""
Tool Decorator Module

This module provides a `@tool` decorator to wrap Python functions as `Tool` objects
that can be invoked by an agent framework. It automatically:

- Uses the function's docstring as the tool's description.
- Inspects the function's parameters and type annotations for structured metadata.
- Stores the original function callable for execution.

Example usage:

    @tool
    def search_wikipedia(query: str, limit: int = 8):
        \"\"\"Search Wikipedia and return results.\"\"\"
        ...

    # `search_wikipedia` is now a Tool instance
    results = search_wikipedia.function.fun("Python programming")
"""

import inspect
from typing import Callable
from project.domain import Function, Tool


def tool(func: Callable) -> Tool:
    """
    Decorator to wrap a Python function as a Tool object.
    Automatically uses the function's docstring as description and
    inspects its parameters for the parameters dictionary.
    """

    def _extract_parameters(func) -> dict:
        """
        Extract the parameters of a function as a dictionary mapping
        parameter names to their type annotations.
        """
        sig = inspect.signature(func)
        params = {}
        for k, v in sig.parameters.items():
            if v.annotation != inspect.Parameter.empty:
                if isinstance(v.annotation, type):
                    params[k] = v.annotation.__name__
                else:
                    params[k] = str(v.annotation)
            else:
                params[k] = "Any"
        return params

    func_description = func.__doc__ or ""
    func_parameters = _extract_parameters(func)

    function_metadata = Function(
        name=func.__name__,
        description=func_description,
        parameters=func_parameters,
        fun=func
    )

    return Tool(
        type="function",
        function=function_metadata
    )

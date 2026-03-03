"""
Test Module for the `tool` Decorator

This module contains unit tests for the `@tool` decorator defined in
`project.decorators.tool_decorator`. It verifies that:

- The decorator returns a `Tool` object.
- The `Function` metadata correctly captures the name, description, and parameters.
- The original function callable is preserved and works as expected.
- Parameter type annotations, including complex types, are correctly extracted.
"""
import unittest
from typing import List

from project.decorators.tool_decorator import tool
from project.domain import Tool, Function


class TestToolDecorator(unittest.TestCase):
    """
      Unit tests for the `@tool` decorator.

      Tests cover:
      - Basic usage with type annotations and docstring.
      - Functions without type annotations or docstring.
      - Functions with complex type annotations.
      """

    def test_tool_creation_basic(self):
        """Test that a function with annotations and docstring is correctly wrapped as a Tool."""

        @tool
        def sample_func(a: int, b: str = "default"):
            """This is a sample function."""
            return f"{a}-{b}"

        # Check that the decorated object is a Tool
        self.assertIsInstance(sample_func, Tool)

        # Check that the function metadata is a Function
        self.assertIsInstance(sample_func.function, Function)

        # Check function name
        self.assertEqual(sample_func.function.name, "sample_func")

        # Check description is taken from docstring
        self.assertEqual(sample_func.function.description, "This is a sample function.")

        # Check parameters are correctly extracted
        expected_params = {"a": "int", "b": "str"}
        self.assertEqual(sample_func.function.parameters, expected_params)

        # Check that the original function can still be called
        result = sample_func.function.fun(5, "test")
        self.assertEqual(result, "5-test")

    def test_tool_with_no_annotations_and_no_docstring(self):
        """Test that a function with no annotations and no docstring defaults correctly."""

        @tool
        def func_no_annotations(x, y):
            return x + y

        self.assertIsInstance(func_no_annotations, Tool)
        self.assertEqual(func_no_annotations.function.name, "func_no_annotations")
        self.assertEqual(func_no_annotations.function.description, "")
        self.assertEqual(func_no_annotations.function.parameters, {"x": "Any", "y": "Any"})
        self.assertEqual(func_no_annotations.function.fun(2, 3), 5)

    def test_tool_with_complex_annotation(self):
        """Test that a function with complex type annotations is correctly wrapped."""

        @tool
        def func_complex(a: List[int]):
            """Function with complex annotation."""
            return sum(a)

        self.assertIsInstance(func_complex, Tool)
        self.assertEqual(func_complex.function.parameters, {"a": "typing.List[int]"})
        self.assertEqual(func_complex.function.fun([1, 2, 3]), 6)
        self.assertEqual(func_complex.function.description, "Function with complex annotation.")


if __name__ == "__main__":
    unittest.main()

"""
Module: test_call_retriever

This module contains unit tests for the `call_retriever` tool, which fetches
Wikipedia articles and content snippets based on a user-provided query. The tests
verify that the tool returns valid structured output, including JSON strings
with the expected keys ('title', 'content', 'url').

The tests ensure:
- The tool returns a ToolMessage object with content.
- The content is a list of JSON-encoded strings.
- Each JSON string contains the required fields with the correct types.
"""
import unittest
import json

from project.tools.model_calls import call_retriever


class TestCallRetriever(unittest.TestCase):
    """
       Unit tests for the `call_retriever` tool.

       This test case verifies that `call_retriever`:
       - Returns a ToolMessage object with a 'content' attribute.
       - Produces a list of JSON-encoded strings as content.
       - Each JSON string contains the required keys: 'title', 'content', and 'url'.
       - Each field has the correct data type (strings).

       The tests focus on basic functionality with a standard query and line limit.
       """

    def test_call_retriever_basic(self):
        """Test call_retriever with a basic query and line limit."""
        query = "Python programming language"
        limit = 3  # number of lines to fetch per article

        # Call the tool
        result = call_retriever(query=query, limit=limit)

        # Ensure ToolMessage was returned
        self.assertIsNotNone(result)
        self.assertTrue(hasattr(result, "content"))

        # Ensure content is a list of strings
        self.assertIsInstance(result.content, list)
        self.assertTrue(all(isinstance(item, str) for item in result.content))

        # Optional: check that each string parses into JSON with title/content
        for item in result.content:
            parsed = json.loads(item)
            self.assertIn("title", parsed)
            self.assertIn("content", parsed)
            self.assertIsInstance(parsed["title"], str)
            self.assertIsInstance(parsed["content"], str)
            self.assertIsInstance(parsed["url"], str)


if __name__ == "__main__":
    unittest.main()

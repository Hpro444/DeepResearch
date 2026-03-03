"""
Unit tests for the `search_wikipedia` function.

These tests check the real Wikipedia API responses to ensure the
function works correctly with live data. No mocking is used.
"""

import unittest
from project.tools.wikipedia_tool import search_wikipedia, get_wikipedia_content


class TestSearchWikipedia(unittest.TestCase):
    """Unit tests for the live Wikipedia search tool."""

    def test_basic_search_returns_results(self):
        """Test that a valid query returns a non-empty list of results."""
        results = search_wikipedia.function.fun("Python programming", limit=5)
        self.assertIsInstance(results, list)
        self.assertGreater(len(results), 0)
        for item in results:
            self.assertIsInstance(item, dict)
            self.assertIn("title", item)
            self.assertIn("url", item)
            self.assertIn("snippet", item)

    def test_limit_parameter_respected(self):
        """Test that the limit parameter controls the number of results."""
        results = search_wikipedia.function.fun("Python", limit=3)
        self.assertLessEqual(len(results), 3)

    def test_empty_query_returns_empty_list(self):
        """Test that empty or whitespace queries return an empty list."""
        self.assertEqual(search_wikipedia.function.fun(""), [])
        self.assertEqual(search_wikipedia.function.fun("   "), [])

    def test_urls_are_correctly_formatted(self):
        """Test that URLs contain either the pageid or properly formatted title."""
        results = search_wikipedia.function.fun("OpenAI", limit=2)
        for item in results:
            self.assertTrue(item["url"].startswith("https://en.wikipedia.org/"))

    def test_returns_list_of_dicts(self):
        """Ensure the function always returns a list of dictionaries."""
        results = search_wikipedia.function.fun("Machine Learning")
        self.assertIsInstance(results, list)
        if results:
            for r in results:
                self.assertIsInstance(r, dict)
                self.assertIn("title", r)
                self.assertIn("pageid", r)
                self.assertIn("url", r)
                self.assertIn("snippet", r)

    def test_get_wikipedia_content_lines(self):
        """Test that get_wikipedia_content_lines returns the correct lines."""
        # Use a known Wikipedia page
        url = "https://en.wikipedia.org/?curid=46332325"
        line_limit = 5

        content = get_wikipedia_content(url, line_limit=line_limit)

        # Assert that we got a string
        self.assertIsInstance(content, str)

        # Assert that we got at most 'line_limit' lines
        lines = content.splitlines()
        self.assertLessEqual(len(lines), line_limit)

        # Assert that content is not empty
        self.assertTrue(len(content) > 0)


if __name__ == "__main__":
    unittest.main()

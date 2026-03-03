"""
Test module for the RetrieverAgent class.

This module contains unit tests for the RetrieverAgent, ensuring that
it correctly invokes tools and returns AI messages in the expected format.
"""

import unittest
import json
from project.agents.retriever import RetrieverAgent
from project.domain import AiMessage, BaseMessage
from project.tools import search_wikipedia


class TestRetrieverAgent(unittest.TestCase):
    """
    Unit tests for the RetrieverAgent class.

    Tests the behavior of the agent when invoking tools and ensures
    the output format is consistent with AiMessage specifications.
    """

    def setUp(self):
        """
        Set up a RetrieverAgent instance with a predefined tool list.

        This method runs before each test to initialize the agent.
        """
        # Initialize agent with empty tool list for simplicity
        self.agent = RetrieverAgent(tools=[search_wikipedia])

    def test_invoke_returns_ai_message_with_links_format(self):
        """
        Test that invoking the agent returns an AiMessage containing links.

        This test ensures that:
        - The returned message is an instance of AiMessage.
        - The content is a dictionary containing a 'links' key.
        - Each link in the 'links' list has 'title' and 'url' fields of type str.
        """
        query = "Python"
        result: BaseMessage = self.agent.invoke(query)

        # Ensure result is an AiMessage
        self.assertIsInstance(result, AiMessage, f"Expected AiMessage, got {type(result)}")

        # Parse JSON if content is a string
        content = result.content
        if isinstance(content, str):
            content = json.loads(content)

        # Ensure content is a dict with "links"
        self.assertIsInstance(content, dict, f"Expected content to be dict, got {type(content)}")
        self.assertIn("links", content, "Expected 'links' key in content")
        self.assertIsInstance(content["links"], list, "'links' should be a list")

        # Ensure each link has 'title' and 'url'
        for link in content["links"]:
            self.assertIsInstance(link, dict, f"Each link should be a dict, got {type(link)}")
            self.assertIn("title", link, "Each link should have a 'title'")
            self.assertIn("url", link, "Each link should have a 'url'")
            self.assertIsInstance(link["title"], str, "'title' should be a string")
            self.assertIsInstance(link["url"], str, "'url' should be a string")


if __name__ == "__main__":
    unittest.main()

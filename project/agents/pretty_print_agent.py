"""
Module: pretty_print_agent

This module defines the PrettyPrintAgent, a specialized agent responsible for
rewriting user-provided text to be clearer, more readable, and more polished
while strictly preserving the original meaning and intent.

The agent operates using a fixed system prompt that enforces formatting,
grammar, and stylistic improvements without adding, removing, or altering
semantic content.
"""

from typing import List, Optional

from project.domain import Tool, AgentState, SystemMessage, UserMessage, BaseMessage
from project.agents.base_agent import BaseAgent
from project.prompts import PRETTY_PRINT_PROMPT


class PrettyPrintAgent(BaseAgent):
    """
    Agent responsible for improving the presentation quality of user text.

    The PrettyPrintAgent rewrites input text to enhance clarity, grammar,
    structure, and overall readability while preserving the original meaning.
    It does not introduce new information or commentary and returns only the
    rewritten text.
    """

    def __init__(self, tools: List[Tool], model: Optional[str] = None, host: Optional[str] = None, max_iterations: int = 3):
        """
        Initialize a PrettyPrintAgent instance.

        Args:
            tools (List[Tool]): List of Tool objects the agent can invoke.
            model (Optional[str]): AI model name; defaults to the configured value.
            host (Optional[str]): Ollama host URL; defaults to the configured value.
            max_iterations (int): Maximum number of recursive tool-call iterations
                (default is 3).
        """
        super().__init__(self.__class__.__name__, tools, model, host, max_iterations)

    def invoke(self, query: str) -> BaseMessage:
        """
        Rewrite the provided text in a clearer and more polished form.

        This method initializes a new agent state using the pretty-print system
        prompt and the user-provided text, then runs the agent's reasoning loop
        to produce a refined version of the input.

        Args:
            query (str): The raw user text to be rewritten.

        Returns:
            BaseMessage: The final message produced by the agent containing the
            rewritten text.
        """
        self._iteration_count = 0
        state = AgentState(
            messages=[
                SystemMessage(content=PRETTY_PRINT_PROMPT),
                UserMessage(content=query),
            ]
        )
        next_state = self.run(state)
        return next_state.messages[-1]

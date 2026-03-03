"""
Module: tester_agent

This module defines the TesterAgent, a specialized AI agent used for testing
and validating workflows, prompts, or tool integrations. The agent supports
iterative reasoning with a configurable number of iterations and can invoke
a set of tools during its execution.

Classes:
- TesterAgent: Inherits from BaseAgent and provides a method to send queries
  to the agent, running iterative reasoning with tools and returning the final
  AI or tool response.
"""

from typing import List, Optional
from project.domain import Tool, AgentState, SystemMessage, UserMessage, BaseMessage
from project.agents.base_agent import BaseAgent
from project.prompts import TESTER_SYSTEM_PROMPT


class TesterAgent(BaseAgent):
    """
        An AI agent designed for testing and validating agent prompts and tool workflows.

        The TesterAgent executes iterative reasoning, optionally invoking a set of
        tools, and returns the final AI or tool-generated message. It uses a predefined
        system prompt for consistent testing behavior.

        Attributes:
            tools (List[Tool]): Tools that the agent can invoke during reasoning.
            model (Optional[str]): AI model to use; defaults to configuration.
            host (Optional[str]): Ollama host URL; defaults to configuration.
            max_iterations (int): Maximum number of recursive reasoning iterations.
        """

    def __init__(self, tools: List[Tool], model: Optional[str] = None, host: Optional[str] = None, max_iterations: int = 3):
        """
        Initialize an AnalyzerAgent instance.

        Args:
            tools (List[Tool]): List of Tool objects the agent can invoke.
            model (Optional[str]): AI model name; defaults to configuration value.
            host (Optional[str]): Ollama host URL; defaults to configuration value.
            max_iterations (int): Maximum iterations for recursive tool calls (default is 3).
        """
        super().__init__(self.__class__.__name__, tools, model, host, max_iterations)

    def invoke(self, query: str) -> BaseMessage:
        """
        Public method to send a query to the agent and obtain the final AI or tool response.

        Initializes a new agent state with a system prompt and the user query, then runs
        the agent's iterative reasoning process.

        Args:
            query (str): User query string to process.

        Returns:
            BaseMessage: The final message produced by the agent (AI or tool result).
        """
        self._iteration_count = 0
        state = AgentState(messages=[SystemMessage(content=TESTER_SYSTEM_PROMPT), UserMessage(content=query)])
        next_state = self.run(state)
        return next_state.messages[-1]

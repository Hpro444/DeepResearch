"""
Module: analyzer_agent

This module defines the AnalyzerAgent class, a specialized AI agent for analyzing
user-provided topics and conducting research. The agent can leverage external tools
(such as the RetrieverAgent via the `call_retriever` tool) to fetch information,
summarize content, and provide structured analysis. It supports iterative reasoning
and recursive tool calls with a configurable maximum iteration limit.
"""

from typing import List, Optional

from project.domain import Tool, AgentState, SystemMessage, UserMessage, BaseMessage
from project.agents.base_agent import BaseAgent
from project.prompts.analyzer_prompt import build_analyzer_prompt


class AnalyzerAgent(BaseAgent):
    """
    AnalyzerAgent is an AI agent designed to analyze and research topics provided
    by users. It can fetch relevant content from external sources using tools and
    provide structured analysis, summaries, and insights.

    Attributes:
        tools (List[Tool]): List of Tool objects the agent can invoke.
        model (Optional[str]): AI model name; defaults to configuration value.
        host (Optional[str]): Ollama host URL; defaults to configuration value.
        max_iterations (int): Maximum iterations for recursive tool calls.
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
        state = AgentState(messages=[SystemMessage(content=build_analyzer_prompt(self._ask_user)), UserMessage(content=query)])
        next_state = self.run(state)
        return next_state.messages[-1]

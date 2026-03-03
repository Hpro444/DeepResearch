"""
Module: deep_research_agent.py

This module defines the DeepResearchAgent class, a meta-agent designed to break down
complex user-provided topics into subtopics, perform detailed research on each subtopic,
and return a structured, comprehensive summary. The agent can leverage external tools
(such as `call_analyzer`) to gather in-depth information, including reasoning steps,
observations, and references.

The agent is intended for tasks that require thorough analysis and aggregation of
research data, producing machine-readable output with full context for each subtopic.
"""

from typing import List, Optional

from project.domain import Tool, AgentState, BaseMessage, SystemMessage, UserMessage, AiMessage, ToolMessage
from project.agents.base_agent import BaseAgent
from project.prompts import build_deep_research_prompt


class DeepResearchAgent(BaseAgent):
    """
        DeepResearchAgent is a meta-agent that:
        1. Breaks a complex topic into subtopics.
        2. Performs in-depth research for each subtopic using the `call_analyzer` tool.
        3. Aggregates all findings, reasoning steps, and references.
        4. Returns a structured summary including all retrieved content.

        Attributes:
            tools (List[Tool]): List of Tool objects the agent can invoke.
            model (Optional[str]): AI model name; defaults to configuration value.
            host (Optional[str]): Ollama host URL; defaults to configuration value.
            max_iterations (int): Maximum iterations for recursive tool calls.
        """

    def __init__(self, tools: List[Tool], model: Optional[str] = None, host: Optional[str] = None, max_iterations: int = 3, breadth: int = 2):
        """
        Initialize an AnalyzerAgent instance.

        Args:
            tools (List[Tool]): List of Tool objects the agent can invoke.
            model (Optional[str]): AI model name; defaults to configuration value.
            host (Optional[str]): Ollama host URL; defaults to configuration value.
            max_iterations (int): Maximum iterations for recursive tool calls (default is 3).
        """
        super().__init__(self.__class__.__name__, tools, model, host, max_iterations)
        self._breadth = breadth

    def tool_calls(self, state: AgentState) -> AgentState:
        """
        Execute up to `self._breadth` tools requested by the AI in the last message.

        Args:
            state (AgentState): Current agent state containing the AI's tool calls.

        Returns:
            AgentState: Updated state including tool execution results.
        """
        msg = state.messages[-1]

        if not isinstance(msg, AiMessage):
            self._logger.warning("Last message is not AiMessage, skipping tool calls")
            return state

        # Limit to self._breadth tool calls this iteration
        tool_calls_to_execute = msg.tool_calls[:self._breadth]

        for tool_call in tool_calls_to_execute:
            tool_name = tool_call.function.name
            tool_args = tool_call.function.arguments or {}
            self._logger.info("Calling tool '%s' with arguments: %s", tool_name, tool_args)

            tool = self._tools.get(tool_name)
            if tool is None:
                self._logger.error("Tool '%s' not found", tool_name)
                state.messages.append(ToolMessage(content={"tool": tool_name, "error": f"Tool '{tool_name}' not found"}))
                continue

            try:
                result = tool(**tool_args)
                self._logger.info("Tool '%s' returned result: %s", tool_name, result)
            except Exception as e:
                self._logger.exception("Tool '%s' raised an exception", tool_name)
                state.messages.append(ToolMessage(content={"tool": tool_name, "arguments": tool_args, "error": str(e)}))
                continue

            state.messages.append(ToolMessage(content={"tool": tool_name, "result": result}))

        msg.tool_calls = tool_calls_to_execute

        return state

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
        state = AgentState(messages=[SystemMessage(content=build_deep_research_prompt(self._ask_user, self._breadth)), UserMessage(content=query)])
        next_state = self.run(state)
        return next_state.messages[-1]

    def test(self, query: str, system_prompt) -> BaseMessage:
        """
             Execute the agent using a custom system prompt for testing or experimentation.

             This method is intended for development and debugging scenarios where the
             default summarizer system prompt should be overridden. It initializes a
             fresh agent state with the provided system prompt and user query, runs the
             agent loop, and returns the final message produced.

             Args:
                 query (str): User query string to process.
                 system_prompt: Custom system prompt to use instead of the default
                                summarizer prompt.

             Returns:
                 BaseMessage: The final message produced by the agent after execution.
             """
        self._iteration_count = 0
        state = AgentState(messages=[SystemMessage(content=system_prompt), UserMessage(content=query)])
        next_state = self.run(state)
        return next_state.messages[-1]

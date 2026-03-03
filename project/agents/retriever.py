"""
RetrieverAgent Module

This module defines the RetrieverAgent class, which interacts with an AI model via the Ollama client.
The agent can process user queries, invoke AI reasoning, and execute tool calls based on the AI's responses.
It supports iterative reasoning and tool execution with logging for debugging and monitoring.

Classes:
    RetrieverAgent: An agent that handles query processing, AI responses, and tool execution.
"""

from typing import Optional, List

from project.prompts import build_retriever_prompt
from project.domain import AgentState, SystemMessage, Tool, AiMessage, UserMessage, BaseMessage
from project.agents.base_agent import BaseAgent


class RetrieverAgent(BaseAgent):
    """
    RetrieverAgent handles AI-driven query processing with support for tool execution.

    The agent maintains an iteration loop, constructs prompts for the AI, routes tool calls,
    executes tools, and appends responses to its internal state.

    Attributes:
        _client (Client): Ollama client for interacting with the AI model.
        _model (str): The AI model to use.
        _iteration_count (int): Counter for the number of agent iterations.
        _max_iterations (int): Maximum allowed recursive iterations.
        _tools (Dict[str, Tool]): Mapping of tool names to Tool instances.
    """

    def __init__(self, tools: List[Tool], model: Optional[str] = None, host: Optional[str] = None, max_iterations: int = 3):
        """
        Initialize a RetrieverAgent instance.

        Args:
            tools (List[Tool]): List of Tool objects the agent can invoke.
            model (Optional[str]): AI model name; defaults to configuration value.
            host (Optional[str]): Ollama host URL; defaults to configuration value.
            max_iterations (int): Maximum iterations for recursive tool calls (default is 3).
        """
        super().__init__(self.__class__.__name__, tools, model, host, max_iterations)

    def call_agent(self, state: AgentState) -> AgentState:
        """
        Call the AI agent with the current state and update it with the AI's response.

        This method replaces the system message with an updated prompt based on the iteration count.

        Args:
            state (AgentState): Current agent state including previous messages.

        Returns:
            AgentState: Updated state including the AI response.
        """
        self._logger.info("Calling Retriever agent...")

        system_msg = SystemMessage(content=build_retriever_prompt(self._iteration_count, self._ask_user))
        state.messages[0] = system_msg  # replace first message with updated prompt

        response = self._client.chat(
            model=self._model,
            messages=state.messages_as_dict,
            tools=[tool.to_dict() for tool in self._tools.values()]
        )

        self._logger.info("Retriever agent responded with content: %s", response.message.content)
        if response.message.tool_calls:
            self._logger.info("Retriever requested %d tool call(s)", len(response.message.tool_calls))

        state.messages.append(AiMessage(content=response.message.content, tool_calls=response.message.tool_calls))
        self._iteration_count += 1
        return state

    def invoke(self, query: str) -> BaseMessage:
        """
        Public method to send a query to the agent and obtain the final AI or tool response.

        Args:
            query (str): User query string to process.

        Returns:
            BaseMessage: The final message produced by the agent (AI or tool result).
        """
        self._iteration_count = 0
        state = AgentState(messages=[SystemMessage(content=build_retriever_prompt(self._iteration_count, self._ask_user)), UserMessage(content=query)])
        next_state = self.run(state)
        return next_state.messages[-1]

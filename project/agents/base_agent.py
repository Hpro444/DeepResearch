"""
Module: base_agent

This module defines the BaseAgent abstract base class, which serves as a template for
all agent implementations that interact with AI models via the Ollama client.
BaseAgent provides mechanisms for managing tool calls, executing AI-driven logic,
and maintaining agent state across iterations. Concrete subclasses should implement
the `call_agent` and `invoke` methods to define specific AI behaviors.
"""
from typing import List, Optional, Dict
from abc import ABC, abstractmethod
from ollama import Client

from project.utils import configure_logger
from project.config import Configuration
from project.domain import Tool, AiMessage, AgentState, BaseMessage, ToolMessage


class BaseAgent(ABC):
    """
       Abstract base class for AI agents.

       Attributes:
           _client (Client): Ollama client used for model inference.
           _model (str): Name of the AI model to use.
           _iteration_count (int): Counter tracking the number of iterations.
           _max_iterations (int): Maximum allowed iterations before stopping.
           _tools (Dict[str, Tool]): Dictionary of tools available to the agent, keyed by name.
           _logger: Logger instance for agent events.
       """

    def __init__(self, logger_name: str, tools: List[Tool], model: Optional[str] = None, host: Optional[str] = None, max_iterations: int = 5):
        config = Configuration()
        self._client = Client(host=host or config.ollama_base_url)
        self._model = model or config.ollama_model
        self._iteration_count = 0
        self._max_iterations = max_iterations
        self._tools: Dict[str, Tool] = {tool.function.name: tool for tool in tools}
        self._logger_name = logger_name
        self._logger = configure_logger(self._logger_name)
        self._ask_user = 'ask_user' in self._tools

        self._logger.info("%s initialized with model '%s' and %d tools", self._logger_name, self._model, len(tools))

    def router(self, state: AgentState) -> str:
        """
        Decide the next action based on the last AI message and iteration count.

        Args:
            state (AgentState): Current agent state.

        Returns:
            str: 'tool_calls' if the AI requested tool calls and iteration limit not reached, else 'end'.
        """
        last_msg = state.messages[-1]
        if isinstance(last_msg, AiMessage) and last_msg.tool_calls and self._iteration_count < self._max_iterations:
            self._logger.info("Router detected tool calls")
            return 'tool_calls'
        self._logger.info("Router detected end of processing")
        return 'end'

    def tool_calls(self, state: AgentState) -> AgentState:
        """
        Execute all tools requested by the AI in the last message.

        Args:
            state (AgentState): Current agent state containing the AI's tool calls.

        Returns:
            AgentState: Updated state including tool execution results.
        """
        msg = state.messages[-1]

        if not isinstance(msg, AiMessage):
            self._logger.warning("Last message is not AiMessage, skipping tool calls")
            return state

        for tool_call in msg.tool_calls:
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

        return state

    def call_agent(self, state: AgentState) -> AgentState:
        """
        Call the AI agent with the current state and update it with the AI's response.

        The agent interacts with the AI model, passing in previous messages and available tools.
        The response can include tool calls which are appended to the agent state.

        Args:
            state (AgentState): Current agent state including previous messages.

        Returns:
            AgentState: Updated state including the AI response and any requested tool calls.
        """
        self._logger.info("Calling %s agent...", self._logger_name)

        response = self._client.chat(
            model=self._model,
            messages=state.messages_as_dict,
            tools=[tool.to_dict() for tool in self._tools.values()]
        )

        self._logger.info("%s agent responded with content: %s", self._logger_name, response.message.content)
        if response.message.tool_calls:
            self._logger.info("%s requested %d tool call(s)", self._logger_name, len(response.message.tool_calls))

        state.messages.append(AiMessage(content=response.message.content, tool_calls=response.message.tool_calls))
        self._iteration_count += 1
        return state

    @abstractmethod
    def invoke(self, query: str) -> BaseMessage:
        """
             Send a query to the agent and receive a response message.

             Concrete implementations should define how to process a query and generate
             a BaseMessage result.

             Args:
                 query (str): Input query for the agent.

             Returns:
                 BaseMessage: Agent's response to the query.
             """

    def run(self, state: AgentState) -> AgentState:
        """
        Run the agent loop recursively until either the iteration limit is reached or no further tool calls are needed.

        Args:
            state (AgentState): Current agent state.

        Returns:
            AgentState: Final agent state after processing AI responses and tool calls.
        """
        self._logger.info("Invoking %s loop...", self._logger_name)
        state = self.call_agent(state)
        if self.router(state) == "tool_calls":
            self._logger.info("Processing tool calls recursively")
            return self.run(self.tool_calls(state))

        self._logger.info("Invocation complete")
        return state

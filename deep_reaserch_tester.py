"""
Module: deep_research_tester

This module provides a minimal execution harness for the TesterAgent.
It is intended for prompt engineering and evaluation, allowing the user
to experiment with different system prompts and inspect the agent's
final output.

The user does not provide runtime input. Instead, the initial system
prompt can be modified directly via the `start_system_prompt` variable.
"""

from project.agents import TesterAgent
from project.tools import call_deep_research
from project.domain.base_message import BaseMessage
from project.prompts.deep_research_agent_prompt import DEEP_RESEARCH_PROMPT


def print_agent_output(message: BaseMessage) -> None:
    """
    Pretty-print the final message returned by the agent.

    This function prints only the message content, hiding internal
    metadata such as roles or tool calls. It supports both string
    and structured list-based content.

    Args:
        message (BaseMessage): The final message produced by the agent.
    """
    content = message.content

    if isinstance(content, str):
        print(content)
    elif isinstance(content, list):
        for item in content:
            if isinstance(item, str):
                print(item)
            elif isinstance(item, dict):
                for key, value in item.items():
                    print(f"{key}: {value}")
                print()
    else:
        print(content)


def main() -> None:
    """
    Entry point for running the TesterAgent prompt evaluation.

    Initializes the TesterAgent with the available tools, invokes it
    using the configured system prompt, and prints the final agent
    response to standard output.
    """
    agent = TesterAgent(tools=[call_deep_research])

    response = agent.invoke("Use this prompt to start your testing " + DEEP_RESEARCH_PROMPT)

    print("\n=== TESTER AGENT OUTPUT ===\n")
    print_agent_output(response)


if __name__ == "__main__":
    main()

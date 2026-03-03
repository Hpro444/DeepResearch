"""
Module: deep_research

This module provides a command-line interface for interacting with the DeepResearchAgent.
It prompts the user for a research question, invokes the agent to perform its research,
and prints the agent's response in a human-readable format.

The module also integrates PrettyPrintAgent to improve the readability and presentation
of the agent's output, handling both string and structured list content.
"""

from project.agents import DeepResearchAgent, PrettyPrintAgent
from project.tools import call_analyzer, ask_user


def print_ai_content(content):
    """
       Pretty-print the content of an AI agent response using PrettyPrintAgent.

       The function automatically reformats the agent's output to improve clarity
       and readability. It handles multiple content types returned by the agent:
       - str: printed directly
       - list[str]: each string printed on a new line
       - list[dict]: key-value pairs printed neatly

       Args:
           content (str | list): The content field of an AiMessage returned
                                 by the agent.
       """

    pretty_printer = PrettyPrintAgent(tools=[])
    content = pretty_printer.invoke(content).content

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


def main():
    """
    Entry point for the DeepResearchAgent CLI.

    This function initializes the DeepResearchAgent with its required tools,
    prompts the user for a research question via standard input, invokes the
    agent using the provided query, and prints the resulting response content
    in a readable format.
    """
    agent = DeepResearchAgent(tools=[call_analyzer, ask_user])

    user_query = input("Enter your research question: ").strip()
    if not user_query:
        print("No input provided.")
        return

    response = agent.invoke(user_query)

    print("\n=== AI Response ===\n")
    print_ai_content(response.content)


if __name__ == "__main__":
    main()

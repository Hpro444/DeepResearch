"""
Human-in-the-loop Tool Module

This module defines a simple tool to allow the AI agent to request
clarification or additional information directly from a human user.

Functions:
    ask_user(question: str) -> str
        Prompts the user with a question and returns their input as a string.
"""
from project.decorators import tool


@tool
def ask_user(question: str) -> str:
    """
    Human-in-the-loop clarification tool.

    This function allows the AI agent to request additional information or clarification
    from a human user during its reasoning or tool execution process. It is intended to
    be used when the AI determines that it does not have enough context or data to
    confidently produce an answer.

    Usage:
        - The AI can generate a tool call with function name "ask_user" and an argument
          "question" containing the query for the human.
        - When invoked, this function will pause execution and prompt the user via the
          console.
        - The user's input is returned as a string, which can then be appended to the
          agent's message history as a UserMessage.

    Args:
        question (str): The question or clarification prompt to present to the human user.

    Returns:
        str: The user's input provided in response to the prompt.
    """
    return input(f"AI needs clarification: {question}\nYour input: ")

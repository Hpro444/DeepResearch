"""
Module: system_message

This module defines the `SystemMessage` class, a specialized type of `BaseMessage`
representing messages originating from the system in a messaging or agent framework.
System messages are typically used to provide instructions, context, or metadata
to the agent rather than user-generated content.
"""

from typing import Union, List, Dict
from project.domain.base_message import BaseMessage


class SystemMessage(BaseMessage):
    """
    Represents a system-generated message in a messaging or agent system.

    Attributes:
        role (str): Fixed as 'system' to indicate the message source.
        content (Union[str, List[Union[str, Dict]]]): The content of the message,
            which can be a single string or a list containing strings or dictionaries.

    Example:
        msg = SystemMessage("Initialize agent with default settings.")
        msg = SystemMessage(["Instruction 1", {"key": "value"}])
    """

    def __init__(self, content: Union[str, List[Union[str, Dict]]]):
        super().__init__(role='system', content=content)

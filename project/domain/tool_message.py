"""
Module: tool_message
Defines the ToolMessage class, a specialized message type for tools or external services.

ToolMessage inherits from BaseMessage and automatically sets the role to 'tool',
ensuring consistent identification of messages coming from a tool while
allowing flexible content.
"""

from typing import Union, List, Dict
from project.domain.base_message import BaseMessage


class ToolMessage(BaseMessage):
    """
    Represents a message from a tool or external service.

    Automatically sets the role to 'tool'.

    Attributes:
        content (Union[str, List[Union[str, Dict]]]): The message content,
            which can be a string or a list of strings/dictionaries.
    """

    def __init__(self, content: Union[str, List[Union[str, Dict]], dict]):
        super().__init__(role='tool', content=content)

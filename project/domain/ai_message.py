"""
Module: ai_message
Defines the AiMessage dataclass, a specialized BaseMessage for AI agents.
"""

from typing import Union, List, Dict
from project.domain.base_message import BaseMessage


class AiMessage(BaseMessage):
    """
    Represents a message from an AI agent.

    Automatically sets the role to 'agent'.
    """

    tool_calls: List[dict]

    def __init__(self, content: Union[str, List[Union[str, Dict]]], tool_calls: List[dict] = None):
        super().__init__(role='agent', content=content)
        self.tool_calls = tool_calls or []

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"role={self.role!r}, "
            f"content={self.content!r}, "
            f"tool_calls={self.tool_calls!r}"
            f")"
        )

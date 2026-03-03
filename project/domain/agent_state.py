"""
Module: agent_state
Defines the AgentState dataclass, representing the state of an agent
as a list of messages.
"""

from dataclasses import dataclass
from typing import List, Dict, Any
from project.domain.base_message import BaseMessage


@dataclass
class AgentState:
    """
    Represents the state of an agent.

    Attributes:
        messages (List[BaseMessage]): A list of messages that make up
            the current state of the agent.
    """
    messages: List[BaseMessage]

    @property
    def messages_as_dict(self) -> List[Dict[str, Any]]:
        """
        Return all messages as plain dictionaries.
        """
        return [message.to_dict() for message in self.messages]

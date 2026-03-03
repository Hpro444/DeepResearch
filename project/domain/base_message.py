"""
Module: base_message
Defines the BaseMessage dataclass for messages in the system.
Provides type safety, easy instantiation, and conversion to dictionaries.
"""
import json
from dataclasses import dataclass
from typing import Union, List, Dict, Literal


@dataclass
class BaseMessage:
    """
    Represents a message in the system.

    Attributes:
        role (Literal['user', 'system', 'agent', 'tool']):
            Role of the message sender.
        content (Union[str, List[Union[str, Dict]]]):
            The message content, can be a string or list of strings/dictionaries.
    """
    role: Literal['user', 'system', 'agent', 'tool']
    content: Union[str, List[Union[str, Dict]]]

    def to_dict(self) -> dict:
        """
        Convert the BaseMessage instance to a dictionary,
        always representing content as a string.

        Returns:
            dict: A dictionary representation of the message.
        """
        # Convert content to string if it is a list
        if isinstance(self.content, list):
            content_str = json.dumps(self.content)
        else:
            content_str = str(self.content)

        return {
            "role": self.role,
            "content": content_str
        }

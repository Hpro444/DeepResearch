"""
Module: user_message
Defines the UserMessage class, a specialized message type for users.

UserMessage inherits from BaseMessage and automatically sets the role to 'user',
ensuring consistent identification of messages coming from a user while 
allowing flexible content.
"""

from typing import Union, List, Dict

from project.domain.base_message import BaseMessage


class UserMessage(BaseMessage):
    """
    Represents a message from a user.

    Automatically sets the role to 'user'.

    Attributes:
        content (Union[str, List[Union[str, Dict]]]): The message content, 
            which can be a string or a list of strings/dictionaries.
    """

    def __init__(self, content: Union[str, List[Union[str, Dict]]]):
        super().__init__(role='user', content=content)

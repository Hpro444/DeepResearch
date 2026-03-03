"""
Module: domain

This module collects all message- and tool-related classes and types for the system,
including base messages, specialized messages for different roles, agent state,
functions, tools, and structured content types.

Imports included:

- BaseMessage: Dataclass representing any message with a role and content.
- AiMessage: Specialized message with role automatically set to 'agent'.
- UserMessage: Specialized message with role automatically set to 'user'.
- SystemMessage: Specialized message with role automatically set to 'system',
                 used for instructions, context, or metadata provided by the system.
- ToolMessage: Specialized message with role automatically set to 'tool'.
- AgentState: TypedDict representing the state of an agent as a list of messages.
- Function: Dataclass representing a function with name, description, parameters,
            and optional callable.
- Tool: Dataclass representing a tool that can be invoked by an agent, including
        function metadata, keywords, usage rules, and allowed models.
- WikiContent: TypedDict representing a Wikipedia article's title, content and url
                   used for storing content fetched for each link returned by the RetrieverAgent.

This module serves as a single entry point for importing all message-, tool-, and
structured content-related classes, ensuring consistency and type safety across the system.
"""

from .base_message import BaseMessage
from .ai_message import AiMessage
from .tool_message import ToolMessage
from .user_message import UserMessage
from .system_message import SystemMessage
from .agent_state import AgentState
from .function import Function
from .tool import Tool
from .wiki_content import WikiContent

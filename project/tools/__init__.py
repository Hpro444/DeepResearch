"""
Module: project.tools

This module aggregates all available tools that can be used by agents
within the project. Each tool provides a specific functionality that
agents can invoke to gather information, interact with the user, or
perform AI-related calls.

Tools included:
- Wikipedia search and content retrieval
- User interaction prompts
- AI model calls for research, retrieval, and analysis
"""

from .wikipedia_tool import search_wikipedia, get_wikipedia_content
from .ask_user import ask_user
from .model_calls import call_deep_research, call_retriever, call_analyzer

"""
Module: prompts

This module aggregates prompt builders and constants for the project's agents,
providing a centralized location for defining system prompts used by each agent.

Contents:
- build_retriever_prompt: Constructs the system prompt for the RetrieverAgent.
- build_analyzer_prompt: Constructs the system prompt for the AnalyzerAgent.
- build_deep_research_prompt: Constructs the system prompt for the DeepResearchAgent.
- TESTER_SYSTEM_PROMPT: Predefined system prompt for the TesterAgent.
- PRETTY_PRINT_PROMPT: Predefined system prompt for the PrettyPrintAgent.
"""

from .retriever_prompt import build_retriever_prompt
from .analyzer_prompt import build_analyzer_prompt
from .deep_research_agent_prompt import build_deep_research_prompt
from .tester_prompt import TESTER_SYSTEM_PROMPT
from .pretty_print_prompt import PRETTY_PRINT_PROMPT

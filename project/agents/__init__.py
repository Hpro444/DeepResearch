"""
Module: agents

This module aggregates all agent classes used in the project, providing
centralized imports for easier access. The agents are responsible for
various tasks, including information retrieval, analysis, research, testing,
and structured output formatting.

Agents included:
- BaseAgent: The abstract base class defining common behavior for all agents.
- RetrieverAgent: Handles fetching information from external sources.
- AnalyzerAgent: Performs detailed analysis on retrieved data.
- DeepResearchAgent: Conducts multi-step, in-depth research across topics.
- TesterAgent: Used for testing and validating agent workflows or outputs.
- PrettyPrintAgent: Formats and outputs agent results in a readable manner.
"""

from .base_agent import BaseAgent
from .retriever import RetrieverAgent
from .analyzer import AnalyzerAgent
from .deep_research_agent import DeepResearchAgent
from .tester_agent import TesterAgent
from .pretty_print_agent import PrettyPrintAgent

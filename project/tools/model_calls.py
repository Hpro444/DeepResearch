"""
Module: model_calls

This module defines tools for performing information retrieval, analysis, and
deep research using AI agents. Each tool is designed to be callable within
an agent workflow and returns results in a standardized ToolMessage format.

Tools included:
- call_retriever: Fetches Wikipedia articles and snippets based on a query,
                  returning structured JSON content including titles, URLs,
                  and article excerpts.
- call_analyzer: Performs detailed analysis of a query, including reasoning
                 steps, observations, and references, using retrieved data.
- call_deep_research: Executes in-depth research with a customizable system
                      prompt for testing and prompt experimentation.

The tools leverage the following agents:
- RetrieverAgent: For fetching content from external sources like Wikipedia.
- AnalyzerAgent: For structured analysis and reasoning on retrieved data.
- DeepResearchAgent: For multi-step, in-depth research across topics.

All tools serialize outputs to JSON if needed to maintain tool compatibility.
"""
import json

from project.domain import ToolMessage, AiMessage, WikiContent
from project.decorators import tool
from project.agents import RetrieverAgent, AnalyzerAgent, DeepResearchAgent
from project.tools.wikipedia_tool import search_wikipedia, get_wikipedia_content


@tool
def call_retriever(query: str, limit: int) -> ToolMessage:
    """
    Retriever tool for fetching Wikipedia articles and their content.

    This tool searches Wikipedia for articles related to a query and fetches
    a portion of each article's content. The results are returned as a set
    of JSON strings where each JSON object uses the WikiContent structure.

    Args:
        query (str): The search query string to find relevant Wikipedia articles.
        limit (int): Maximum number of lines to fetch from each article.

    Returns:
        ToolMessage: Contains a set of strings, each representing a JSON object
                     following the WikiContent format:
                     - 'title': article title
                     - 'content': snippet of article
                     - 'url': article URL
    """
    retriever = RetrieverAgent(tools=[search_wikipedia])
    result: AiMessage = retriever.invoke(query)
    content = result.content

    if isinstance(content, str):
        content = json.loads(content)

    links = content.get("links", [])
    new_results: set[str] = set()

    for link in links:
        title = link.get("title")
        url = link.get("url")
        try:
            article_content = get_wikipedia_content(url, line_limit=limit)
        except Exception as e:
            article_content = f"Error fetching content: {e}"

        pair: WikiContent = {
            "title": title,
            "content": article_content,
            "url": url
        }
        new_results.add(json.dumps(pair, ensure_ascii=False))

    return ToolMessage(content=list(new_results))


@tool
def call_deep_research(query: str, system_prompt: str) -> ToolMessage:
    """
        Invoke the DeepResearchAgent using a custom system prompt for prompt testing
        and experimentation.

        This tool is intended for development and evaluation of new system prompts.
        It bypasses the agent’s default prompt and executes the DeepResearchAgent
        with the provided custom system prompt, allowing iterative refinement and
        comparison of research quality, reasoning depth, and output structure.

        The final AI response content is returned as a ToolMessage. If the agent
        produces structured (dictionary) output, it is serialized to JSON to ensure
        tool-compatible, machine-readable results.

        Args:
            query (str): Research query to be processed by the DeepResearchAgent.
            system_prompt (str): Custom system prompt used to override the agent’s default
                           behavior for testing and evaluation purposes.

        Returns:
            ToolMessage: Tool-compatible message containing the final research output,
                         serialized as JSON if necessary.
        """
    deep_research_agent = DeepResearchAgent(tools=[call_analyzer], breadth=2, max_iterations=2)
    result: AiMessage = deep_research_agent.test(query, system_prompt)
    content = result.content
    if isinstance(content, dict):
        content = json.dumps(content, ensure_ascii=False)
    return ToolMessage(content=content)


@tool
def call_analyzer(query: str) -> ToolMessage:
    """
     Analyzer tool for conducting in-depth research on a given topic.

     This tool uses the AnalyzerAgent to perform comprehensive analysis of a
     user-provided query. It can fetch relevant content from Wikipedia via the
     `call_retriever` tool, document its reasoning steps, and return all findings
     with references.

     The output includes:
     - All retrieved data from Wikipedia articles related to the query.
     - The agent's reasoning, observations, and notes during analysis.
     - References to each article used (titles and URLs).

     Args:
         query (str): The topic or question to analyze and research.

     Returns:
         ToolMessage: Contains the analysis result as a string (JSON-encoded if necessary),
                      including retrieved content, reasoning steps, and references.

     Usage Notes:
     - The tool should be called when a detailed, step-by-step research or
       analysis is required.
     - Do not call this tool for very short summaries; it is intended for
       comprehensive investigation.
     - The tool output may be large depending on the amount of information retrieved.
     """
    analyzer = AnalyzerAgent(tools=[call_retriever])
    result: AiMessage = analyzer.invoke(query)
    content = result.content
    if isinstance(content, dict):
        content = json.dumps(content, ensure_ascii=False)
    return ToolMessage(content=content)

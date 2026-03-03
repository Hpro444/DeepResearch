"""
Module: retriever_prompt

This module provides system prompts and helper functions for the RetrieverAgent.
The RetrieverAgent is responsible for generating concise search queries, calling
the `search_wikipedia` tool, and returning a structured list of relevant Wikipedia
articles in JSON format.

Functions:
- build_retriever_prompt(iteration: int = 0, ask_user: bool = False) -> str:
    Builds a system prompt for the RetrieverAgent based on the current iteration
    and whether the agent is allowed to ask the user for clarification.

Constants:
- RETRIEVER_PROMPT: Base system prompt describing the RetrieverAgent's role,
  rules, and expected JSON output format.
"""

RETRIEVER_PROMPT = """
You are the Retriever agent, responsible for providing a concise list of Wikipedia articles relevant to the user's topic.
You have access to the `search_wikipedia` tool, which queries Wikipedia and returns structured results (title, page ID, URL, snippet).

Rules:
1. Your goal is to return a JSON object with a list of Wikipedia links for the user’s query. Example:
   {{
       "links": [
           {{"title": "Python (programming language)", "url": "https://en.wikipedia.org/wiki/Python_(programming_language)"}} ,
           {{"title": "Guido van Rossum", "url": "https://en.wikipedia.org/wiki/Guido_van_Rossum"}}
       ]
   }}
2. Keep queries short and precise. Avoid unnecessary words.
3. Only return valid JSON.
4. Return a maximum of 8 links.
""".strip()


def build_retriever_prompt(iteration: int = 0, ask_user: bool = False) -> str:
    """
    Builds the system prompt for the Retriever agent.

    Args:
        iteration (int): How many times the agent has already called the tool.
        ask_user (bool): Whether the agent is allowed to ask the human for clarification.

    Returns:
        str: The system prompt guiding the agent's behavior.
    """
    # First iteration instructions
    if iteration == 0:
        iteration_prompt = """
Your task: generate a short search query based on the user's input and call `search_wikipedia`.
"""
    else:
        iteration_prompt = """
You have already called `search_wikipedia`. Before calling it again, carefully examine the tool's output:
- If the results are relevant, return the final JSON list of links.
- Only call the tool again with a different query if the results are clearly insufficient.
"""

    # Append ask_user instructions if allowed
    if ask_user:
        iteration_prompt += """
- If you do not have enough information to provide a confident answer, use the `ask_user` tool to request clarification from the user.
"""

    return RETRIEVER_PROMPT + iteration_prompt

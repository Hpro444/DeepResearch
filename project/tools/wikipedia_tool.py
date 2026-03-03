"""
Wikipedia Tool Module

This module defines a `search_wikipedia` function wrapped as a Tool using the
`@tool` decorator. The function queries the Wikipedia API for articles matching
a search term and returns structured results including the title, page ID, URL,
and a snippet of content.

Usage:
    from project.tools.wikipedia_tool import search_wikipedia

    # `search_wikipedia` is now a Tool instance
    results = search_wikipedia.function.fun("Python programming", limit=5)
    for r in results:
        print(r["title"], r["url"])

Notes:
    - The function automatically handles empty queries by returning an empty list.
    - If the Wikipedia API returns a 403 (forbidden), it logs an error and returns an empty list.
    - HTTP requests have a 20-second timeout to prevent long waits.
    - This module is safe for use in applications where failures should not crash the program.
"""

from typing import Any, Dict, List
import logging
from urllib.parse import urlparse, parse_qs

import requests
from project.decorators import tool


@tool
def search_wikipedia(query: str, limit: int = 8) -> List[Dict[str, Any]]:
    """ Search Wikipedia for a given query and return a list of results. This function queries the Wikipedia API for articles matching the input query. Each result includes the page title, page ID, a snippet from the page, and the page URL. Parameters: query (str): The search term to look up on Wikipedia. If empty or only whitespace, returns an empty list. limit (int, optional): Maximum number of search results to return. Default is 8. Returns: List[Dict[str, Any]]: A list of dictionaries, where each dictionary contains: - "title" (str): The title of the Wikipedia page. - "pageid" (int): The unique page ID on Wikipedia. - "url" (str): Direct URL to the Wikipedia page. - "snippet" (str): A short excerpt from the page showing the query in context. Notes: - If the API returns a 403 (forbidden), the function logs an error and returns an empty list. - The function uses a 20-second timeout for the HTTP request to prevent long waits. - This function is safe for use in applications where failures should not crash the program. """
    logger = logging.getLogger(__name__)
    WIKI_API = "https://en.wikipedia.org/w/api.php"

    HEADERS = {
        "User-Agent": "DeepResearchProject/0.1 (contact: andrija@gmail.com) python-requests",
        "Accept": "application/json",
    }
    if not query.strip():
        return []

    params = {
        "action": "query",
        "list": "search",
        "srsearch": query,
        "srlimit": int(limit),
        "format": "json",
        "utf8": 1,
        "srprop": "snippet",
    }

    logger.info("Wikipedia search: %s", query)
    r = requests.get(WIKI_API, params=params, headers=HEADERS, timeout=20)

    # Don’t crash the whole run on a single tool failure.
    if r.status_code == 403:
        logger.error("Wikipedia API returned 403. Response: %s", r.text[:300])
        return []

    r.raise_for_status()
    data = r.json()

    out: List[Dict[str, Any]] = []
    for item in data.get("query", {}).get("search", []):
        pageid = item.get("pageid")
        title = item.get("title", "")
        snippet = item.get("snippet", "")
        url = f"https://en.wikipedia.org/?curid={pageid}" if pageid else f"https://en.wikipedia.org/wiki/{title.replace(' ', '_')}"
        out.append({"title": title, "pageid": pageid, "url": url, "snippet": snippet})
    return out


def get_wikipedia_content(url: str, line_limit: int = 5) -> str:
    """
    Fetch the plain text content of a Wikipedia page using its URL (supports 'curid').

    Args:
        url (str): Wikipedia page URL, e.g., "https://en.wikipedia.org/?curid=46332325"
        line_limit (int): Number of lines to return from the page content.

    Returns:
        str: The first `line_limit` lines of the page's content.
    """
    # Parse the URL to get the page ID
    parsed_url = urlparse(url)
    query_params = parse_qs(parsed_url.query)
    page_id = query_params.get("curid")

    if not page_id:
        raise ValueError("URL does not contain a 'curid' parameter")

    page_id = page_id[0]

    # Call the MediaWiki API to get plain text
    api_url = "https://en.wikipedia.org/w/api.php"
    params = {
        "action": "query",
        "prop": "extracts",
        "explaintext": True,
        "pageids": page_id,
        "format": "json"
    }

    headers = {
        "User-Agent": "MyPythonApp/1.0 (https://example.com/; email@example.com)"
    }

    response = requests.get(api_url, params=params, headers=headers)
    response.raise_for_status()
    data = response.json()

    page = data["query"]["pages"][str(page_id)]
    content = page.get("extract", "")

    # Return only the first N lines
    lines = content.splitlines()
    return "\n".join(lines[:line_limit])

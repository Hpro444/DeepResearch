"""
Module: wiki_content

This module defines the wikiContent TypedDict, which represents the content of a
Wikipedia article as returned by the RetrieverAgent. Each instance holds the title,
URL, and a snippet or portion of its content. This structure is primarily used
for type safety and consistency when storing or returning Wikipedia content within the
system.
"""

from typing import TypedDict


class WikiContent(TypedDict):
    """
    Represents a single Wikipedia article's title, URL, and content.

    Attributes:
        title (str): The title of the Wikipedia article.
        url (str): The full URL of the Wikipedia article.
        content (str): A snippet or portion of the article's content, typically
                       limited in length for display or processing purposes.
    """
    title: str
    url: str
    content: str

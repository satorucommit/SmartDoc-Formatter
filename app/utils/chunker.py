"""Utility for splitting large text into manageable chunks."""

import logging

logger = logging.getLogger(__name__)


def chunk_text(text: str, size: int = 800) -> list[str]:
    """Split text into chunks of approximately `size` characters without cutting mid-word.

    Args:
        text: The input text to split.
        size: Target chunk size in characters. Defaults to 800.

    Returns:
        A list of text chunks.
    """
    words = text.split()
    chunks = []
    current = []
    current_len = 0

    for word in words:
        word_len = len(word) + 1  # +1 for the space
        if current_len + word_len > size and current:
            chunks.append(" ".join(current))
            current = [word]
            current_len = word_len
        else:
            current.append(word)
            current_len += word_len

    if current:
        chunks.append(" ".join(current))

    logger.debug("Split text into %d chunk(s) with target size %d", len(chunks), size)
    return chunks

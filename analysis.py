"""
analysis.py — core word frequency logic
Module B: Data Structures
"""

import re
from collections import Counter


STOPWORDS: set[str] = {
    "the", "a", "an", "is", "in", "of", "and", "to", "it", "that",
    "was", "he", "she", "they", "we", "i", "for", "on", "are", "as",
    "with", "his", "her", "be", "at", "by", "from", "or", "but", "not",
    "this", "have", "had", "has", "do", "did", "will", "would", "could",
    "should", "may", "might", "our", "your", "their", "its", "my", "you",
    "all", "been", "which", "who", "so", "if", "no", "what", "there",
    "when", "more", "than", "up", "out", "about", "into", "then", "these",
}


def count_words(text: str, stopwords: set[str] | None = None) -> dict[str, int]:
    """
    Extract and count all words in text.

    Args:
        text: Raw input string.
        stopwords: Optional set of words to exclude (O(1) lookup per word).

    Returns:
        Dict mapping word -> count.
    """
    words = re.findall(r"\b[a-z]+\b", text.lower())
    if stopwords:
        words = [w for w in words if w not in stopwords]
    return dict(Counter(words))


def top_n(counts: dict[str, int], n: int = 10) -> list[tuple[str, int]]:
    """
    Return the n most frequent words as sorted (word, count) tuples.

    Args:
        counts: Word frequency dict.
        n: Number of results to return.

    Returns:
        List of (word, count) tuples, descending by count.
    """
    return sorted(counts.items(), key=lambda x: x[1], reverse=True)[:n]


def filter_min(counts: dict[str, int], min_count: int = 2) -> dict[str, int]:
    """
    Remove words that appear fewer than min_count times.

    Args:
        counts: Word frequency dict.
        min_count: Minimum occurrences to keep.

    Returns:
        Filtered dict.
    """
    return {word: count for word, count in counts.items() if count >= min_count}

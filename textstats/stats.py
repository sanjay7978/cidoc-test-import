"""Small text statistics helpers."""

from collections import Counter
from collections.abc import Iterable


def word_counts(words: Iterable) -> Counter:
    """Count case-insensitive word occurrences."""
    return Counter(w.lower() for w in words)


def mean_length(words: Iterable) -> float:
    """Average word length; 0.0 for no words."""
    words = list(words)
    return sum(len(w) for w in words) / len(words) if words else 0.0

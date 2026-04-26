"""
tests/test_analysis.py — pytest tests for Module B
Run with: pytest
"""

import pytest
from analysis import count_words, filter_min, top_n


# ── count_words ───────────────────────────────────────────────────────────────

def test_counts_correctly():
    result = count_words("cat cat dog")
    assert result["cat"] == 2
    assert result["dog"] == 1


def test_case_insensitive():
    result = count_words("Cat CAT cat")
    assert result["cat"] == 3


def test_stopwords_excluded():
    result = count_words("the cat sat", stopwords={"the", "sat"})
    assert "the" not in result
    assert "sat" not in result
    assert result["cat"] == 1


def test_punctuation_stripped():
    result = count_words("hello, world! hello.")
    assert result["hello"] == 2
    assert result["world"] == 1


def test_empty_string_returns_empty_dict():
    assert count_words("") == {}


def test_numbers_excluded():
    # \b[a-z]+\b only matches letters
    result = count_words("1 2 3 word")
    assert "1" not in result
    assert result["word"] == 1


def test_no_stopwords_keeps_all_words():
    result = count_words("the the the")
    assert result["the"] == 3


# ── top_n ─────────────────────────────────────────────────────────────────────

def test_top_n_returns_correct_count():
    data = {"a": 5, "b": 3, "c": 1}
    assert len(top_n(data, 2)) == 2


def test_top_n_sorted_descending():
    data = {"a": 1, "b": 5, "c": 3}
    result = top_n(data, 3)
    counts = [count for _, count in result]
    assert counts == sorted(counts, reverse=True)


def test_top_n_larger_than_dict():
    data = {"a": 2, "b": 1}
    result = top_n(data, 100)
    assert len(result) == 2


def test_top_n_returns_tuples():
    data = {"word": 4}
    result = top_n(data, 1)
    assert isinstance(result[0], tuple)
    assert result[0] == ("word", 4)


def test_top_n_empty_dict():
    assert top_n({}, 5) == []


# ── filter_min ────────────────────────────────────────────────────────────────

def test_filter_min_removes_low_counts():
    data = {"common": 10, "rare": 1, "medium": 3}
    result = filter_min(data, min_count=3)
    assert "rare" not in result
    assert "common" in result
    assert "medium" in result


def test_filter_min_keeps_exact_match():
    data = {"word": 2}
    result = filter_min(data, min_count=2)
    assert "word" in result


def test_filter_min_all_removed():
    data = {"a": 1, "b": 1}
    result = filter_min(data, min_count=5)
    assert result == {}


def test_filter_min_default_keeps_all():
    data = {"x": 1, "y": 2}
    result = filter_min(data, min_count=1)
    assert len(result) == 2

"""Tests for the brief output module."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from output.brief import generate_brief


def test_brief_has_all_sections():
    topics = [
        {"title": "Hot AI topic", "source": "reddit", "score": 75, "velocity": 80,
         "freshness": 90, "relevance": 60, "volume": 50, "peak_eta_hours": 6,
         "url": "https://example.com/1"},
        {"title": "Warming AI topic", "source": "hackernews", "score": 50, "velocity": 40,
         "freshness": 70, "relevance": 30, "volume": 20, "peak_eta_hours": 24,
         "url": "https://example.com/2"},
        {"title": "Cooling AI topic", "source": "arxiv", "score": 20, "velocity": 10,
         "freshness": 30, "relevance": 10, "volume": 5, "peak_eta_hours": 48,
         "url": "https://example.com/3"},
    ]
    brief = generate_brief(topics)
    assert "HOT RIGHT NOW" in brief
    assert "WARMING UP" in brief
    assert "COOLING DOWN" in brief
    assert "Hot AI topic" in brief
    assert "Warming AI topic" in brief
    assert "Cooling AI topic" in brief


def test_brief_empty_topics():
    brief = generate_brief([])
    assert "HOT RIGHT NOW" in brief
    assert "No hot topics detected" in brief


def test_brief_hot_topic_has_suggestions():
    topics = [
        {"title": "New AI model release", "source": "reddit", "score": 80,
         "velocity": 70, "freshness": 90, "relevance": 40, "volume": 60,
         "peak_eta_hours": 12, "url": "https://example.com"},
    ]
    brief = generate_brief(topics)
    assert "Suggested content" in brief
    assert "SCORE: 80" in brief


def test_brief_contains_source_and_link():
    topics = [
        {"title": "Claude 4 announced", "source": "hackernews", "score": 90,
         "velocity": 95, "freshness": 100, "relevance": 80, "volume": 70,
         "peak_eta_hours": 6, "url": "https://news.ycombinator.com/item?id=123"},
    ]
    brief = generate_brief(topics)
    assert "hackernews" in brief
    assert "https://news.ycombinator.com" in brief

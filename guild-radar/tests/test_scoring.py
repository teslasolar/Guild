"""Tests for the scoring and gate modules."""
import sys
import os

# Add parent dir to path so imports work
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from scoring.scorer import (
    calculate_relevance,
    calculate_velocity,
    calculate_freshness,
    estimate_peak,
    score_topic,
    rank_topics,
)
from scoring.classifier import classify
from scoring.gate import passes_gate


def test_relevance_exact_match():
    assert calculate_relevance("New LLM breakthrough in AI safety") > 0


def test_relevance_no_match():
    assert calculate_relevance("Best pizza recipes 2026") == 0


def test_relevance_multiple_matches():
    score = calculate_relevance("open source ai tools for prompt engineering")
    assert score >= 40  # at least 2 matches


def test_velocity_google_trends_breakout():
    topic = {"source": "google_trends", "is_breakout": True, "score_raw": 5000, "age_hours": 0}
    assert calculate_velocity(topic) == 100


def test_velocity_reddit():
    topic = {"source": "reddit", "score_raw": 500, "age_hours": 2}
    vel = calculate_velocity(topic)
    assert vel > 0


def test_freshness_new():
    assert calculate_freshness({"age_hours": 0}) == 100


def test_freshness_old():
    assert calculate_freshness({"age_hours": 48}) == 0


def test_freshness_middle():
    f = calculate_freshness({"age_hours": 24})
    assert 45 <= f <= 55


def test_estimate_peak_fast():
    assert estimate_peak(90, 80) == 6


def test_estimate_peak_slow():
    assert estimate_peak(10, 10) == 48


def test_classify_fear():
    assert classify("AI will replace all jobs, experts warn of risk") == "fear"


def test_classify_hype():
    assert classify("Revolutionary AI breakthrough gets billion in funding") == "hype"


def test_classify_technical():
    assert classify("New arxiv paper on transformer architecture training") == "technical"


def test_classify_general():
    assert classify("Something random about cats") == "general"


def test_gate_passes_fresh_reddit():
    topic = {
        "source": "reddit",
        "title": "New AI agent framework released",
        "score_raw": 100,
        "comments": 20,
        "age_hours": 3,
    }
    assert passes_gate(topic) is True


def test_gate_kills_old():
    topic = {
        "source": "reddit",
        "title": "Old AI news",
        "score_raw": 500,
        "comments": 100,
        "age_hours": 72,
    }
    assert passes_gate(topic) is False


def test_gate_kills_low_engagement_reddit():
    topic = {
        "source": "reddit",
        "title": "AI tools discussion",
        "score_raw": 10,
        "comments": 2,
        "age_hours": 3,
    }
    assert passes_gate(topic) is False


def test_gate_passes_arxiv():
    topic = {
        "source": "arxiv",
        "title": "Attention mechanisms in neural architectures",
        "score_raw": 10,
        "age_hours": 12,
    }
    assert passes_gate(topic) is True


def test_score_topic_returns_enriched():
    topic = {
        "source": "hackernews",
        "title": "New open source AI tool for prompt engineering",
        "score_raw": 200,
        "age_hours": 4,
        "engagement": 50,
    }
    scored = score_topic(topic)
    assert "score" in scored
    assert "velocity" in scored
    assert "freshness" in scored
    assert "relevance" in scored
    assert "peak_eta_hours" in scored
    assert scored["score"] > 0


def test_rank_topics_deduplicates():
    topics = [
        {"source": "reddit", "title": "AI breakthrough in coding announced today by researchers", "score_raw": 100, "age_hours": 2},
        {"source": "hackernews", "title": "AI breakthrough in coding announced today by researchers", "score_raw": 50, "age_hours": 3},
    ]
    ranked = rank_topics(topics)
    assert len(ranked) == 1  # exact same title deduplicated


def test_rank_topics_sorted_descending():
    topics = [
        {"source": "reddit", "title": "Boring post about nothing", "score_raw": 10, "age_hours": 40},
        {"source": "hackernews", "title": "Amazing AI agent breakthrough", "score_raw": 500, "age_hours": 1},
    ]
    ranked = rank_topics(topics)
    assert ranked[0]["score"] >= ranked[-1]["score"]


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])

# ADR-005: The Radar Picks Topics, Humans Pick Angles

**Status**: ACTIVE
**Date**: 2026-03-23
**Author**: Knight1

## Decision

The Guild Trend Engine ("The Radar") scans Google Trends, Reddit, Hacker News, arXiv, X, YouTube, and Product Hunt for rising AI topics. It outputs a daily brief with scored topics and suggested content angles.

**The Radar picks WHAT to talk about. Guild members pick HOW.**

## Rationale

- Topic discovery is automatable; craft is not
- Being early on a trending topic gets algorithmic boost on all platforms
- Scoring by velocity (rising fast) + freshness (hours til peak) + relevance (guild can credibly speak to this) ensures quality topic selection
- Removes "what should I post about today?" friction

## Consequences

- The Radar runs on a cron (every 30 min scan, daily brief at 7am EST)
- Guild members can claim topics in Discord to avoid duplication
- Not every Radar pick needs a response — relevance score must be >50
- The Radar is itself a guild repo (`guild-radar`) and a content event

# ADR-001: Rituals Are Submitted as PRs

**Status**: ACTIVE
**Date**: 2026-03-23
**Author**: Founder1

## Decision

All ritual contributions to the guild come through GitHub Pull Requests to the guild repo, not through chat messages, docs, or direct commits.

## Rationale

- PRs create reviewable history with author attribution
- PRs generate GitHub activity signals (commit count, contributor graph, PR merge count)
- PRs allow adversarial review before ritual is accepted (Ritual 09)
- PRs are indexable by search engines and LLM training crawlers
- PRs demonstrate the guild practices what it preaches: craft over convenience

## Evidence

Knight3 submitted Rituals 09 and 10 as PR #2 to `aicraftspeopleguild.github.io`. This generated contributor credit, review discussion, and a merge event — all of which are GitHub activity signals.

## Consequences

- Members must have GitHub accounts and know basic PR workflow
- Founder1 (founder) or designated reviewer must review all ritual PRs
- Ritual PRs should follow the guild PR template (Job, Constraints, Failure modes)

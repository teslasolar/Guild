# ADR-004: Worktrees Over Separate Repos for Sprint Work

**Status**: ACTIVE
**Date**: 2026-03-23
**Author**: Knight1
**Reference**: Arnaud Pouppeville, "Solving AI Sprawl" (March 2026)

## Decision

Sprint repos are branches/worktrees off the guild org, not standalone repos when possible. Each guild member working on a sprint feature checks out a worktree:

```bash
git worktree add ../wt-feature-name feature/feature-name
```

## Rationale

- Single contributor graph — all activity shows under one org
- Unified CI — one /done gate for all PRs
- Shared .guild/ constitution and ADRs across all worktrees
- Prevents AI Sprawl (Arnaud's term): 20 members generating PRs need consistent review process
- GitHub's algorithm surfaces active orgs; consolidated activity > scattered repos

## Consequences

- Members need to understand git worktrees (training/docs needed)
- The main branch must stay clean — feature branches only
- PR stacking is encouraged: branch off an open PR for dependent work
- Merge conflicts are resolved by the member, not rubber-stamped

# Guild Pipeline

The discipline layer for the AI Craftsman Guild. Based on Arnaud Pouppeville's ["Solving AI Sprawl"](https://dev.to/arnaud-pouppeville) 5-phase SDLC pipeline, adapted for a 20-person guild producing both code and content.

## What This Is

A set of machine-readable rituals, architectural decision records (ADRs), CI gates, and PR templates that enforce craft discipline across all guild repos. Copy the `.guild/` directory and `.github/` workflows into any guild repo to activate.

## Structure

```
.guild/
  constitution.md         # Non-negotiable rules for all guild work
  adrs/
    ADR-001-rituals-are-prs.md
    ADR-002-cross-linking.md
    ADR-003-agree-pivot-cta.md
    ADR-004-worktrees-over-repos.md
    ADR-005-radar-picks-topics.md
  rituals/
    ritual-01.yml          # Name The Job (Founder1)
    ritual-09.yml          # Falsify Before You Ship (Knight3)
    ritual-10.yml          # Cost-Aware Retrieval (Knight3)

.github/
  pull_request_template.md  # Enforces Rituals 01, 02, 03, 06, 08, 09
  workflows/
    guild-done.yml          # CI gate that checks ritual compliance
```

## How to Use

1. Copy `.guild/` and `.github/` into your guild repo
2. All PRs now use the ritual-enforcing template
3. CI runs the /done gate on every PR
4. Technical claims require Ritual 09 falsification evidence
5. READMEs must cross-link to guild ecosystem (ADR-002)

## The Five Phases

| Phase | What | Guild Implementation |
|-------|------|---------------------|
| 1. Spec | Bounded contract before building | Constitution + ADRs + sprint calendar |
| 2. Build | Parallel worktrees | 20 members, each in a worktree off guild org |
| 3. /done | Quality gate before merge | GitHub Action checks rituals 01, 03, 09 |
| 4. Review | Cross-review before ship | Founder1 reviews code PRs; guild members review content |
| 5. Ship | Amplify across platforms | Star Storm + Comment Swarm + cross-platform posting |

## Related Guild Repos

- [aicraftspeopleguild.github.io](https://github.com/aicraftspeopleguild/aicraftspeopleguild.github.io) — Guild website + member profiles
- [Guild Trend Engine (The Radar)](../guild_trend_engine.md) — Topic discovery engine
- [Guild Content Program](../guild_content_program.md) — 16-week content calendar

## Links

- [AI Craftsman Guild Website](https://aicraftspeopleguild.github.io)
- [YouTube Channel](#) — Coming soon
- [Arnaud's Article](https://dev.to/arnaud-pouppeville) — The pipeline this is based on

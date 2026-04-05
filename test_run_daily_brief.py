"""Tests for run_daily_brief.py — focus on non-fatal Discord and fatal empty topics."""
import importlib
import sys
import types
from unittest.mock import MagicMock, patch


# ---------------------------------------------------------------------------
# Helpers to import run_daily_brief without executing side-effectful imports
# ---------------------------------------------------------------------------

def _load_module():
    """Import run_daily_brief with heavy dependencies stubbed out."""
    # Build stub modules with the required attributes already set so that
    # `from <module> import <name>` succeeds at import time.
    stubs: dict[str, types.ModuleType] = {}

    def _stub(name: str, **attrs) -> types.ModuleType:
        mod = types.ModuleType(name)
        for k, v in attrs.items():
            setattr(mod, k, v)
        stubs[name] = mod
        return mod

    _stub("sources")
    _stub("sources.google_trends", scrape=MagicMock(return_value=[]))
    _stub("sources.reddit", scrape=MagicMock(return_value=[]))
    _stub("sources.hackernews", scrape=MagicMock(return_value=[]))
    _stub("sources.arxiv", scrape=MagicMock(return_value=[]))
    _stub("scoring")
    _stub("scoring.scorer", rank_topics=MagicMock(return_value=[]))
    _stub("output")
    _stub("output.brief",
          generate_brief=MagicMock(return_value="# Brief\n"),
          save_brief=MagicMock(return_value="output/briefs/2026-01-01.md"))
    _stub("deliver_brief", post_to_discord=MagicMock())
    _stub("publish_pages", build_site=MagicMock())
    # config stub: values must stay in sync with config.py WEIGHTS (sum = 1.0)
    _stub("config",
          WEIGHTS={"velocity": 0.35, "freshness": 0.25, "relevance": 0.20,
                   "volume": 0.15, "competition": 0.05},
          GUILD_EXPERTISE=["ai", "machine learning"],
          TOPIC_TYPES={},
          AI_KEYWORDS=["ai"],
          SUBREDDITS=[],
          ARXIV_FEEDS=[])

    for name, mod in stubs.items():
        sys.modules[name] = mod

    # Ensure the module is freshly loaded in case of prior imports
    sys.modules.pop("run_daily_brief", None)
    return importlib.import_module("run_daily_brief")


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

class TestPostToDiscordSafe:
    """_post_to_discord_safe must never raise or call sys.exit."""

    def test_success_prints_ok(self, capsys):
        mod = _load_module()
        mod.post_to_discord = MagicMock()
        mod._post_to_discord_safe("brief text", "https://discord.example/webhook")
        captured = capsys.readouterr()
        assert "Posted to Discord" in captured.out
        mod.post_to_discord.assert_called_once_with(
            "brief text", "https://discord.example/webhook"
        )

    def test_failure_warns_and_does_not_raise(self, capsys):
        import requests

        mod = _load_module()
        mod.post_to_discord = MagicMock(
            side_effect=requests.HTTPError("401 Unauthorized")
        )
        # Must not raise
        mod._post_to_discord_safe("brief text", "https://discord.example/webhook")
        captured = capsys.readouterr()
        assert "WARN" in captured.out
        assert "401 Unauthorized" in captured.out

    def test_generic_exception_warns_and_does_not_raise(self, capsys):
        mod = _load_module()
        mod.post_to_discord = MagicMock(side_effect=RuntimeError("boom"))
        mod._post_to_discord_safe("brief", "https://discord.example/webhook")
        captured = capsys.readouterr()
        assert "WARN" in captured.out


class TestMainExitsOnNoTopics:
    """main() must exit with code 1 when no ranked topics are produced."""

    def test_exits_nonzero_when_no_ranked_topics(self):
        mod = _load_module()

        # All scrapers return nothing; rank_topics returns empty list
        sys.modules["scoring.scorer"].rank_topics = MagicMock(return_value=[])

        import pytest
        with pytest.raises(SystemExit) as exc_info:
            mod.main()
        assert exc_info.value.code == 1


class TestMainDiscordFailureIsNonFatal:
    """main() must succeed (exit 0) even when Discord returns an error."""

    def test_exit_zero_on_discord_401(self, tmp_path, monkeypatch):
        import requests

        mod = _load_module()

        # Scrapers return one usable topic
        fake_topic = {
            "title": "AI test topic",
            "source": "hackernews",
            "score_raw": 100,
            "age_hours": 1,
            "engagement": 200,
        }
        for src in ("google_trends", "reddit", "hackernews", "arxiv"):
            sys.modules[f"sources.{src}"].scrape = MagicMock(return_value=[fake_topic])

        ranked = [{**fake_topic, "score": 0.9, "type": "technical"}]
        # Patch the name as bound in the module (from ... import rank_topics)
        mod.rank_topics = MagicMock(return_value=ranked)
        mod.generate_brief = MagicMock(return_value="# Brief\n")
        mod.save_brief = MagicMock(return_value=str(tmp_path / "2026-01-01.md"))

        # Discord raises 401
        mod.post_to_discord = MagicMock(
            side_effect=requests.HTTPError("401 Unauthorized")
        )
        mod.publish_pages.build_site = MagicMock()

        # Patch env and subprocess so git calls are no-ops.
        # subprocess.run returncode=1 is intentional here:
        #   - `git add` → returncode=0 (success)
        #   - `git diff --cached --quiet` → returncode=1 means there ARE staged changes
        #   - subsequent git commit/push → returncode=0 (success)
        # We use a side_effect list to handle each call in order.
        monkeypatch.setenv("DISCORD_WEBHOOK_URL", "https://discord.example/webhook")
        git_results = [
            MagicMock(returncode=0),  # git add
            MagicMock(returncode=1),  # git diff --cached --quiet (1 = changes staged)
            MagicMock(returncode=0),  # git commit
            MagicMock(returncode=0),  # git push
        ]
        with patch("subprocess.run", side_effect=git_results):
            # Should NOT raise SystemExit
            mod.main()  # raises if exit(1) is called

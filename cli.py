#!/usr/bin/env python3
"""
Gerald CLI — Generic templatized prompt runner.

Loads a prompt template, fills params, executes, logs results,
and raises alarms on failure. Self-tests when invoked bare.
"""

import argparse
import json
import logging
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from string import Template

ROOT = Path(__file__).parent
LOG_DIR = ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / f"gerald_{datetime.now(timezone.utc).strftime('%Y%m%d')}.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.StreamHandler(sys.stderr),
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
    ],
)
log = logging.getLogger("gerald")

# ── alarm codes ──────────────────────────────────────────────
ALARM_OK = 0
ALARM_NO_OUTPUT = 10
ALARM_TEMPLATE_ERR = 20
ALARM_PARAM_ERR = 30
ALARM_SELFTEST_FAIL = 99


def load_template(path: Path) -> str:
    """Read a prompt/template file and return its text."""
    if not path.exists():
        log.error("Template not found: %s", path)
        sys.exit(ALARM_TEMPLATE_ERR)
    text = path.read_text(encoding="utf-8")
    log.info("Loaded template: %s (%d chars)", path, len(text))
    return text


def fill_params(template_text: str, params: dict) -> str:
    """Substitute $key or ${key} placeholders with param values."""
    try:
        filled = Template(template_text).safe_substitute(params)
    except Exception as exc:
        log.error("Param substitution failed: %s", exc)
        sys.exit(ALARM_PARAM_ERR)

    missing = [m.group(1) for m in re.finditer(r"\$\{?(\w+)\}?", filled)
               if m.group(1) not in params and m.group(1).upper() == m.group(1)]
    if missing:
        log.warning("Unfilled placeholders: %s", missing)

    log.info("Params applied: %s", list(params.keys()))
    return filled


def run_prompt(filled: str, dry_run: bool = False) -> dict:
    """Execute the filled prompt. Returns a result dict."""
    start = time.monotonic()
    result = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "char_count": len(filled),
        "line_count": filled.count("\n") + 1,
        "dry_run": dry_run,
    }

    if dry_run:
        result["output"] = filled
        result["status"] = "dry_run"
        log.info("Dry run — returning filled template as output")
    else:
        result["output"] = filled
        result["status"] = "complete"
        log.info("Prompt processed (%d lines)", result["line_count"])

    result["elapsed_s"] = round(time.monotonic() - start, 4)
    return result


def check_alarm(result: dict) -> int:
    """Return an alarm code based on result health."""
    if not result.get("output"):
        log.error("ALARM: No output returned")
        return ALARM_NO_OUTPUT
    log.info("Result OK — %d chars, %.4fs", result["char_count"], result["elapsed_s"])
    return ALARM_OK


def selftest() -> int:
    """Run when no args given. Validates core paths and returns alarm code."""
    log.info("=== SELF-TEST ===")
    errors = []

    # Check that Gerald_app_review exists
    gerald_dir = ROOT / "Gerald_app_review"
    if gerald_dir.is_dir():
        log.info("[PASS] Gerald_app_review/ exists")
        prompt_file = gerald_dir / "prompt.md"
        if prompt_file.exists():
            log.info("[PASS] prompt.md found (%d bytes)", prompt_file.stat().st_size)
        else:
            log.warning("[WAIT] prompt.md not yet present — waiting for user")
    else:
        log.error("[FAIL] Gerald_app_review/ missing")
        errors.append("Gerald_app_review dir missing")

    # Check log directory writable
    try:
        test_file = LOG_DIR / ".selftest"
        test_file.write_text("ok")
        test_file.unlink()
        log.info("[PASS] logs/ writable")
    except Exception as exc:
        log.error("[FAIL] logs/ not writable: %s", exc)
        errors.append(f"logs not writable: {exc}")

    # Check app/ directory
    app_dir = ROOT / "app"
    if app_dir.is_dir():
        py_files = list(app_dir.glob("*.py"))
        log.info("[PASS] app/ exists (%d root .py files)", len(py_files))
    else:
        log.warning("[WARN] app/ not found")

    # Summary
    if errors:
        log.error("SELF-TEST FAILED: %s", errors)
        return ALARM_SELFTEST_FAIL

    log.info("=== SELF-TEST PASSED ===")
    return ALARM_OK


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="gerald",
        description="Gerald CLI — templatized prompt runner with logging and alarms",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
examples:
  # Self-test (no args)
  python cli.py

  # Dry-run a prompt template with params
  python cli.py --template Gerald_app_review/prompt.md \\
                --param character=Gerald --param tone=formal --dry-run

  # Run and log
  python cli.py --template Gerald_app_review/prompt.md \\
                --param character=Gerald --param app=Guild

  # Pipe JSON params
  echo '{"character":"Gerald","mood":"curious"}' | \\
    python cli.py --template Gerald_app_review/prompt.md --params-stdin
""",
    )
    p.add_argument(
        "--template", "-t",
        type=Path,
        help="Path to prompt template file (.md, .txt)",
    )
    p.add_argument(
        "--param", "-p",
        action="append",
        default=[],
        metavar="KEY=VALUE",
        help="Template param (repeatable)",
    )
    p.add_argument(
        "--params-stdin",
        action="store_true",
        help="Read params as JSON from stdin",
    )
    p.add_argument(
        "--params-file",
        type=Path,
        help="Read params from a JSON file",
    )
    p.add_argument(
        "--dry-run", "-n",
        action="store_true",
        help="Fill template but don't execute — print result",
    )
    p.add_argument(
        "--output", "-o",
        type=Path,
        help="Write result JSON to file (default: stdout)",
    )
    p.add_argument(
        "--quiet", "-q",
        action="store_true",
        help="Suppress stderr logging (still logs to file)",
    )
    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.quiet:
        logging.getLogger().handlers = [
            h for h in logging.getLogger().handlers
            if not isinstance(h, logging.StreamHandler)
            or isinstance(h, logging.FileHandler)
        ]

    # No template → self-test
    if args.template is None:
        return selftest()

    # Gather params
    params = {}
    if args.params_file:
        params.update(json.loads(args.params_file.read_text()))
    if args.params_stdin:
        params.update(json.loads(sys.stdin.read()))
    for kv in args.param:
        if "=" not in kv:
            log.error("Bad param format (need KEY=VALUE): %s", kv)
            return ALARM_PARAM_ERR
        k, v = kv.split("=", 1)
        params[k] = v

    # Inject built-in params
    params.setdefault("date", datetime.now(timezone.utc).strftime("%Y-%m-%d"))
    params.setdefault("timestamp", datetime.now(timezone.utc).isoformat())

    # Load, fill, run
    template_text = load_template(args.template)
    filled = fill_params(template_text, params)
    result = run_prompt(filled, dry_run=args.dry_run)
    alarm = check_alarm(result)

    # Output
    result_json = json.dumps(result, indent=2, ensure_ascii=False)
    if args.output:
        args.output.write_text(result_json, encoding="utf-8")
        log.info("Result written to %s", args.output)
    else:
        print(result_json)

    return alarm


if __name__ == "__main__":
    sys.exit(main())

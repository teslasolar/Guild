# Gerald CLI

Templatized prompt runner with logging, alarms, and self-testing.

## Quick Start

```bash
# Make executable
chmod +x cli.py

# Self-test (run with no args — checks paths, logs, returns alarm codes)
python cli.py
```

## Usage

### Run a prompt template with params

```bash
python cli.py \
  --template Gerald_app_review/prompt.md \
  --param character=Gerald \
  --param tone=direct \
  --param app=Guild
```

### Dry-run (fill template, print result, don't execute)

```bash
python cli.py -n \
  -t Gerald_app_review/prompt.md \
  -p character=Gerald \
  -p mood=curious
```

### Params from JSON file

```bash
echo '{"character":"Gerald","tone":"formal","scope":"full"}' > params.json
python cli.py -t Gerald_app_review/prompt.md --params-file params.json
```

### Params from stdin pipe

```bash
echo '{"character":"Gerald"}' | python cli.py -t Gerald_app_review/prompt.md --params-stdin
```

### Save output to file

```bash
python cli.py -t Gerald_app_review/prompt.md -p character=Gerald -o result.json
```

### Quiet mode (log to file only)

```bash
python cli.py -q -t Gerald_app_review/prompt.md -p character=Gerald
```

## Alarm Codes

| Code | Meaning |
|------|---------|
| `0` | OK |
| `10` | No output returned |
| `20` | Template file not found or unreadable |
| `30` | Param error (bad format or substitution failure) |
| `99` | Self-test failed |

Check after running:

```bash
python cli.py -t Gerald_app_review/prompt.md -p character=Gerald
echo "Exit code: $?"
```

## Template Format

Templates use `$variable` or `${variable}` placeholders:

```markdown
# Review by $character

Date: $date

Reviewing: $app with tone=$tone

$CUSTOM_SECTION
```

Built-in params injected automatically: `$date`, `$timestamp`.

## Logs

All runs log to `logs/gerald_YYYYMMDD.log` and stderr.

```bash
# Tail today's log
tail -f logs/gerald_$(date +%Y%m%d).log
```

## Self-Test

Running with no arguments checks:

- `Gerald_app_review/` directory exists
- `prompt.md` is present (warns if not yet)
- `logs/` directory is writable
- `app/` directory exists

```bash
python cli.py
# === SELF-TEST ===
# [PASS] Gerald_app_review/ exists
# [WAIT] prompt.md not yet present — waiting for user
# [PASS] logs/ writable
# [PASS] app/ exists (15 root .py files)
# === SELF-TEST PASSED ===
```

## Directory Layout

```
Guild/
├── cli.py                    # This CLI
├── README.md                 # This file
├── Gerald_app_review/        # Gerald's prompt workspace
│   └── prompt.md             # (you add this)
├── logs/                     # Auto-created run logs
└── app/                      # Full Guild application
```

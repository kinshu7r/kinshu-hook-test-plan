# Hook Test Plan

Compare three short hooks while holding the body, caption, and audience fixed.

## Run locally

Requires Python 3.10 or newer. No external packages or accounts are required.

```sh
python3 scripts/run.py example.json
python3 check.py
```

The command prints JSON to standard output. Use `example.json` as an input template and compare
its results with `expected.json`. Invalid input exits with code 2.

## Input and interpretation

Provide three different IDs and opening lines with integer seconds from 1 to 5. Enter three distinct, timezone-aware ISO 8601 timestamps and common body, caption and audience. The tool sorts timestamps and assigns variants in the input order. Review comparable impression and retention data before deciding on a winner.

## Use in Claude

Upload the matching ZIP as a custom skill, then enable it. Use the prompt in SKILL.md.

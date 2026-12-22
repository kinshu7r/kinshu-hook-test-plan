# Plan a three-hook Reels or Shorts test with Hook Test Plan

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

Get the skill ZIP from [Releases](https://github.com/kinshu7r/kinshu-hook-test-plan/releases), or open the [ZIP tracked in this repository](kinshu-hook-test-plan.zip) and use **Download raw file**. Upload the ZIP from Claude's **Plugins → Add → Upload plugin**, or **Customize → Skills** if that is the interface you see. Enable it and try the prompt in [SKILL.md](SKILL.md). See the [Claude upload guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## Test one property tour opening

1. Cut three opening clips for the same property tour. Keep the rest of the reel and its targeting consistent, and record any detail you deliberately vary.
2. Copy [example.json](example.json). Replace its opening lines and slots. Use three different posting times with explicit UTC offsets. The tool assigns the earliest slot to the first hook in the file.
3. Compare the same retention metric and reporting window for each variant. Note differences in distribution or posting day when interpreting the result. The command produces a schedule for review. Publication and choosing a winner require separate decisions.

## Example result

Run `python3 scripts/run.py example.json` from the repository root. The included sample produces this output.

```json
{
  "controls": {
    "body": "same-tour-v2",
    "caption": "Tour the property",
    "audience": "Florida agents"
  },
  "variants": [
    {
      "id": "A",
      "text": "Could you cut this in one take?",
      "seconds": 4,
      "slot": "2026-12-16T17:00:00-05:00"
    },
    {
      "id": "B",
      "text": "Watch the light change.",
      "seconds": 3,
      "slot": "2026-12-17T17:00:00-05:00"
    },
    {
      "id": "C",
      "text": "One room makes this house.",
      "seconds": 5,
      "slot": "2026-12-18T17:00:00-05:00"
    }
  ]
}
```

[Report a problem or propose a change](CONTRIBUTING.md)

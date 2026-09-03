---
name: strava
description: "Access and analyze your Strava training data through AI. Use this skill for ANY request involving your Strava activities, fitness trends, training load, readiness, gear, segments, or goal planning. Triggers on: my activities, how far did I run, training this week, fitness summary, Strava data, analyze my training, and all /strava commands."
argument-hint: "[activities|summary|trends|gear|segments|goals] <query>"
metadata:
  version: "1.0.0"
  mcp-server: "strava"
  mcp-url: "https://mcp.strava.com/mcp"
  transport: "http"
  auth: "OAuth (Strava account required)"
  access: "read-only"
---

# Strava -- Training Data Assistant

## Setup

The Strava MCP is a remote server at `https://mcp.strava.com/mcp`. It is configured
in `.claude/settings.json`. On first use, Claude Code will prompt you to authorize
via OAuth with your Strava account.

Requirements:
- Active Strava subscription (Summit or equivalent paid tier)
- Strava account authorization (one-time OAuth flow)

Run the setup check at any time:
```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/setup_strava_mcp.py --check
```

## What You Can Ask

The Strava MCP is **read-only**. It covers:

| Domain | Example questions |
|--------|------------------|
| **Activity history** | "Show my last 10 runs", "What did I do last week?" |
| **Fitness trends** | "How has my weekly mileage changed this month?", "Am I improving?" |
| **Readiness** | "Am I recovered enough to race this weekend?" |
| **Goal planning** | "Am I on track for my marathon goal?", "How many km left to hit 200 this month?" |
| **Cross-sport** | "Compare my cycling and running volume this year" |
| **Gear** | "How many km on my current shoes?", "Which bike did I use most?" |
| **Segments** | "What are my best segment times this year?" |

## Commands

| Command | What it does |
|---------|-------------|
| `/strava` | Interactive -- ask anything about your training |
| `/strava activities [N]` | List your last N activities (default: 10) |
| `/strava summary [week\|month\|year]` | Training volume summary for the period |
| `/strava trends` | Fitness and load trends over time |
| `/strava gear` | Gear mileage and usage report |
| `/strava goals` | Progress toward your active Strava goals |
| `/strava setup` | Check MCP connection and authorization status |

## Response Format

After answering a training query, always provide:
1. **The data used** -- which activities/date range were analyzed
2. **Key insights** -- 2-3 concrete takeaways from the data
3. **Suggestions** -- optional next question or follow-up analysis

## Limitations

- Read-only: cannot create, edit, or delete activities
- Requires paid Strava subscription
- Data is scoped to the authenticated athlete only
- Activity detail depth depends on Strava's MCP API surface

## Troubleshooting

| Issue | Resolution |
|-------|-----------|
| MCP not connecting | Run `/strava setup` to verify configuration |
| Auth expired | Re-authorize via OAuth when prompted |
| No data returned | Confirm your Strava account has activities |
| Subscription error | Upgrade to a paid Strava plan |

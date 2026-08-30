# Multi-Agent OpenClaw Setup Skill

An OpenClaw skill for planning, configuring, and verifying multiple isolated
agents on one gateway. Live routing and credential changes remain explicit,
reviewed actions.

## What This Covers

- Creating new agents with `openclaw agents add`
- Setting up agent workspaces (AGENTS.md, SOUL.md, IDENTITY.md)
- Creating dedicated Telegram bots per agent via BotFather
- Configuring channel routing and bindings
- Understanding workspace isolation, shared skills, and session stores
- Inter-agent communication
- Per-agent model selection, sandbox, and tool restrictions
- Common multi-agent patterns and troubleshooting

## Installation

```bash
./install-skill.sh \
  --skill multi-openclaw-agents \
  --platform openclaw \
  --dry-run
```

Run the same command without `--dry-run` after reviewing the destination.

## Usage

Once installed, the skill is automatically available to your OpenClaw agent. Ask your agent:

- "Help me create a new agent"
- "How do I set up a separate Telegram bot for my content agent?"
- "Explain how workspace isolation works"
- "Walk me through multi-agent routing"

The agent will use the skill's reference docs to provide accurate, step-by-step guidance.

## Skill Contents

```
multi-openclaw-agents/
├── SKILL.md                              # Safety contract and reference router
├── README.md                             # This file
└── docs/
    ├── telegram-multi-bot-setup.md       # Dedicated Telegram multi-bot guide
    ├── workspace-architecture.md         # Workspace and directory structure
    └── routing-and-bindings.md           # Routing precedence and binding config
```

## Requirements

- OpenClaw CLI installed separately with user approval
- At least one agent configured (default `main` agent)

## Validated Against

- OpenClaw v2026.2.26
- Always re-check commands against the installed version's `--help`
- Configuration patterns sourced from official OpenClaw documentation

## License

MIT

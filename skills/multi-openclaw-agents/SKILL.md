---
name: multi-openclaw-agents
description: Plan and configure multiple isolated agents in one OpenClaw gateway. Use when the user explicitly wants additional agents, per-agent workspaces, channel/account routing, or separate Telegram bots; do not use for ordinary single-agent configuration, generic channel setup, or unapproved credential and live-routing changes.
metadata:
  {
    "openclaw":
      {
        "emoji": "🤖",
        "requires": { "bins": ["openclaw"] },
      },
  }
---

# Multi-Agent OpenClaw

Design and change multi-agent OpenClaw setups deliberately. Work from the
installed CLI's current help and the user's actual configuration; examples in
references are patterns, not authorization to mutate live routing.

## Mandatory Safety Contract

- Confirm the gateway, agent IDs, workspaces, accounts/channels, peers, and
  routing outcome before changing anything.
- Read and summarize current agents, bindings, and channel accounts first.
- Back up the exact configuration file before an approved edit and keep a
  rollback path. Never overwrite unrelated user changes.
- Never print, copy between agents, commit, or place bot/model credentials in
  command arguments. Use an interactive or documented credential mechanism.
- Agent workspaces, state directories, sessions, and auth profiles are separate
  security boundaries. Do not merge or share them implicitly.
- Creating a Telegram bot, changing privacy mode, adding a channel account,
  enabling inter-agent communication, and activating a binding are separate
  actions requiring explicit authorization.
- Test with a non-sensitive message and a narrow allowlist before production.

## Read-only Preflight

Inspect the installed version and exact commands before proposing changes:

```bash
openclaw --version
openclaw agents --help
openclaw agents list
openclaw channels --help
```

If a command differs in the installed version, follow its help output. Do not
install or upgrade OpenClaw without separate approval.

## Plan First

Prepare a table for user review:

| Field | Required decision |
| --- | --- |
| Agent ID | Stable, unique, non-secret identifier |
| Purpose | Clear boundary that justifies another agent |
| Workspace | Dedicated path and files it may access |
| State/auth | Separate state directory and least-privilege credentials |
| Model/tools | Minimum capabilities required |
| Binding | Exact channel, account, and optional peer match |
| Fallback | Which agent receives unmatched traffic |
| Rollback | Binding/config change to revert |

Check for overlapping bindings and ambiguous fallbacks before asking to apply
the plan.

## Reference Router

Load only what the current task needs:

- Workspace, state, session, and skill isolation:
  [workspace architecture](docs/workspace-architecture.md)
- Binding precedence and conflict analysis:
  [routing and bindings](docs/routing-and-bindings.md)
- Separate Telegram bot accounts and access controls:
  [Telegram multi-bot setup](docs/telegram-multi-bot-setup.md)

## Apply and Verify

1. Show the exact proposed command or minimal config diff.
2. Confirm the mutation and its live target.
3. Apply one logical change at a time using the installed CLI's documented
   syntax.
4. Re-list agents/bindings and compare them to the approved plan.
5. Send one non-sensitive test message through each new route.
6. Report observed routing and any rollback performed; do not claim success from
   configuration alone.

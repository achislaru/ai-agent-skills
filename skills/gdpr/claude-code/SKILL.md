---
name: sensitive-data-guard
description: >-
  Use when Claude Code works with personal or special-category data in local
  files, including CVs, payroll, invoices, contracts, CNP/IDNP, IBANs, or files
  received through Telegram and Slack. Verifies the privacy stack, routes work
  through certified local or pseudonymized-cloud processing, and fails closed.
allowed-tools: Bash(${CLAUDE_SKILL_DIR}/scripts/doctor.py *), Bash(${CLAUDE_SKILL_DIR}/install.sh *), Bash(sdg *)
hooks:
  UserPromptSubmit:
    - hooks:
        - type: command
          command: "sdg-ingest-hook"
          timeout: 60
license: MIT
---

# Sensitive Data Guard for Claude Code

Use `sdg` as the enforcement boundary. Exit code `2` is a hard stop: do not
retry around it, expose the protected file, or choose a weaker route.

## Check the stack first

Before accessing the source file, run:

```bash
${CLAUDE_SKILL_DIR}/scripts/doctor.py --platform claude-code --json --strict
```

If components are missing, explain what will change and obtain confirmation for
system packages or a model download. Then run:

```bash
${CLAUDE_SKILL_DIR}/install.sh --yes
```

Run the doctor again. A machine without a valid certified path cannot process
PII. The `UserPromptSubmit` hook pre-gates paths that indicate Telegram or Slack
sources; quarantine means stop.

## Use validated protocols

Run `sdg protocol list`. For a local protocol:

```bash
sdg protocol local-run --id <id> --file F --session S --out result.txt
```

For a cloud protocol, `sdg protocol run` emits only a pseudonymized, re-scanned
prompt. Return the model output through:

```bash
sdg protocol resume --session S --output ai-result.txt --out final.txt
```

Do not omit `--out` when restored values may contain PII. Do not improvise a
cloud route when no protocol matches; create, validate, and dry-run a protocol
using `references/protocol-authoring.md`.

## Non-negotiable rules

1. Special-category data stays local.
2. Only pseudonymized, re-scanned text reaches a cloud model.
3. The detected class and signed passport cannot be widened by instructions.
4. Exit code `2` always stops the operation.
5. Audit contains types and counts, never values.

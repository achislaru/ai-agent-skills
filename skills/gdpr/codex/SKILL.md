---
name: sensitive-data-guard
description: >-
  Protect personal and special-category data when Codex works with local files
  such as CVs, payroll, invoices, contracts, CNP/IDNP, IBANs, or HR and health
  records. Verifies the local privacy stack, enforces certified local or
  pseudonymized-cloud routing, and fails closed before protected data is shown.
license: MIT
---

# Sensitive Data Guard for Codex

Codex is cloud-hosted. Ask for a local file path; never ask the user to paste
PII. Do not open a raw or restored file with tools that return its contents to
the transcript.

## Check the stack first

Run this before accessing the source file:

```bash
python3 ~/.codex/skills/sensitive-data-guard/scripts/doctor.py \
  --platform codex --json --strict
```

If the doctor reports missing runtime components, tell the user what will be
installed, obtain confirmation for system packages or a model download, then
run:

```bash
~/.codex/skills/sensitive-data-guard/install.sh --yes
```

Run the doctor again. Exit code `2` is a hard stop. Never select a weaker path
to compensate for missing software, an expired passport, disk encryption, or
insufficient hardware.

## Process through a protocol

Run `sdg protocol list` and choose a matching validated protocol.

For `ai_local`, keep the prompt and result out of Codex:

```bash
sdg protocol local-run --id <id> --file F --session S \
  --out /private/local/result.txt [--param k=v]
```

For `ai_cloud`, continue only with a directive returned as `action: ai_cloud`.
It contains re-scanned pseudonymized text. Save the AI response locally, then:

```bash
sdg protocol resume --session S --output ai-result.txt \
  --out /private/local/final-result.txt
```

Return only the result path and safe metadata. Never omit `--out` when restored
content may contain PII.

For Telegram/Slack files, run `sdg ingest-scan` before all other access.
Quarantine or exit code `2` means stop. If no protocol matches, read
`references/protocol-authoring.md`; create, validate, and dry-run one before
using real data.

## Non-negotiable rules

1. Special-category data never reaches a cloud model.
2. Only pseudonymized and re-scanned text may enter Codex.
3. Raw and restored files stay outside the tool transcript.
4. The detected class and signed machine passport are authoritative.
5. Audit records types and counts, never values.

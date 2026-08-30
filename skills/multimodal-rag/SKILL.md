---
name: multimodal-rag
description: Index and retrieve authorized local files with ChromaDB and remote Gemini processing. Use when the user explicitly wants multimodal RAG over a bounded file set and accepts transmission to Google; do not use for fully offline processing, prohibited content, automatic background ingestion, or an unspecified collection.
---

# Multimodal RAG

This skill stores its vector database locally, but Gemini embedding and media
description transmit selected content to Google. Never describe it as fully
local or offline.

## Mandatory Safety Contract

- Confirm the exact files/directories, collection, supported types, processing
  basis, expected cost, and permission to send their content to Google.
- Exclude secrets, personal/regulated data, confidential client material, and
  copyrighted media unless the user has an appropriate right and processing
  basis.
- Start with a small synthetic or non-sensitive sample. Review extracted text,
  paths, collection, and cost before expanding scope.
- Ingestion, deletion, reset, dependency installation, and persistent agent
  configuration are separate actions. A query request authorizes none of them.
- Do not add automatic/proactive ingestion. Even a standing workflow must have
  an explicit collection, allowed path boundary, file/type cap, and stop rule.
- Keep `GEMINI_API_KEY` only in the runtime environment or an external credential
  store. Never put it in config, command arguments, logs, prompts, or files.
- Use only the isolated `~/.mmrag/venv`; never upgrade global packages or install
  FFmpeg automatically.

## Workflow Router

Read [setup and operations](references/setup-and-operations.md) only for the
specific procedure requested:

- setup or dependency verification;
- collection planning and a bounded ingest;
- query and result interpretation;
- status, usage, deletion, or reset;
- optional project instructions requested by the user.

The reference contains detailed command variants. The safety contract above
overrides any legacy example that implies automatic ingestion or an unreviewed
write.

## Safe Execution Pattern

1. Resolve the installed skill root; keep runtime state under `~/.mmrag` and
   output in the user's workspace, never inside the installed skill.
2. Explain that setup creates/updates non-secret state under `~/.mmrag` and
   removes any legacy persisted API key. After approval, run it without
   `--install-deps` to inspect the isolated environment. Dependency installation
   through `--install-deps` needs a separate approval.
3. Confirm `GEMINI_API_KEY` is available without displaying it.
4. Inspect the candidate file list locally and show exclusions, count, total
   size, collection, and estimated remote processing.
5. After approval, ingest the bounded selection. Stop on access controls,
   unexpected types, budget limits, or partial provider failures.
6. Verify collection status and test with a narrow query. Distinguish retrieved
   text from model inference and cite source paths/chunks.

## Mutating Operations

Before deleting a source, resetting a collection, overwriting persistent
instructions, or widening an ingestion scope, show the exact target and impact
and obtain immediate confirmation. Prefer a recoverable backup before reset.

## Completion

Report the local collection, files attempted/ingested/skipped/failed, remote
service used, estimated usage/cost, query quality, source paths, and any partial
state. Never claim that content stayed local.

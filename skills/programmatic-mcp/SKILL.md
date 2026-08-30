---
name: programmatic-mcp
description: Design a bounded script that calls an already configured MCP server directly. Use when the user explicitly wants repeatable MCP discovery, testing, batching, or a multi-tool pipeline; do not use for a one-off interactive tool call, to bypass an approval boundary, or when server credentials and side effects are not understood.
---

# Programmatic MCP

Build direct MCP clients only when the benefit of repeatable code outweighs the
loss of the agent's per-call reasoning and confirmation layer.

## Mandatory Safety Boundary

- Confirm the exact server process/URL, transport, account, tools, arguments,
  accessible resources, credentials, and side effects.
- Never treat programmatic access as permission to bypass a platform, server,
  connector, or user approval boundary.
- Default to a named read-only tool allowlist, a small batch limit, no retries on
  writes, and a fail-closed response-schema check.
- Require fresh confirmation before generating or running code that sends
  messages, writes/deletes data, changes permissions, deploys, purchases, or
  transmits sensitive content.
- Do not print MCP configuration objects or environment values. Read only the
  selected server entry and redact secrets from logs and errors.
- Do not use package-manager auto-install flags such as `npx -y` without
  separate dependency-install approval. Prefer a locked isolated environment.
- Keep generated code and output in the user's workspace, outside the installed
  skill directory.

## Workflow

### 1. Define the contract

Record:

- server and transport;
- approved tools and whether each is read-only or mutating;
- input schema and validation rules;
- maximum calls, concurrency, timeout, and retry policy;
- data classification and log redaction;
- stop conditions and expected result schema.

If any side effect is ambiguous, stop and inspect the server/tool documentation
or use the normal interactive MCP integration.

### 2. Inspect without exposing secrets

Ask before reading MCP configuration. Locate only the selected entry, report
its executable/transport and non-secret arguments, and say which credential
names are required without revealing values. Verify that the configured server
binary already exists; do not start an unreviewed package installer.

### 3. Discover tools read-only

Use the installed MCP SDK and a reviewed copy of `scripts/discover_tools.py`, or
implement the initialize + `list_tools` sequence described in
[client patterns](references/client-patterns.md). Discovery does not authorize a
tool call. Compare returned schemas to the proposed allowlist.

### 4. Implement one safe call

Start with a harmless read against disposable or non-sensitive data. Validate
arguments before connecting, check MCP-level error results, cap output, close
the transport in `finally`/an async context, and redact server messages before
logging them.

The bundled `scripts/call_tool.py` and `scripts/call_tool.js` are starting
templates, not pre-authorized commands. Do not pass secrets in their JSON
command-line argument; adapt them to a protected file, stdin, or credential
provider for sensitive inputs.

### 5. Add batching only after verification

For each iteration enforce the allowlist and call cap. Stop on an unexpected
schema, authorization error, rate limit, partial write, or result that would
change the next call's scope. Never feed untrusted tool output into a shell,
SQL, template, or second tool without validation.

### 6. Review and run

Show the user the code, exact server, tool allowlist, maximum calls, and possible
side effects. Dependency installation and execution are separate approvals.
After an approved run, report attempted/succeeded/failed counts and uncertain
partial effects; do not retry mutations automatically.

## Bundled Resources

- [Client lifecycle and pipeline patterns](references/client-patterns.md)
- `scripts/discover_tools.py` — tool/schema discovery template
- `scripts/call_tool.py` and `scripts/call_tool.js` — one-call templates
- `scripts/chain_tools.py` — filesystem-only demonstration that must be adapted
  and bounded before use

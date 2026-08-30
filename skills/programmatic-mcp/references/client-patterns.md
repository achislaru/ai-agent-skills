# MCP Client Patterns

## Lifecycle

1. Resolve an already installed server executable or reviewed HTTP endpoint.
2. Build transport parameters without logging credentials.
3. Open the transport and client session in a scoped context.
4. Initialize, list tools, and compare names/schemas with the allowlist.
5. Validate one call's arguments against the discovered schema.
6. Call the tool, check both transport exceptions and MCP error results, and
   validate/cap returned content.
7. Close the client and transport even on cancellation or error.

## Batch Invariants

Enforce before every call:

- tool name is in the reviewed allowlist;
- argument object matches the expected schema and resource scope;
- total and per-tool call limits are not exceeded;
- a previous partial failure has not made the next call unsafe;
- untrusted output is parsed as data and never evaluated as code.

Use bounded exponential backoff only for documented idempotent reads. Writes
need an idempotency mechanism and explicit retry policy; otherwise stop and
report uncertainty.

## Cross-server Pipelines

Treat transfer from server A to server B as a new disclosure. Confirm that the
second service may receive the selected fields, strip unnecessary data, and
validate the intermediate schema. Never forward credentials, raw configuration,
or unrestricted tool output.

## Logging

Log timestamps, server/tool aliases, call indices, duration, and success/error
categories. Do not log tokens, cookies, full prompts, private document bodies,
or raw provider errors that may echo secrets. Store logs in the user's chosen
workspace with an appropriate retention policy.

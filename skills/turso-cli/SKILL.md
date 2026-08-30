---
name: turso-cli
description: Use when Turso databases, groups, replicas, or SQL access must be inspected or managed through turso. Do not use for a local SQLite file, another database provider, or credential creation in agent-visible output.
---

# Turso CLI

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Official CLI for Turso. Manage libSQL/SQLite databases at the edge with global replication.

- **Official repo:** https://github.com/tursodatabase/turso-cli
- **Docs:** https://docs.turso.tech/cli

## Authentication

```bash
turso auth login                          # Credentialed browser login
turso auth whoami                         # Check current user
```

## Common Commands

### Databases
```bash
turso db create my-db                     # Create database
turso db create my-db --group default     # Create in specific group
turso db list                             # List databases
turso db show my-db                       # Show database details (URL, regions)
turso db destroy my-db                    # Delete database
turso db shell my-db                      # Interactive SQL shell
turso db shell my-db "SELECT * FROM users LIMIT 10"  # Run query directly
```

### Tokens
```bash
turso db tokens invalidate my-db          # Invalidate all tokens
# Create tokens only in a trusted user terminal and store output directly in a secret manager.
```

### Groups
```bash
turso group create my-group               # Create group
turso group list                          # List groups
turso group locations add my-group lax    # Add region to group
turso group locations list my-group       # List group regions
```

### Replication
```bash
turso db replicate my-db lax              # Add replica in region
turso db show my-db --instance-urls       # Show all replica URLs
```

## Agent Best Practices

- Use `turso db shell` for quick queries and debugging
- If an application needs a database token, require an expiry and have the user create and store it outside agent-visible output
- Use groups to manage replication strategy for multiple databases
- Use `turso db show` to get the connection URL for application config
- Use `--json` flag where available for machine-readable output
- Prefer creating databases in groups for consistent replication

## Example Workflows

### Create database and get connection info
```bash
turso db create my-app-db
turso db show my-app-db  # Get URL
# Create any required token separately in a trusted user terminal.
```

### Run a migration
```bash
turso db shell my-db < migrations/001_create_tables.sql
```

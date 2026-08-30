---
name: planetscale-cli
description: Use when PlanetScale databases, branches, deploy requests, or regions must be inspected or managed through pscale. Do not use for local MySQL administration or another database provider.
---

# PlanetScale CLI (pscale)

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Official CLI for PlanetScale. Manage MySQL databases with git-like branching and non-blocking schema changes.

- **Official repo:** https://github.com/planetscale/cli
- **Docs:** https://planetscale.com/docs/reference/planetscale-cli

## Authentication

```bash
pscale auth login                         # Credentialed browser login
pscale org list                           # List organizations
pscale org switch my-org                  # Switch organization
```

## Common Commands

### Databases
```bash
pscale database create my-db --region us-east
pscale database list
pscale database show my-db
pscale database delete my-db
```

### Branches
```bash
pscale branch create my-db feature-branch
pscale branch list my-db
pscale branch show my-db feature-branch
pscale branch delete my-db feature-branch
pscale branch diff my-db feature-branch   # Show schema diff
pscale branch schema my-db main           # Show branch schema
```

### Deploy Requests (like PRs for schema changes)
```bash
pscale deploy-request create my-db feature-branch
pscale deploy-request list my-db
pscale deploy-request show my-db 1
pscale deploy-request diff my-db 1        # Show schema changes
pscale deploy-request deploy my-db 1      # Apply changes to main
pscale deploy-request close my-db 1       # Close without deploying
```

### Shell and Connections
```bash
pscale shell my-db main                   # MySQL shell on main branch
pscale shell my-db feature-branch         # Shell on feature branch
pscale connect my-db main --port 3306     # Proxy connection (for apps)
```

### Passwords (connection strings)
```bash
pscale password list my-db main
pscale password delete my-db main PASSWORD_ID
# Create passwords only in a trusted user terminal and store returned credentials directly.
```

## Agent Best Practices

- Always make schema changes on branches, never directly on main
- Use deploy requests to review schema changes before applying
- Use `pscale shell` for quick queries and debugging
- Use `pscale connect` to create a local proxy for application connections
- Use `pscale branch diff` to verify schema changes before creating deploy requests
- Use `--format json` for machine-readable output

## Example Workflows

### Schema change workflow
```bash
pscale branch create my-db add-profiles
pscale shell my-db add-profiles
# CREATE TABLE profiles (id INT PRIMARY KEY AUTO_INCREMENT, ...);
pscale branch diff my-db add-profiles
pscale deploy-request create my-db add-profiles
pscale deploy-request deploy my-db 1
```

### Connect app to database locally
```bash
pscale connect my-db main --port 3306 &
# App connects to localhost:3306
```

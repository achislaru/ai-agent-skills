---
name: railway-cli
description: Use when a Railway project, service, variable, log stream, or deployment must be inspected or managed through railway. Do not use for another hosting provider or deploy without an explicit project and environment target.
---

# Railway CLI

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Official CLI for Railway. Deploy apps, manage services, databases, and environment variables.

- **Official repo:** https://github.com/railwayapp/cli
- **Docs:** https://docs.railway.app/reference/cli-api

## Authentication

```bash
railway login             # Credentialed browser login
railway whoami            # Check current user
```

## Common Commands

### Projects
```bash
railway init                  # Create new project
railway link                  # Link to existing project
railway status                # Show current project/environment
railway list                  # List all projects
```

### Deployments
```bash
railway up                    # Deploy current directory
railway up --detach           # Deploy without following logs
railway logs                  # View service logs
railway logs --follow         # Stream logs in real-time
```

### Environment Variables
```bash
railway variables set LOG_LEVEL=info      # Non-secret example only
railway variables delete KEY
```

Listing variables may reveal secret values. Inspect them only in a trusted user
terminal or provider console, never in agent-visible output.

### Services
```bash
railway service               # Select active service
railway add                   # Add a new service (database, etc.)
railway domain                # Generate a domain for the service
```

### Shell
```bash
railway shell                 # Open shell with Railway env vars loaded
railway run <command>         # Run command with Railway env vars
```

## Agent Best Practices

- Use `railway run` to execute commands with the project's env vars injected
- Check `railway status` to confirm you're linked to the correct project/environment
- Use `railway logs --follow` for debugging deployment issues
- Treat injected project variables as credentials unless their values are known to be non-secret
- Deploy with `railway up --detach` for non-blocking deploys

## Example Workflows

### Deploy and check logs
```bash
railway up --detach
railway logs --num 50
```

### Run database migration with Railway env vars
```bash
railway run npx prisma migrate deploy
```

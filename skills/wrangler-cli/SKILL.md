---
name: wrangler-cli
description: Use when Cloudflare Workers, KV, R2, D1, or related deployments must be handled through wrangler. Do not use for general Cloudflare account administration or deploy without an explicit account and environment.
---

# Wrangler (Cloudflare Workers CLI)

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Official CLI for Cloudflare Workers. Build and deploy edge functions, manage KV, R2, D1, and Queues.

- **Official repo:** https://github.com/cloudflare/workers-sdk
- **Docs:** https://developers.cloudflare.com/workers/wrangler/

## Authentication

```bash
npx wrangler login                        # Credentialed browser OAuth
npx wrangler whoami                       # Check current user
# Or set CLOUDFLARE_API_TOKEN env var
```

## Common Commands

### Development
```bash
npx wrangler init my-worker               # Create new worker
npx wrangler dev                           # Start local dev server
npx wrangler dev --local                   # Fully local (no Cloudflare)
npx wrangler dev --port 8787              # Custom port
```

### Deployments
```bash
npx wrangler deploy                        # Deploy worker
npx wrangler deploy --env staging          # Deploy to environment
npx wrangler deployments list              # List deployments
npx wrangler rollback                      # Rollback deployment
npx wrangler tail                          # Live tail logs
```

### KV Store
```bash
npx wrangler kv namespace list
npx wrangler kv namespace create MY_KV
npx wrangler kv key put --namespace-id ID "key" "value"
npx wrangler kv key get --namespace-id ID "key"
npx wrangler kv key list --namespace-id ID
npx wrangler kv key delete --namespace-id ID "key"
```

### R2 (Object Storage)
```bash
npx wrangler r2 bucket list
npx wrangler r2 bucket create my-bucket
npx wrangler r2 object put my-bucket/file.txt --file=./file.txt
npx wrangler r2 object get my-bucket/file.txt
```

### D1 (SQLite Database)
```bash
npx wrangler d1 create my-db
npx wrangler d1 list
npx wrangler d1 execute my-db --command "SELECT * FROM users LIMIT 10"
npx wrangler d1 execute my-db --file ./schema.sql
npx wrangler d1 migrations create my-db add_users
npx wrangler d1 migrations apply my-db
```

### Secrets
```bash
npx wrangler secret list
npx wrangler secret delete SECRET_NAME
# Set values only in a trusted user terminal; never enter them into agent-visible output.
```

## Agent Best Practices

- Use `npx wrangler` to always use the project-local version
- Use `wrangler dev --local` for fast iteration without Cloudflare calls
- Use `wrangler tail` to debug production issues in real-time
- Use `wrangler d1 execute` for quick database queries
- Set secrets before deploying - they persist across deployments
- Use `--env` flag to manage staging/production environments

## Example Workflows

### Create and deploy a worker
```bash
npx wrangler init my-api
cd my-api
npx wrangler dev  # Test locally
npx wrangler deploy
```

### Query D1 database
```bash
npx wrangler d1 execute my-db --command "SELECT COUNT(*) FROM users" --json
```

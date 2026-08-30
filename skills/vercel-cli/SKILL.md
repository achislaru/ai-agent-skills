---
name: vercel-cli
description: Use when a Vercel project, deployment, environment, or domain must be inspected or managed through vercel. Do not use for another hosting provider or deploy without an explicit project, team, and environment target.
---

# Vercel CLI

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Official CLI for Vercel. Deploy frontend apps, manage env vars, domains, and inspect builds.

- **Official repo:** https://github.com/vercel/vercel
- **Docs:** https://vercel.com/docs/cli

## Authentication

```bash
vercel login              # Credentialed interactive login
vercel whoami             # Check current user
```

## Common Commands

### Deployments
```bash
vercel                        # Deploy current directory (preview)
vercel --prod                 # Deploy to production
vercel deploy --prebuilt      # Deploy pre-built output
vercel ls                     # List recent deployments
vercel inspect <url>          # Inspect a deployment
vercel logs <url>             # View deployment logs
vercel redeploy               # Redeploy latest
vercel rollback               # Rollback to previous production deployment
```

### Environment Variables
```bash
vercel env ls                          # List all env vars
vercel env add SECRET_KEY production   # Add env var (interactive value input)
vercel env rm SECRET_KEY production    # Remove env var
vercel env pull .env.local             # Materializes secrets; require explicit need and keep out of VCS
```

### Domains
```bash
vercel domains ls                    # List domains
vercel domains add example.com       # Add domain
vercel domains inspect example.com   # Inspect domain config
```

### Projects
```bash
vercel project ls                # List projects
vercel link                      # Link local dir to Vercel project
vercel project rm my-project     # Remove project
```

## Agent Best Practices

- Use `vercel --confirm` to skip interactive prompts in automated flows
- Pull environment values only when the task requires them; keep the file out of version control and restrict its access
- Check deployment status with `vercel inspect` after deploying
- Use `vercel --prod` explicitly for production deploys (default is preview)
- Pipe `vercel ls --json` through jq for structured output

## Example Workflows

### Deploy and get URL
```bash
URL=$(vercel --confirm --prod 2>&1 | tail -1)
echo "Deployed to: $URL"
```

### Check deployment status
```bash
vercel ls --json | jq '.[0] | {url, state, created}'
```

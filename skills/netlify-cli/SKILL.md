---
name: netlify-cli
description: Use when a Netlify site, function, environment, or deployment must be inspected or managed through netlify. Do not use for another hosting provider or deploy without an explicit site and team target.
---

# Netlify CLI

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Official CLI for Netlify. Deploy sites, manage functions, env vars, and forms.

- **Official repo:** https://github.com/netlify/cli
- **Docs:** https://docs.netlify.com/cli/get-started/

## Authentication

```bash
netlify login                             # Credentialed browser login
netlify status                            # Check auth and linked site
```

## Common Commands

### Deployments
```bash
netlify deploy                            # Deploy draft
netlify deploy --prod                     # Deploy to production
netlify deploy --dir=./dist               # Deploy specific directory
netlify deploy --build                    # Build then deploy
netlify watch                             # Watch for deploy completion
```

### Sites
```bash
netlify sites:list                        # List all sites
netlify sites:create --name my-site       # Create new site
netlify link                              # Link to existing site
netlify unlink                            # Unlink current directory
netlify open                              # Open site in browser
netlify open:admin                        # Open admin panel
```

### Dev Server
```bash
netlify dev                               # Start local dev server
netlify dev --port 8888                   # Custom port
netlify dev --live                        # Share via live tunnel
```

### Environment Variables
```bash
netlify env:set KEY value
netlify env:get KEY
netlify env:unset KEY
netlify env:list
netlify env:import .env                   # Import from file
```

### Functions
```bash
netlify functions:create my-func          # Scaffold new function
netlify functions:serve                   # Serve functions locally
netlify functions:invoke my-func          # Invoke locally
netlify functions:list                    # List deployed functions
```

## Agent Best Practices

- Use `netlify deploy` (without --prod) first to get a preview URL
- Use `netlify dev` for local development with serverless functions
- Use `--json` flag for machine-readable output
- Check `netlify status` to confirm linked site before deploying
- Use `netlify env:import .env` to sync environment from file
- Use `--dir` flag to explicitly specify the build output directory

## Example Workflows

### Deploy and preview
```bash
URL=$(netlify deploy --dir=./dist --json | jq -r '.deploy_url')
echo "Preview: $URL"
```

### Deploy to production
```bash
netlify deploy --prod --dir=./dist
```

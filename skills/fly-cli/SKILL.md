---
name: fly-cli
description: Use when a Fly.io app, machine, volume, region, or deployment must be managed through fly. Do not use for another hosting provider or expose and deploy services without an explicit app and organization target.
---

# Fly.io CLI (flyctl / fly)

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Command-line interface for Fly.io apps, machines, volumes, regions, and deployments.

- **Official repo:** https://github.com/superfly/flyctl
- **Docs:** https://fly.io/docs/flyctl/

## Authentication

```bash
fly auth login                            # Credentialed browser login
fly auth whoami                           # Check current user
```

## Common Commands

### Apps
```bash
fly launch                                # Create and configure new app
fly deploy                                # Deploy current directory
fly deploy --image my-registry/my-app:v1  # Deploy specific image
fly apps list
fly status                                # Current app status
fly open                                  # Open app in browser
```

### Machines
```bash
fly machine list
fly machine start MACHINE_ID
fly machine stop MACHINE_ID
fly machine restart MACHINE_ID
fly machine status MACHINE_ID
```

### Scaling
```bash
fly scale count 3                         # Set instance count
fly scale vm shared-cpu-1x                # Change VM size
fly scale memory 512                      # Set memory (MB)
fly scale show                            # Show current scale
fly regions add ord                       # Add region
fly regions list                          # List regions
```

### Secrets
```bash
fly secrets list
fly secrets unset DATABASE_URL
# Set new values only in a trusted user terminal; never place them in agent-visible argv.
```

### Logs and SSH
```bash
fly logs                                  # Stream logs
fly ssh console                           # SSH into running machine
fly ssh console -C "ls /app"              # Run command via SSH
```

### Databases
```bash
fly postgres create                       # Create managed Postgres
fly postgres list
fly postgres connect -a my-db             # Connect to Postgres
```

### Volumes
```bash
fly volumes create my_data --size 10      # Create 10GB volume
fly volumes list
```

## Agent Best Practices

- Use `fly status` to check app health and deployment status
- Use `fly deploy --strategy rolling` for zero-downtime deploys
- Use `fly logs` to debug issues after deployment
- Setting secrets can trigger a redeploy; have the user supply values outside agent-visible context
- Use `fly ssh console -C "command"` for one-off remote commands
- Use `fly scale count` to manage instance count per region

## Example Workflows

### Deploy and verify
```bash
fly deploy
fly status
fly logs --instance INSTANCE_ID
```

### Scale to multiple regions
```bash
fly regions add lax ord ams
fly scale count 2
```

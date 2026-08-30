---
name: ngrok-cli
description: Use when the user explicitly wants an ngrok tunnel for a local service, webhook, or bounded test. Do not use for production hosting, persistent private networking, or public exposure without an approved port and audience.
---

# ngrok

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Secure tunneling to localhost. Expose local servers to the internet for webhooks, demos, and testing.

- **Official site:** https://ngrok.com
- **Docs:** https://ngrok.com/docs

## Authentication

Configure the ngrok account in a trusted user terminal or provider console.
Do not paste an authtoken into an agent-visible command or transcript.

## Common Commands

### HTTP Tunnels
```bash
ngrok http 3000                            # Tunnel to localhost:3000
ngrok http 8080                            # Tunnel to localhost:8080
ngrok http https://localhost:3000          # Tunnel to HTTPS local server
ngrok http --url=myapp.ngrok.io 3000      # Custom subdomain (paid)
```

### TCP Tunnels
```bash
ngrok tcp 22                               # Tunnel SSH
ngrok tcp 5432                             # Tunnel PostgreSQL
```

### Configuration
```bash
ngrok http 3000 --inspect=false           # Disable inspection
ngrok http 3000 --region=eu               # European region
```

If the tunnel needs access protection, configure credentials outside
agent-visible argv using a mechanism supported by the installed ngrok version.

### Inspection
```bash
# Web interface at http://127.0.0.1:4040 while tunnel is running
ngrok http 3000  # Then open http://127.0.0.1:4040 for request inspector
```

### API
```bash
ngrok api endpoints list                   # List active endpoints
ngrok api tunnels list                     # List active tunnels
```

## Agent Best Practices

- ngrok runs as a foreground process - use `&` or run in separate terminal
- The inspection UI at localhost:4040 shows all requests (useful for webhook debugging)
- Use `--log=stdout --log-format=json` for parseable log output
- Free tier provides random URLs that change each restart
- Use `ngrok http` for webhook testing (Stripe, GitHub, etc.)
- Kill the process to close the tunnel
- Parse the tunnel URL from the API: `curl -s localhost:4040/api/tunnels | jq '.tunnels[0].public_url'`

## Example Workflows

### Expose local server for webhook testing
```bash
ngrok http 3000 &
sleep 2
TUNNEL_URL=$(curl -s localhost:4040/api/tunnels | jq -r '.tunnels[0].public_url')
echo "Tunnel: $TUNNEL_URL"
# Configure webhook provider to send to $TUNNEL_URL/webhook
```

### Expose local dev server for mobile testing
```bash
ngrok http 3000
# Share the https URL with mobile device on same network
```

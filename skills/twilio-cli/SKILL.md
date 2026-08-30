---
name: twilio-cli
description: Use when Twilio account resources or explicitly approved test messages and calls must be handled through twilio. Do not use for application SDK integration or contact real recipients without exact authorization.
---

# Twilio CLI

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Command-line interface for supported Twilio messaging, calling, and phone-number resources.

- **Official repo:** https://github.com/twilio/twilio-cli
- **Docs:** https://www.twilio.com/docs/twilio-cli

## Authentication

```bash
twilio login                              # Run in a trusted user terminal; never expose the Auth Token
twilio profiles:list                      # List configured profiles
twilio profiles:use my-profile            # Switch profile
```

## Common Commands

### SMS
```bash
twilio api:core:messages:create --from "+1XXXXXXXXXX" --to "+1YYYYYYYYYY" --body "Hello from CLI"
twilio api:core:messages:list --limit 10
twilio api:core:messages:fetch --sid SMXXXXXXXX
```

### Phone Numbers
```bash
twilio phone-numbers:list
twilio phone-numbers:buy:local --area-code 415
twilio phone-numbers:update PNXXXXXXXX --sms-url https://example.com/webhook
```

### Calls
```bash
twilio api:core:calls:create --from "+1XXXXXXXXXX" --to "+1YYYYYYYYYY" --url "http://demo.twilio.com/docs/voice.xml"
twilio api:core:calls:list --limit 10
```

### Debugging
```bash
twilio debugger:logs:list --limit 20      # View error logs
```

### Plugins
```bash
twilio plugins:install @twilio-labs/plugin-serverless
twilio serverless:init my-project         # Create serverless project
twilio serverless:deploy                  # Deploy serverless functions
```

## Agent Best Practices

- Always use E.164 format for phone numbers (+1XXXXXXXXXX)
- Use `--output json` for machine-readable output
- Test with Twilio test credentials before using live credentials
- Use `twilio debugger:logs:list` to troubleshoot delivery issues
- Configure webhook URLs on phone numbers for incoming messages/calls
- Use the serverless plugin for deploying Twilio Functions

## Example Workflows

### Send an SMS
```bash
twilio api:core:messages:create \
  --from "+1XXXXXXXXXX" \
  --to "+1YYYYYYYYYY" \
  --body "Your verification code is 123456"
```

### List recent messages
```bash
twilio api:core:messages:list --limit 5 --output json | jq '.[].body'
```

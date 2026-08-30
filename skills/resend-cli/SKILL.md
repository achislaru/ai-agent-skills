---
name: resend-cli
description: Use when Resend domains, audiences, or one-off email operations must be handled through resend. Do not use for application-level email integration or send messages without approved recipients and content.
---

# Resend CLI

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Official CLI for Resend. Send transactional emails, manage domains, API keys, and contacts.

- **Official repo:** https://github.com/resend/resend-cli
- **Docs:** https://resend.com/docs/cli

## Authentication

```bash
resend login                              # Credentialed browser login; CLI stores its credential
```

## Common Commands

### Sending Emails
```bash
resend emails send --from "you@yourdomain.com" --to "user@example.com" --subject "Hello" --text "Body text"
resend emails send --from "you@yourdomain.com" --to "user@example.com" --subject "Hello" --html "<h1>Hi</h1>"
resend emails get EMAIL_ID                # Get email details
```

### Domains
```bash
resend domains list                       # List verified domains
resend domains create --name example.com  # Add domain
resend domains verify --id DOMAIN_ID      # Check verification status
resend domains delete --id DOMAIN_ID      # Remove domain
```

### API Keys
```bash
resend api-keys list                      # List API keys
resend api-keys delete --id KEY_ID
# Create keys only in a trusted user terminal and store the returned value directly.
```

### Audiences and Contacts
```bash
resend audiences list
resend audiences create --name "Newsletter"
resend contacts list --audience-id AUD_ID
resend contacts create --audience-id AUD_ID --email "user@example.com" --first-name "John"
```

## Agent Best Practices

- Always verify domain ownership before sending emails
- Use `--html` for rich emails, `--text` for plain text
- Use audience/contacts for managing mailing lists
- Check domain verification status with `resend domains list`
- Use the SDK (npm package `resend`) for programmatic sending in applications
- The CLI is best for testing and one-off sends; use the API for production flows

## Example Workflows

### Send a test email
```bash
resend emails send \
  --from "test@yourdomain.com" \
  --to "you@gmail.com" \
  --subject "Test from CLI" \
  --text "This is a test email sent from the Resend CLI."
```

### Verify domain setup
```bash
resend domains list
resend domains verify --id DOMAIN_ID
```

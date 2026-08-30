---
name: stripe-cli
description: Use when Stripe sandbox resources or local webhook flows must be inspected or tested through stripe. Do not use for application integration or create live charges, refunds, or subscriptions without explicit authorization.
---

# Stripe CLI

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Official CLI for Stripe. Test webhooks locally, manage resources, and trigger events without the dashboard.

- **Official repo:** https://github.com/stripe/stripe-cli
- **Docs:** https://docs.stripe.com/stripe-cli

## Authentication

```bash
stripe login                    # Credentialed browser login; confirm sandbox account
```

## Common Commands

### Webhook Testing

`stripe listen` prints a webhook signing secret at startup. Do not run or
capture it in an agent-visible terminal, log, or background session. Have the
user start it in a trusted local terminal and place the secret directly into
their local secret manager or approved development environment.

```bash
stripe listen                                    # Forward all events to default endpoint
stripe listen --forward-to localhost:3000/webhook # Forward to local server
stripe listen --events payment_intent.succeeded   # Filter specific events
stripe trigger payment_intent.succeeded           # Trigger a test event
stripe trigger customer.subscription.created      # Test subscription flow
```

### Resources
```bash
stripe customers list --limit 5
stripe customers create --name "Test User" --email test@example.com
stripe payment_intents create --amount 2000 --currency usd
stripe products list
stripe prices list --product prod_xxx
stripe subscriptions list --customer cus_xxx
```

### Logs and Events
```bash
stripe logs tail                # Stream API logs in real-time
stripe events list --limit 10
stripe events resend evt_xxx
```

### Fixtures
```bash
stripe fixtures path/to/fixture.json   # Run a fixture file for test data
```

## Agent Best Practices

- Operate in a confirmed sandbox account; never request, print, or pass a secret key in argv
- Use `--json` or pipe output through `jq` for structured data
- `stripe listen` is long-lived and emits a secret; the user runs it in a
  trusted foreground terminal outside agent-visible output
- Use `stripe trigger` to test webhook handlers without real transactions
- Use `stripe logs tail` when live sandbox API diagnostics are needed
- Use `stripe resources` to discover available resource types

## Example Workflows

### Set up local webhook testing
```bash
stripe listen --forward-to localhost:3000/api/webhooks \
  --events checkout.session.completed,payment_intent.succeeded
```

### Create a test customer with subscription
```bash
CUSTOMER=$(stripe customers create --name "Test" -q --json | jq -r '.id')
stripe subscriptions create --customer "$CUSTOMER" --price price_xxx
```

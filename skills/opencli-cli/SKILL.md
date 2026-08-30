---
name: opencli-cli
description: Use when the user explicitly wants an OpenCLI adapter to read or operate a supported website or desktop app. Do not use for ordinary public-web browsing, silently reuse authenticated browser sessions, or auto-install passthrough tools.
---

# OpenCLI

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

OpenCLI exposes supported website, Electron-app, and local-tool operations
through commands. Website adapters may reuse an authenticated Chrome profile;
that is credentialed access with the same authority as the signed-in user.

- **Official repo:** https://github.com/jackwener/opencli
- **Docs:** https://github.com/jackwener/opencli/blob/main/README.md

## Common Commands

### Discovery
```bash
opencli list                    # All 50+ available commands
opencli list -f yaml            # Structured registry (for AI agents)
opencli doctor                  # Diagnose daemon + extension status
```

### Social & Content (credentialed browser session)
```bash
opencli twitter trending --limit 20
opencli twitter bookmarks --limit 10
opencli reddit hot --subreddit programming --limit 30
opencli reddit search "ai agents" --sort top --time month
opencli youtube trending --limit 10
opencli instagram feed --limit 20
opencli tiktok trending --limit 15
opencli linkedin feed --limit 10
```

### News & Research (public API, no login needed)
```bash
opencli hackernews top --limit 20
opencli hackernews best --limit 10
opencli stackoverflow search "claude code" --limit 10
opencli arxiv search "large language models" --limit 5
opencli wikipedia search "artificial intelligence"
opencli devto latest --limit 20
```

### Finance
```bash
opencli yahoo-finance quote AAPL
opencli barchart options TSLA
```

### Desktop App Control (Electron apps via CDP)
```bash
opencli cursor ask "review this function"
opencli notion search "project ideas"
```

### External CLI Hub
```bash
opencli register mycli                 # Register your own CLI tool
```

Do not use passthrough auto-install behavior. Install an external CLI only when
the user separately requests and approves that package-manager action.

### Output Formats
```bash
opencli reddit hot -f json             # JSON (pipe to jq, feed to LLMs)
opencli reddit hot -f yaml             # YAML
opencli reddit hot -f table            # Rich terminal table (default)
opencli reddit hot -f csv              # CSV
opencli reddit hot -f md               # Markdown
```

### API Discovery (auto-generate adapters for new sites)
```bash
opencli explore https://www.example.com --site mysite    # Discover APIs
opencli synthesize mysite                                 # Generate adapter
opencli generate https://www.example.com --goal "hot"     # One-shot
opencli record https://example.com --timeout 120000       # Manual capture
```

Discovery and recording can observe authenticated requests. Use them only on
an authorized test target, exclude secrets and personal data, and inspect the
generated adapter before execution.

## Agent Best Practices

- Always use `-f json` or `-f yaml` for structured output agents can parse
- Run `opencli list -f yaml` at startup to discover all available commands
- Browser commands reuse credentialed Chrome state; confirm the profile and target account first
- Treat private feeds, bookmarks, messages, and account data as authenticated content
- Public API commands work without Chrome (hackernews, stackoverflow, etc.)
- Use `opencli doctor` to diagnose connectivity issues
- Pipe JSON output through `jq` for filtering: `opencli hackernews top -f json | jq '.[].title'`
- Desktop app commands (cursor, notion) require the app to be running

## Example Workflows

### Research trending topics across platforms
```bash
opencli hackernews top -f json --limit 10 | jq '.[].title'
opencli reddit hot --subreddit artificial -f json --limit 10 | jq '.[].title'
opencli twitter trending -f json --limit 10 | jq '.[].text'
```

### Monitor competitor content
```bash
opencli youtube search "claude code tutorial" -f json --limit 20
opencli tiktok search "ai automation" -f json --limit 20
```

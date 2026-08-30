---
name: playwright-cli
description: Use when a project needs Playwright test execution, browser automation, screenshots, or trace inspection from the CLI. Do not use when the task depends on the user's existing signed-in browser session or manual browsing state.
---

# Playwright CLI (npx playwright)

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Browser automation and testing framework. Run tests, capture screenshots, generate test code, and automate web interactions.

- **Official repo:** https://github.com/microsoft/playwright
- **Docs:** https://playwright.dev/docs/intro

## Setup

```bash
npx playwright install              # Install browser binaries
npx playwright install chromium     # Install only Chromium
npx playwright install --with-deps  # Install browsers + system deps
```

## Common Commands

### Running Tests
```bash
npx playwright test                          # Run all tests
npx playwright test tests/login.spec.ts      # Run specific test file
npx playwright test --grep "login"           # Run tests matching pattern
npx playwright test --project=chromium       # Run on specific browser
npx playwright test --headed                 # Run with visible browser
npx playwright test --debug                  # Run in debug mode
npx playwright test --reporter=json          # JSON output for parsing
```

### Code Generation
```bash
npx playwright codegen https://example.com   # Record actions as test code
npx playwright codegen --target javascript   # Generate JS code
```

### Screenshots and PDFs
```bash
npx playwright screenshot https://example.com screenshot.png
npx playwright screenshot --full-page https://example.com full.png
npx playwright pdf https://example.com page.pdf
```

### Trace Viewer
```bash
npx playwright test --trace on              # Record traces
npx playwright show-trace trace.zip         # View trace file
```

### Test Report
```bash
npx playwright show-report                  # Open HTML report
```

## Agent Best Practices

- Use `--reporter=json` for machine-parseable test results
- Use `npx playwright codegen` to generate test scaffolding, then refine
- Always install browsers first with `npx playwright install`
- Use `--project=chromium` to run on a single browser for speed
- Screenshots are useful for visual verification of page state
- Use `--trace on` when debugging flaky tests

## Example Workflows

### Take a screenshot of a page
```bash
npx playwright screenshot --full-page https://example.com /tmp/screenshot.png
```

### Run tests and get JSON results
```bash
npx playwright test --reporter=json 2>/dev/null | jq '.suites[].specs[] | {title, ok}'
```

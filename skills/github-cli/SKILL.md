---
name: github-cli
description: Use when GitHub repositories, issues, pull requests, Actions, or releases must be handled through gh. Do not use for local Git operations or when the user requested the web UI, REST API, or connector.
---

# GitHub CLI (gh)

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Command-line interface for GitHub repositories, pull requests, issues, Actions, gists, and releases.

- **Official repo:** https://github.com/cli/cli
- **Docs:** https://cli.github.com/manual/

## Authentication

```bash
gh auth login            # Credentialed interactive browser/device login
gh auth status           # Check account and host without printing a token
```

## Common Commands

### Repositories
```bash
gh repo create my-app --public --clone
gh repo clone owner/repo
gh repo view owner/repo --web
gh repo list owner --limit 20
gh repo fork owner/repo --clone
```

### Pull Requests
```bash
gh pr create --title "Title" --body "Description"
gh pr list --state open
gh pr view 123
gh pr checkout 123
gh pr merge 123 --squash --delete-branch
gh pr review 123 --approve
gh pr diff 123
gh pr checks 123
```

### Issues
```bash
gh issue create --title "Bug" --body "Details" --label bug
gh issue list --state open --assignee @me
gh issue view 456
gh issue close 456
gh issue comment 456 --body "Fixed in #123"
```

### Actions / Workflows
```bash
gh run list --limit 10
gh run view 789
gh run watch 789
gh run rerun 789
gh workflow list
gh workflow run deploy.yml --ref main
```

### Releases
```bash
gh release create v1.0.0 --title "v1.0.0" --notes "Release notes"
gh release list
gh release download v1.0.0
```

### API (raw access)
```bash
gh api repos/owner/repo/pulls/123/comments
gh api graphql -f query='{ viewer { login } }'
gh api repos/owner/repo --jq '.stargazers_count'
```

## Agent Best Practices

- Always use `--json` flag with `--jq` for structured output: `gh pr list --json number,title --jq '.[].title'`
- Use `gh api` for anything not covered by built-in commands
- Pass PR/issue bodies via heredoc for multi-line content
- Use `--repo owner/repo` flag when working outside the repo directory
- Check `gh auth status` before operations to confirm authentication
- Prefer `gh pr create --body "$(cat <<'EOF' ... EOF)"` for formatted bodies

## Example Workflows

### Create PR with full context
```bash
gh pr create --title "Add user auth" --body "$(cat <<'EOF'
## Summary
- Added JWT authentication middleware
- Created login/register endpoints

## Test Plan
- [x] Unit tests pass
- [ ] Manual testing needed
EOF
)"
```

### Get CI status for current branch
```bash
gh pr checks --json name,state --jq '.[] | "\(.name): \(.state)"'
```

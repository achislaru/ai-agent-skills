---
name: ripgrep-cli
description: Use when local text or source files must be searched recursively with regex, glob, or file-type filters through rg. Do not use for web search, semantic retrieval, or binary-content indexing.
---

# ripgrep (rg)

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Line-oriented recursive search with regular expressions, file filters, and `.gitignore` handling.

- **Official repo:** https://github.com/BurntSushi/ripgrep
- **Docs:** https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md

## Common Commands

### Basic Search
```bash
rg "pattern"                               # Search current dir recursively
rg "pattern" src/                          # Search specific directory
rg "pattern" file.txt                      # Search specific file
rg -i "pattern"                            # Case insensitive
rg -w "word"                               # Whole word match
rg -F "literal string"                     # Fixed string (no regex)
```

### Regex
```bash
rg "fn\s+\w+"                              # Functions in Rust
rg "import .* from"                        # ES module imports
rg "TODO|FIXME|HACK"                       # Multiple patterns
rg "error" --multiline                     # Multi-line patterns
```

### File Type Filtering
```bash
rg "pattern" -t py                         # Only Python files
rg "pattern" -t js -t ts                   # JS and TS files
rg "pattern" -T test                       # Exclude test files
rg "pattern" -g "*.json"                   # Glob pattern
rg "pattern" -g "!node_modules"            # Exclude directory
rg --type-list                             # Show all file types
```

### Context
```bash
rg "pattern" -C 3                          # 3 lines before and after
rg "pattern" -B 2                          # 2 lines before
rg "pattern" -A 5                          # 5 lines after
```

### Output Control
```bash
rg "pattern" -l                            # Files with matches only
rg "pattern" -c                            # Count matches per file
rg "pattern" --json                        # JSON output
rg "pattern" -n                            # Line numbers (default)
rg "pattern" -o                            # Only matching text
rg "pattern" --stats                       # Show statistics
```

### Replacement
```bash
rg "old" -r "new"                          # Show replacements (preview)
rg "(\w+)@(\w+)" -r '$2/$1'               # Regex capture groups
```

### Advanced
```bash
rg "pattern" --hidden                      # Include hidden files
rg "pattern" --no-ignore                   # Don't respect .gitignore
rg "pattern" -z                            # Search compressed files
rg "pattern" --sort modified               # Sort by modification time
rg "pattern" -m 5                          # Max 5 matches per file
```

## Agent Best Practices

- Use `--json` for machine-parseable output
- Use `-l` (files only) when you need file paths, not content
- Use `-t` for file types instead of glob patterns when possible
- Use `-F` for literal strings to avoid regex escaping issues
- Use `--stats` to understand search scope and match counts
- Combine `-c` (count) with `--sort-files` for finding files with most matches
- rg respects .gitignore by default - use `--no-ignore` to override

## Example Workflows

### Find all TODO comments in source code
```bash
rg "TODO|FIXME" -t py -t js -t ts --stats
```

### Find files containing a function definition
```bash
rg "def process_payment" -l
```

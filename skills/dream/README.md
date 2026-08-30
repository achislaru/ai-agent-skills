# Dream - Memory Consolidation for Claude Code

Dream reviews one explicitly selected Claude project's recent transcripts and
proposes durable memory changes. Its optional project-scoped Stop hook is
disabled until the user approves and configures it.

## What It Does

When you use Claude Code across many sessions, auto-memory accumulates noise: stale facts, contradictions, relative dates that lose meaning. Dream fixes this by running a 4-phase consolidation pass over one explicitly selected project's memory files.

**Phase 1 - Orient:** Reads your current memory directory to understand what exists.

**Phase 2 - Gather Signal:** Scans recent session transcripts (JSONL files) for user corrections, preference changes, important decisions, and recurring patterns. Uses targeted grep, not full reads.

**Phase 3 - Consolidate:** Merges new findings into existing memory. Converts relative dates to absolute. Resolves contradictions. Removes references to nonexistent files. No duplicates.

**Phase 4 - Prune & Index:** Rebuilds MEMORY.md as a lean index under 200 lines. Removes stale pointers. Demotes verbose entries to topic files.

## Auto-Trigger

Includes an optional Claude Code Stop hook that checks one configured project every time you exit a session:
- Has 24+ hours passed since the last dream?
- If yes, flags the next session to run `/dream` automatically.

Zero overhead when conditions aren't met (~10ms check on exit).

## Explicit Project Scope

Dream requires one exact Claude project-state directory. For that project you
can select:
- **Native Claude Code** (`<selected-project>/memory/`) - default
- **OpenClaw-style** (one explicit workspace `memory/` directory)
- **Project-root** (one explicit workspace directory containing `MEMORY.md`)

It never scans all directories below `~/.claude/projects/` to infer scope.

## Quick Start

### 1. Install the individual skill

```bash
./install-skill.sh --skill dream --platform claude-code --dry-run
./install-skill.sh --skill dream --platform claude-code
```

This installs only Dream; it does not enable a persistent hook.

### 2. Select one project and optionally enable the hook

List project-state directories, ask the user to select exactly one, then pass
that exact directory to the installer:

```bash
find "${CLAUDE_HOME:-$HOME/.claude}/projects" \
  -mindepth 1 -maxdepth 1 -type d -print

"${CLAUDE_HOME:-$HOME/.claude}/skills/dream/install.sh" \
  --auto \
  --project-dir "/exact/selected/project-state-directory"
```

The project scope is stored at `~/.claude/dream/config`, outside the installed
skill source. The hook never scans sibling project directories.

## What's Included

| File | Purpose |
|------|---------|
| `SKILL.md` | Safety contract and procedure router |
| `references/consolidation-procedure.md` | Four-phase scoped procedure |
| `should-dream.sh` | Condition checker (24hr timer) |
| `dream-hook.sh` | Stop hook that flags next session for dreaming |
| `install.sh` | One-command installer with `--auto` flag for hook setup |
| `test-dream.sh` | Creates test fixtures and verifies consolidation results |

## Usage

### Manual
```
/dream
```

### Automatic (after scoped `install.sh --auto`)
Just use Claude Code normally. The Stop hook checks the selected project's timestamp on every session exit. When 24 hours have passed, it starts a consolidation restricted to that project's transcript and memory directories.

## Requirements

- Claude Code v2.1.59+ (auto-memory support)
- No additional dependencies

## How It Compares to Anthropic's Auto-Dream

| Feature | Anthropic (unreleased) | This Skill |
|---------|----------------------|------------|
| 4-phase consolidation | Yes | Yes |
| Session transcript scanning | Yes | Yes |
| Contradiction resolution | Yes | Yes |
| Date normalization | Yes | Yes |
| Auto-trigger | Built into binary | Stop hook + flag file |
| Memory system detection | Native only | Native + OpenClaw + custom |
| Available now | Behind feature flag | Yes |

## License

MIT

# Consolidation Procedure

> Your AI agent dreams like you do. Consolidates memory while you sleep.

---

## Distribution Guardrails

- Ask before installing or enabling a persistent hook; installation is separate from a one-time memory review.
- Require one exact Claude project-state directory. Never glob, enumerate, or read transcripts from other projects.
- Do not copy secrets, personal data, or unrelated conversation content into memory.
- Back up memory files before consolidation and show a diff before deleting or pruning material entries.
- Keep configuration, logs, and other mutable state under `~/.claude/dream/`, outside the installed skill source.
- Do not edit or delete this skill's own instructions.

## First-time setup

Keep this section intact. Setup writes only to the user's Claude state directories.

### Step 1: Select exactly one project

List project-state directories without opening any transcripts:

```bash
find "${CLAUDE_HOME:-$HOME/.claude}/projects" \
  -mindepth 1 -maxdepth 1 -type d -print
```

Ask the user to choose one exact directory from that list. Do not infer a
project from transcript content. Store it in `PROJECT_STATE_DIR` for the setup
command below.

### Step 2: Choose the memory location

| Detection | DREAM_MEMORY_TYPE | Memory location | Session transcripts |
|-----------|-------------------|-----------------|-------------------|
| Native Claude memory | `native` | `$PROJECT_STATE_DIR/memory/` | `$PROJECT_STATE_DIR/sessions/*.jsonl` |
| OpenClaw-style project memory | `openclaw` | one explicit workspace `memory/` directory | `$PROJECT_STATE_DIR/sessions/*.jsonl` |
| Project-root memory | `project-root` | one explicit workspace directory | `$PROJECT_STATE_DIR/sessions/*.jsonl` |

Use `native` unless the user explicitly selects an existing OpenClaw or
project-root memory directory.

### Step 3: Install or configure the hook

From the repository root, install the skill through the catalog first. Then,
only after the user approves a persistent hook, configure the exact scope:

```bash
./install-skill.sh --skill dream --platform claude-code

PROJECT_STATE_DIR="/exact/path/from/step-1"
"${CLAUDE_HOME:-$HOME/.claude}/skills/dream/install.sh" \
  --auto \
  --project-dir "$PROJECT_STATE_DIR"
```

For an explicitly selected non-native memory directory:

```bash
"${CLAUDE_HOME:-$HOME/.claude}/skills/dream/install.sh" \
  --auto \
  --project-dir "$PROJECT_STATE_DIR" \
  --memory-type openclaw \
  --memory-path "/exact/workspace/memory"
```

The installer stores scope in `~/.claude/dream/config`, not inside the symlinked
skill directory. Verify the selected paths before enabling the hook:

```bash
cat "${CLAUDE_HOME:-$HOME/.claude}/dream/config"
```

Never edit `SKILL.md` as part of setup.

---

## How It Works

Dream runs in 4 sequential phases. Execute them in order. Do not skip phases.

```
ORIENT --> GATHER SIGNAL --> CONSOLIDATE --> PRUNE & INDEX
```

### Auto-trigger flow (project-scoped Claude Code hook)

```
Session ends
  --> Stop hook fires should-dream.sh (~10ms)
  --> Loads one exact project from ~/.claude/dream/config
  --> Checks: 24 hours passed for that project's memory?
  --> If NO: exits silently, zero overhead
  --> If YES: spawns /dream with that exact transcript and memory scope
  --> Dream runs all 4 phases
  --> Writes .last-dream in the selected memory directory
  --> Timer resets for next 24hrs
```

---

## Phase 1: ORIENT

**Goal:** Understand the current state of memory before changing anything.

### Step 0: Read and verify the scoped config

```bash
DREAM_CONFIG="${CLAUDE_HOME:-$HOME/.claude}/dream/config"
cat "$DREAM_CONFIG"

PROJECT_STATE_DIR="$(sed -n 's/^DREAM_PROJECT_DIR=//p' "$DREAM_CONFIG")"
MEMORY_TYPE="$(sed -n 's/^DREAM_MEMORY_TYPE=//p' "$DREAM_CONFIG")"
MEMORY_DIR="$(sed -n 's/^DREAM_MEMORY_PATH=//p' "$DREAM_CONFIG")"
SESSION_DIR="$PROJECT_STATE_DIR/sessions"
```

Before reading content, verify that `PROJECT_STATE_DIR` is one direct child of
`${CLAUDE_HOME:-$HOME/.claude}/projects`, and that `SESSION_DIR` and
`MEMORY_DIR` are the exact paths approved during setup. Stop on a missing,
ambiguous, or changed scope.

### Steps

1. Inspect only the selected memory directory:
```bash
ls -la "$MEMORY_DIR"
```

2. List only Markdown files below that directory:
```bash
find "$MEMORY_DIR" -maxdepth 1 -type f -name '*.md' -print
```

3. Read `MEMORY.md` in the selected memory directory. Note:
   - How many topic files exist
   - Total line count of MEMORY.md
   - Last modified dates
   - Any entries that look stale (relative dates like "yesterday", "last week" with no anchor)

4. Read each topic file to understand what's already stored.

### Output of this phase
You should now have a mental map of:
- Which projects have memory
- What topics are covered
- How large the memory files are
- What's potentially stale or contradictory

---

## Phase 2: GATHER SIGNAL

**Goal:** Extract important information from recent sessions without reading everything.

### Where to find transcripts
```bash
find "$SESSION_DIR" -maxdepth 1 -type f -name '*.jsonl' -mtime -7 -print
```

This finds recent JSONL files for the one selected project. Never replace
`$SESSION_DIR` with a wildcard across `~/.claude/projects`.

### What to scan for

Use targeted grep, not full reads. Each pattern targets a specific signal type:

**User corrections** (highest priority):
```bash
grep -il "actually\|no,\|wrong\|incorrect\|not right\|stop doing\|don't do\|I said\|I meant\|that's not\|correction" "$SESSION_DIR"/*.jsonl 2>/dev/null
```

**Preferences and configuration:**
```bash
grep -il "I prefer\|always use\|never use\|I like\|I don't like\|I want\|from now on\|going forward\|remember that\|keep in mind\|make sure to\|default to" "$SESSION_DIR"/*.jsonl 2>/dev/null
```

**Important decisions:**
```bash
grep -il "let's go with\|I decided\|we're using\|the plan is\|switch to\|move to\|chosen\|picked\|decision\|we agreed" "$SESSION_DIR"/*.jsonl 2>/dev/null
```

**Recurring patterns:**
```bash
grep -il "again\|every time\|keep forgetting\|as usual\|same as before\|like last time\|we always\|the usual" "$SESSION_DIR"/*.jsonl 2>/dev/null
```

### How to read matches

For each file that matches, read ONLY the surrounding context of the match (not the full session). JSONL files have one JSON object per line. Focus on lines where `type` is `"human"` (user messages) and the immediately following `"assistant"` response.

```bash
grep -n "I prefer\|always use\|never use" <session_file> | head -20
```

### What to extract

For each finding, note:
- **The fact** - What was said or decided
- **The date** - Derive from the session file's modification time
- **Confidence** - Was it an explicit instruction (high) or implied preference (medium)?
- **Contradictions** - Does this conflict with anything currently in memory?

---

## Phase 3: CONSOLIDATE

**Goal:** Merge new findings into existing memory. This is the most delicate phase.

### Rules

1. **Never duplicate.** Before adding anything, check if it already exists in memory. If it does, update the existing entry rather than creating a new one.

2. **Convert relative dates to absolute.** If a session from March 15 says "yesterday I changed the API key", write "2026-03-14: Changed API key" in memory. Never store "yesterday" or "last week".

3. **Delete contradicted facts.** If memory says "Prefers tabs" but a recent session has the user saying "Use spaces", remove the old entry and write the new one. Add a note: `(Updated YYYY-MM-DD, previously: tabs)`.

4. **Preserve source attribution.** When adding a new memory entry, note where it came from: `(from session YYYY-MM-DD)`.

5. **Topic file organization.** Group related memories into topic files:
   - `preferences.md` - How the user likes things done
   - `decisions.md` - Choices and their rationale
   - `corrections.md` - Things the user corrected
   - `patterns.md` - Recurring workflows, common tasks
   - `facts.md` - Project-specific knowledge, architecture notes
   - Create new topic files only when existing ones don't fit

6. **Entry format.** Each memory entry should be concise:
```markdown
- [YYYY-MM-DD] The fact or preference. (source: session, confidence: high/medium)
```

### How to write

Use the Edit tool to modify existing memory files, or Write to create new topic files. Always read a file before editing it.

---

## Phase 4: PRUNE & INDEX

**Goal:** Keep MEMORY.md as a lean index. Remove stale content. Enforce size limits.

### MEMORY.md rules

MEMORY.md is an **index file**, not a content store. It should contain:
- Links/references to topic files
- A brief (one-line) summary of what each topic file contains
- The last-updated date for each topic file

MEMORY.md should **never** contain:
- Full memory entries (those go in topic files)
- Verbose descriptions
- Duplicate content that exists in topic files

### Size limit: 200 lines

If MEMORY.md exceeds 200 lines after consolidation:
1. Move any inline content to the appropriate topic file
2. Replace verbose entries with one-line summaries + links
3. Remove entries that point to deleted or empty topic files
4. If still over 200 lines, demote the oldest entries to an `archive.md` topic file

### Prune stale entries

Remove or archive entries that are:
- More than 90 days old with no references in recent sessions
- Contradicted by newer entries (should have been caught in Phase 3)
- About projects/repos that no longer exist in `~/.claude/projects/`

### Final index format

```markdown
# Memory Index

Last consolidated: YYYY-MM-DD

## Topic Files

| File | Summary | Updated |
|------|---------|---------|
| preferences.md | Editor, formatting, communication style preferences | YYYY-MM-DD |
| decisions.md | Architecture choices, tool selections, project direction | YYYY-MM-DD |
| corrections.md | Past mistakes to avoid repeating | YYYY-MM-DD |
| patterns.md | Common workflows and recurring tasks | YYYY-MM-DD |
| facts.md | Project knowledge, API details, system architecture | YYYY-MM-DD |

## Quick Reference

<!-- Only the 5-10 MOST important facts that affect every session -->
- Fact 1
- Fact 2
```

The Quick Reference section is for facts so important they should be seen every time memory is loaded. Keep it to 10 items maximum.

### Record the dream timestamp

After completing all 4 phases, write timestamps so the auto-trigger knows when you last dreamed:
```bash
date +%s > "$MEMORY_DIR/.last-dream"
```

---

## Safety

- **Never delete memory without replacement.** If removing an entry, either it was contradicted (replaced by a newer entry) or it was moved (to a topic file or archive). Never just delete.
- **Back up before first run.** On the very first run against a project, copy the memory directory:
```bash
cp -r "$MEMORY_DIR" "$MEMORY_DIR-backup-$(date +%Y%m%d)"
```
- **Dry run option.** On first use, read through all 4 phases but only print what you WOULD change, without writing. Confirm with the user before applying.

---

## Verification

After running, verify the consolidation:
1. `wc -l` on MEMORY.md - should be under 200 lines
2. Check that no topic file has duplicate entries
3. Confirm no relative dates remain ("yesterday", "last week", etc.)
4. Verify all topic files referenced in MEMORY.md actually exist
5. Print a summary: entries added, entries updated, entries archived, contradictions resolved

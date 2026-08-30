# Reminder Processor - Claude Cowork Skill

Turn your Apple Reminders into AI-completed tasks automatically. This skill teaches Claude Desktop's Cowork feature to pull your reminders, classify which ones AI can handle, and complete them on a schedule.

## What It Does

You add reminders to Apple Reminders like you normally would. Claude reads them all, uses LLM reasoning to classify each one (can AI do this, or does a human need to?), and automatically completes the ones it can - research, writing, analysis, planning, content ideas, code tasks, and more. Human-required stuff (calls, workouts, purchases) gets skipped. Results are saved as markdown files to your workspace folder.

**Example:** You add "Research competitor pricing for Circle and Mighty Networks" to Reminders. Claude picks it up, does the research, saves a full report, and marks the reminder complete.

### Hybrid Task Intelligence

The skill is smart about tasks that have both human and AI components:

- "Record Instagram reel about productivity" - Claude **drafts the script and talking points** (you record)
- "Set up LLC in Florida" - Claude **researches requirements, costs, and steps** (you file the paperwork)
- "Plan a livestream event" - Claude **creates the event structure and prep doc** (you go live)

## Requirements

- Mac with Claude Desktop installed
- Claude Pro, Max, Team, or Enterprise plan
- Cowork enabled in Claude Desktop
- Apple Reminders (built into macOS)
- "Control your Mac" MCP connector enabled in Cowork (for osascript access)

## Quick Install

### Option 1: Installerul catalogului (recomandat)

Din rădăcina acestui repository:

```bash
./install-skill.sh \
  --skill reminder-processor \
  --platform claude-desktop-cowork \
  --dry-run

./install-skill.sh \
  --skill reminder-processor \
  --platform claude-desktop-cowork
```

`skills/reminder-processor/setup.sh` este un wrapper pentru aceeași comandă.
Installerul creează un link simbolic și refuză să suprascrie o instalare
existentă.

### Option 2: Manual Install

1. Clonează acest repository.
2. Creează manual un link către directorul skill-ului:

```bash
ln -s /cale/către/ai-agent-skills/skills/reminder-processor \
  ~/.claude/skills/reminder-processor
```

3. Restart Claude Desktop

### Option 3: Upload via Claude Desktop

1. Download this repo as a ZIP file (Code > Download ZIP on GitHub)
2. Extract the ZIP
3. In Claude Desktop, switch to Cowork
4. Click **Customize** in the left sidebar
5. Upload or point to the `reminder-processor/` folder containing `SKILL.md`

## Verify Installation

In Claude Desktop Cowork, type `/` in any task. You should see `reminder-processor` in the slash command list. You can also type `/reminder-processor` to run it manually.

## Setting Up the Scheduled Task

This is the key step - you create a scheduled task in Cowork that triggers this skill automatically.

### Step 1: Enable "Control your Mac" Connector

1. In Cowork, click **Customize** in the left sidebar
2. Under Connectors, make sure **"Control your Mac"** is enabled
3. This gives Claude access to osascript, which is how it reads/writes Apple Reminders

### Step 2: Create the Scheduled Task

**Method A: Using /schedule**

1. Open any Cowork task
2. Type `/schedule`
3. Describe the task:

```
Process my Apple Reminders every morning. Use /reminder-processor to pull all
incomplete reminders, classify which ones AI can complete, execute the AI-completable
ones, save deliverables to my workspace folder, and mark completed reminders as done.
Give me a summary of what was completed and what was skipped.
```

4. Set frequency to **Daily**
5. Click **Schedule**

**Method B: From Scheduled Tasks Page**

1. Click **Scheduled** in the left sidebar
2. Click **+ New task**
3. Fill in:

| Field | Value |
|-------|-------|
| Task name | Morning Reminder Processor |
| Prompt | (see below) |
| Frequency | Daily |
| Working folder | Your preferred output folder |

**Prompt to use:**

```
Run /reminder-processor to process my Apple Reminders.

Pull all incomplete reminders from Apple Reminders using the osascript MCP tool.
For each reminder, classify it using your judgment:
- AI-completable tasks (research, writing, analysis, planning, code, content, etc.):
  spawn subagents to complete them in parallel
- Hybrid tasks: extract and complete the AI portion
- Human-required tasks: skip with a note
- Too vague: skip with a note

Save all deliverables to the workspace folder. Mark completed reminders as done in
Apple Reminders (one at a time). Give me a summary of results.
```

4. Click **Save**
5. Click **Run now** to test

## Customization

### Change What Gets Processed

The skill uses LLM reasoning (not rigid rules) to classify tasks. You can customize the classification by editing `SKILL.md` and adjusting the heuristics in the "Classify Each Task" section.

### Change Output Location

Deliverables are saved to your Cowork workspace folder by default. Set a specific working folder when creating the scheduled task to control where files go.

### Add a Second Schedule

Create another scheduled task with frequency "Daily" but a different prompt like:

```
Quick afternoon reminder check. Run /reminder-processor but only process reminders
added today. Skip anything already processed this morning.
```

## How Classification Works

### Skipped (Human Required)
- Physical actions (call, meet, visit, pick up)
- Financial (buy, pay, subscribe)
- Account setup (login, 2FA, create account)
- Health (doctor, gym, workout)
- Personal (eat, sleep, laundry)
- Watching/consuming content
- Travel logistics

### AI-Completable (Processed)
| Type | What Claude Does |
|------|-----------------|
| research | Web search, synthesize findings, cite sources |
| writing | Draft content matching context |
| analysis | Data-driven analysis with findings |
| summary | Structured summary with key points |
| planning | Strategy document or roadmap |
| code | Write/modify code with examples |
| content | Content ideas, scripts, shot lists |
| data | Process data, create reports |
| general | Best-effort completion |

## Troubleshooting

**Skill not showing up in Cowork**
- Verify the file exists at `~/.claude/skills/reminder-processor/SKILL.md`
- Restart Claude Desktop
- Type `/reminder-processor` directly to test

**"osascript MCP tool not available"**
- In Cowork, go to Customize > Connectors
- Enable "Control your Mac"
- Grant any permissions macOS requests

**No reminders found**
- Make sure you have incomplete reminders in Apple Reminders
- The skill reads ALL lists, not just a specific one

**Scheduled task doesn't run**
- Your Mac must be awake and Claude Desktop must be open
- Check the Scheduled page for run history
- Try "Run now" to test manually

## File Structure

```
reminder-processor/
  SKILL.md    # The skill - all instructions for Claude
```

That's it. One file. No scripts, no dependencies, no config. The skill teaches Claude what to do using natural language instructions. Claude handles the rest using its built-in tools and MCP connectors.

## License

MIT

#!/bin/bash
# setup.sh - Install the reminder-processor skill for Claude Desktop Cowork
# Run: ./setup.sh

set -e

SKILL_DIR="$HOME/.claude/skills/reminder-processor"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_DIR="$SCRIPT_DIR/reminder-processor"

echo ""
echo "  Reminder Processor - Claude Cowork Skill Installer"
echo "  ==================================================="
echo ""

# Check source exists
if [ ! -f "$SOURCE_DIR/SKILL.md" ]; then
    echo "  Error: SKILL.md not found in $SOURCE_DIR"
    echo "  Make sure you're running this from the repo root."
    exit 1
fi

# Create skills directory if needed
if [ ! -d "$HOME/.claude/skills" ]; then
    echo "  Creating ~/.claude/skills/ directory..."
    mkdir -p "$HOME/.claude/skills"
fi

# Check for existing installation
if [ -d "$SKILL_DIR" ]; then
    echo "  Found existing installation at $SKILL_DIR"
    read -p "  Overwrite? (y/n) " -n 1 -r
    echo ""
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "  Cancelled."
        exit 0
    fi
    rm -rf "$SKILL_DIR"
fi

# Copy skill
echo "  Installing skill to $SKILL_DIR..."
cp -r "$SOURCE_DIR" "$SKILL_DIR"

# Verify
if [ -f "$SKILL_DIR/SKILL.md" ]; then
    echo ""
    echo "  Installed successfully!"
    echo ""
    echo "  Next steps:"
    echo "  1. Restart Claude Desktop (or it will pick up the skill automatically)"
    echo "  2. In Cowork, type /reminder-processor to test"
    echo "  3. Set up a scheduled task (see README.md for the prompt to use)"
    echo ""
    echo "  Make sure 'Control your Mac' connector is enabled in Cowork > Customize"
    echo ""
else
    echo "  Error: Installation failed. SKILL.md not found at expected path."
    exit 1
fi

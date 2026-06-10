#!/bin/bash
# agentflow-plugin installer
# Usage: ./install.sh [target-project-path]
# Default target: current directory

set -e  # Exit on any error

# ─── Colors ───────────────────────────────────────
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# ─── Config ───────────────────────────────────────
PLUGIN_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET="${1:-$(pwd)}"
CLAUDE_DIR="$TARGET/.claude"

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}  AgentFlow Plugin Installer v1.0.0        ${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo -e "Installing to: ${YELLOW}$TARGET${NC}"
echo ""

# ─── Verify target is a git repo ──────────────────
if [ ! -d "$TARGET/.git" ]; then
  echo -e "${RED}✗ Error: $TARGET is not a git repository${NC}"
  echo "  Run: git init $TARGET"
  exit 1
fi
echo -e "${GREEN}✓${NC} Target is a git repository"

# ─── Create .claude structure ─────────────────────
mkdir -p "$CLAUDE_DIR/skills"
mkdir -p "$CLAUDE_DIR/hooks"
mkdir -p "$CLAUDE_DIR/commands"
echo -e "${GREEN}✓${NC} Created .claude directory structure"

# ─── Install Skills ───────────────────────────────
echo ""
echo "Installing skills..."
for skill_dir in "$PLUGIN_DIR/skills"/*/; do
  skill_name=$(basename "$skill_dir")
  target_skill="$CLAUDE_DIR/skills/$skill_name"
  
  if [ -d "$target_skill" ]; then
    echo -e "  ${YELLOW}↻${NC} Updating skill: $skill_name"
  else
    echo -e "  ${GREEN}+${NC} Installing skill: $skill_name"
  fi
  
  mkdir -p "$target_skill"
  cp -r "$skill_dir"* "$target_skill/"
done

# ─── Install Hooks ────────────────────────────────
echo ""
echo "Installing hooks..."
for hook_file in "$PLUGIN_DIR/hooks"/*.py; do
  hook_name=$(basename "$hook_file")
  echo -e "  ${GREEN}+${NC} Installing hook: $hook_name"
  cp "$hook_file" "$CLAUDE_DIR/hooks/$hook_name"
  chmod +x "$CLAUDE_DIR/hooks/$hook_name"
done

# ─── Install Commands ─────────────────────────────
echo ""
echo "Installing commands..."
for cmd_file in "$PLUGIN_DIR/commands"/*.md; do
  cmd_name=$(basename "$cmd_file")
  echo -e "  ${GREEN}+${NC} Installing command: /$cmd_name"
  cp "$cmd_file" "$CLAUDE_DIR/commands/$cmd_name"
done

# ─── Install settings.json ────────────────────────
echo ""
SETTINGS_FILE="$CLAUDE_DIR/settings.json"
if [ -f "$SETTINGS_FILE" ]; then
  echo -e "${YELLOW}⚠${NC}  settings.json already exists — skipping"
  echo "   To reset: cp $PLUGIN_DIR/settings.json.template $SETTINGS_FILE"
else
  cp "$PLUGIN_DIR/settings.json.template" "$SETTINGS_FILE"
  echo -e "${GREEN}✓${NC} Installed settings.json"
fi

# ─── Summary ──────────────────────────────────────
echo ""
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}✅ Installation complete!${NC}"
echo ""
echo "What was installed:"
echo "  Skills:   $(ls $CLAUDE_DIR/skills/ | wc -l | tr -d ' ') skills"
echo "  Hooks:    $(ls $CLAUDE_DIR/hooks/ | wc -l | tr -d ' ') hooks"
echo "  Commands: $(ls $CLAUDE_DIR/commands/ | wc -l | tr -d ' ') commands"
echo ""
echo "Start using it:"
echo "  cd $TARGET"
echo "  claude"
echo "  /tasks"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

#!/usr/bin/env bash
set -euo pipefail

# Cross-runtime installer and uninstaller for visual-benchmark-design.
# Supports Google Antigravity, OpenAI Codex ($CODEX_HOME or ~/.codex), and Claude Code (~/.claude).

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
SKILL_NAME="visual-benchmark-design"
LEGACY_NAME="section-benchmark-design"
SKILL_SRC="${SCRIPT_DIR}/skills/${SKILL_NAME}"
CODEX_DIR="${CODEX_HOME:-${HOME}/.codex}"
CLAUDE_DIR="${HOME}/.claude"
AGY_PLUGIN_DST="${HOME}/.gemini/config/plugins/${SKILL_NAME}"

TARGET_ANTIGRAVITY=0
TARGET_CODEX=0
TARGET_CLAUDE=0
USE_COPY=0
DRY_RUN=0
UNINSTALL=0
MIGRATE_LEGACY=0

usage() {
  cat <<'EOF'
Usage: ./install.sh [OPTIONS]

Install or uninstall the visual-benchmark-design skill across
Google Antigravity, OpenAI Codex, and Claude Code.

Targets (auto-detects ~/.gemini, $CODEX_HOME/~/.codex, ~/.claude if none specified):
  --antigravity     Antigravity plugin (~/.gemini/config/plugins/visual-benchmark-design)
  --codex           Codex skill ($CODEX_HOME/skills/visual-benchmark-design)
  --claude-code     Claude Code skill (~/.claude/skills/visual-benchmark-design)
  --both            Both Antigravity and Codex
  --all             All three runtimes (Antigravity, Codex, and Claude Code)

Options:
  --uninstall       Remove installed skill/plugin entries for selected targets
  --copy            Copy files instead of symlinking for Codex and Claude Code
  --migrate-legacy  Remove legacy section-benchmark-design skill links/dirs
  --dry-run         Show planned changes without modifying any files
  -h, --help        Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --antigravity) TARGET_ANTIGRAVITY=1 ;;
    --codex) TARGET_CODEX=1 ;;
    --claude-code|--claude) TARGET_CLAUDE=1 ;;
    --both) TARGET_ANTIGRAVITY=1; TARGET_CODEX=1 ;;
    --all) TARGET_ANTIGRAVITY=1; TARGET_CODEX=1; TARGET_CLAUDE=1 ;;
    --uninstall) UNINSTALL=1 ;;
    --copy) USE_COPY=1 ;;
    --migrate-legacy) MIGRATE_LEGACY=1 ;;
    --dry-run) DRY_RUN=1 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 1 ;;
  esac
  shift
done

if [[ $UNINSTALL -eq 0 && ! -f "${SKILL_SRC}/SKILL.md" ]]; then
  echo "Error: cannot find ${SKILL_SRC}/SKILL.md. Run install.sh from the repository root." >&2
  exit 1
fi

if [[ $TARGET_ANTIGRAVITY -eq 0 && $TARGET_CODEX -eq 0 && $TARGET_CLAUDE -eq 0 ]]; then
  [[ -d "${HOME}/.gemini" ]] && TARGET_ANTIGRAVITY=1
  [[ -d "${CODEX_DIR}" ]] && TARGET_CODEX=1
  [[ -d "${CLAUDE_DIR}" ]] && TARGET_CLAUDE=1
  if [[ $TARGET_ANTIGRAVITY -eq 0 && $TARGET_CODEX -eq 0 && $TARGET_CLAUDE -eq 0 ]]; then
    TARGET_ANTIGRAVITY=1
  fi
fi

resolve_dir() {
  local d="$1"
  if [[ -d "$d" ]]; then
    (cd "$d" && pwd -P)
  else
    echo ""
  fi
}

install_antigravity() {
  local dst="${AGY_PLUGIN_DST}"
  local dst_real
  dst_real="$(resolve_dir "$dst")"

  echo "[Antigravity] Target: ${dst}"
  if [[ -n "$dst_real" && "$dst_real" == "$SCRIPT_DIR" ]]; then
    echo "  -> Already located at plugin target directory; skipping copy."
    return 0
  fi

  if [[ $DRY_RUN -eq 1 ]]; then
    echo "  -> [dry-run] Would copy plugin files (excluding .git) from ${SCRIPT_DIR} to ${dst}"
    return 0
  fi

  mkdir -p "$(dirname "$dst")"
  rm -rf "$dst"
  mkdir -p "$dst"
  cp "${SCRIPT_DIR}/plugin.json" "${SCRIPT_DIR}/README.md" "${dst}/"
  if [[ -f "${SCRIPT_DIR}/README.zh-CN.md" ]]; then cp "${SCRIPT_DIR}/README.zh-CN.md" "${dst}/"; fi
  if [[ -f "${SCRIPT_DIR}/LICENSE" ]]; then cp "${SCRIPT_DIR}/LICENSE" "${dst}/"; fi
  if [[ -f "${SCRIPT_DIR}/CHANGELOG.md" ]]; then cp "${SCRIPT_DIR}/CHANGELOG.md" "${dst}/"; fi
  cp -R "${SCRIPT_DIR}/skills" "${dst}/skills"
  if [[ -d "${SCRIPT_DIR}/evals" ]]; then cp -R "${SCRIPT_DIR}/evals" "${dst}/evals"; fi
  echo "  -> Installed Antigravity plugin."
}

uninstall_antigravity() {
  local dst="${AGY_PLUGIN_DST}"
  local dst_real
  dst_real="$(resolve_dir "$dst")"

  echo "[Antigravity] Target: ${dst}"
  if [[ ! -e "$dst" && ! -L "$dst" ]]; then
    echo "  -> Not installed."
    return 0
  fi
  if [[ ! -L "$dst" && -n "$dst_real" && "$dst_real" == "$SCRIPT_DIR" ]]; then
    echo "  -> Target is the current repository checkout; remove it manually if intended."
    return 0
  fi
  if [[ $DRY_RUN -eq 1 ]]; then
    echo "  -> [dry-run] Would remove ${dst}"
    return 0
  fi
  rm -rf "$dst"
  echo "  -> Removed Antigravity plugin."
}

install_skill_dir() {
  local runtime="$1"
  local skills_root="$2"
  local dst="${skills_root}/${SKILL_NAME}"

  echo "[${runtime}] Target: ${dst}"
  if [[ $DRY_RUN -eq 1 ]]; then
    if [[ $USE_COPY -eq 1 ]]; then
      echo "  -> [dry-run] Would copy ${SKILL_SRC} to ${dst}"
    else
      echo "  -> [dry-run] Would symlink ${dst} -> ${SKILL_SRC}"
    fi
    return 0
  fi

  mkdir -p "${skills_root}"
  rm -rf "${dst}"
  if [[ $USE_COPY -eq 1 ]]; then
    cp -R "${SKILL_SRC}" "${dst}"
    echo "  -> Copied skill directory."
  else
    ln -s "${SKILL_SRC}" "${dst}"
    echo "  -> Symlinked ${dst} -> ${SKILL_SRC}"
  fi
}

uninstall_skill_dir() {
  local runtime="$1"
  local skills_root="$2"
  local dst="${skills_root}/${SKILL_NAME}"

  echo "[${runtime}] Target: ${dst}"
  if [[ ! -e "$dst" && ! -L "$dst" ]]; then
    echo "  -> Not installed."
    return 0
  fi
  if [[ $DRY_RUN -eq 1 ]]; then
    echo "  -> [dry-run] Would remove ${dst}"
    return 0
  fi
  rm -rf "${dst}"
  echo "  -> Removed skill."
}

migrate_legacy_paths() {
  local legacy_paths=(
    "${HOME}/.gemini/config/plugins/${LEGACY_NAME}"
    "${HOME}/.agents/skills/${LEGACY_NAME}"
    "${CODEX_DIR}/skills/${LEGACY_NAME}"
    "${CLAUDE_DIR}/skills/${LEGACY_NAME}"
  )
  echo "[Legacy migration] Checking for ${LEGACY_NAME}"
  local found=0
  for p in "${legacy_paths[@]}"; do
    if [[ -e "$p" || -L "$p" ]]; then
      found=1
      if [[ $DRY_RUN -eq 1 ]]; then
        echo "  -> [dry-run] Would remove legacy path ${p}"
      else
        rm -rf "$p"
        echo "  -> Removed legacy path ${p}"
      fi
    fi
  done
  if [[ $found -eq 0 ]]; then
    echo "  -> No legacy ${LEGACY_NAME} paths found."
  fi
}

if [[ $UNINSTALL -eq 1 ]]; then
  if [[ $TARGET_ANTIGRAVITY -eq 1 ]]; then
    uninstall_antigravity
  fi
  if [[ $TARGET_CODEX -eq 1 ]]; then
    uninstall_skill_dir "Codex" "${CODEX_DIR}/skills"
  fi
  if [[ $TARGET_CLAUDE -eq 1 ]]; then
    uninstall_skill_dir "Claude Code" "${CLAUDE_DIR}/skills"
  fi
  if [[ $MIGRATE_LEGACY -eq 1 ]]; then
    migrate_legacy_paths
  fi
else
  if [[ $TARGET_ANTIGRAVITY -eq 1 ]]; then
    install_antigravity
  fi
  if [[ $TARGET_CODEX -eq 1 ]]; then
    install_skill_dir "Codex" "${CODEX_DIR}/skills"
  fi
  if [[ $TARGET_CLAUDE -eq 1 ]]; then
    install_skill_dir "Claude Code" "${CLAUDE_DIR}/skills"
  fi
  if [[ $MIGRATE_LEGACY -eq 1 ]]; then
    migrate_legacy_paths
  fi
fi

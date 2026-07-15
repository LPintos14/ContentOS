#!/bin/sh
# ContentOS installer (ADR-0012).
#
#   curl -fsSL https://raw.githubusercontent.com/LPintos14/ContentOS/main/install.sh | sh
#
# Installs the framework to ~/.contentos, puts a `contentos` command on your PATH,
# and installs the Claude Code skill when ~/.claude exists. Safe to re-run (upgrades
# the framework home; your project instances keep their declared pins — ADR-0005).
#
# Overrides: CONTENTOS_REPO (git URL), CONTENTOS_HOME, CONTENTOS_BIN.
set -eu

REPO="${CONTENTOS_REPO:-https://github.com/LPintos14/ContentOS.git}"
FRAMEWORK_HOME="${CONTENTOS_HOME:-$HOME/.contentos}"
BIN_DIR="${CONTENTOS_BIN:-$HOME/.local/bin}"

command -v git >/dev/null 2>&1 || { echo "contentos: git is required"; exit 1; }
command -v python3 >/dev/null 2>&1 || { echo "contentos: python3 is required"; exit 1; }

if [ -d "$FRAMEWORK_HOME/.git" ]; then
    echo "-> Upgrading framework at $FRAMEWORK_HOME"
    if git -C "$FRAMEWORK_HOME" symbolic-ref -q HEAD >/dev/null; then
        git -C "$FRAMEWORK_HOME" pull --ff-only
    else
        # Pinned/detached framework home (e.g. cloned from a detached source):
        # fetch so upgrades are available; checking out a branch is the user's call.
        git -C "$FRAMEWORK_HOME" fetch --quiet origin || true
        echo "-> (framework home is at a pinned commit; fetched, nothing to fast-forward)"
    fi
else
    echo "-> Installing framework to $FRAMEWORK_HOME"
    git clone --quiet "$REPO" "$FRAMEWORK_HOME"
fi

mkdir -p "$BIN_DIR"
cat > "$BIN_DIR/contentos" <<SHIM
#!/bin/sh
# ContentOS shim — the framework lives at $FRAMEWORK_HOME (install.sh, ADR-0012).
exec python3 "$FRAMEWORK_HOME/orchestrator/contentos.py" "\$@"
SHIM
chmod +x "$BIN_DIR/contentos"
echo "-> Installed command: $BIN_DIR/contentos"

if [ -d "$HOME/.claude" ]; then
    mkdir -p "$HOME/.claude/skills/contentos"
    cp "$FRAMEWORK_HOME/skill/contentos/SKILL.md" "$HOME/.claude/skills/contentos/SKILL.md"
    echo "-> Claude Code skill installed: ~/.claude/skills/contentos"
else
    echo "-> Claude Code not detected (~/.claude missing) — skill not installed."
    echo "   Later: cp $FRAMEWORK_HOME/skill/contentos/SKILL.md ~/.claude/skills/contentos/"
fi

case ":$PATH:" in
    *":$BIN_DIR:"*) ;;
    *) echo ""
       echo "NOTE: $BIN_DIR is not on your PATH. Add this to your shell profile:"
       echo "    export PATH=\"$BIN_DIR:\$PATH\"" ;;
esac

VERSION="$(git -C "$FRAMEWORK_HOME" rev-parse --short HEAD)"
echo ""
echo "ContentOS installed (framework @ $VERSION). Next:"
echo "    contentos init my-project && cd my-project && contentos status"
echo "Then tell your AI agent to take it from there — the skill knows the rest."

#!/bin/bash
# Installs the Timestamp Renders plugin for Marmoset Toolbag 5 (macOS) and
# builds the optional "Toolbag (Timestamp Renders)" launcher app.
#
#   ./install.sh               plugin + launcher
#   ./install.sh --no-launcher plugin only
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
PLUGIN_DIR="$HOME/Library/Application Support/Marmoset Toolbag 5/plugins"
APP_DIR="$HOME/Applications"
APP_NAME="Toolbag (Timestamp Renders).app"

mkdir -p "$PLUGIN_DIR"
cp "$HERE/Timestamp Renders.py" "$PLUGIN_DIR/"
echo "Installed plugin: $PLUGIN_DIR/Timestamp Renders.py"

if [[ "${1:-}" != "--no-launcher" ]]; then
    mkdir -p "$APP_DIR"
    osacompile -o "$APP_DIR/$APP_NAME" "$HERE/launcher/Toolbag (Timestamp Renders).applescript"
    echo "Built launcher:   $APP_DIR/$APP_NAME"
fi

echo "Done. Restart Toolbag, then run Edit > Plugins > Timestamp Renders (or use the launcher)."

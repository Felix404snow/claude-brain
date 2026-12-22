#!/usr/bin/env bash
# Baixa e instala o Claude Brain com um comando só (Linux e macOS):
#   curl -fsSL https://raw.githubusercontent.com/Felix404snow/claude-brain/main/get.sh | bash
set -e
REPO="${CLAUDE_BRAIN_REPO:-Felix404snow/claude-brain}"
command -v python3 >/dev/null || { echo "Falta o python3. Instale e rode de novo."; exit 1; }
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
echo "Baixando o Claude Brain..."
curl -fsSL "https://github.com/$REPO/archive/refs/heads/main.tar.gz" | tar -xz -C "$TMP"
bash "$TMP"/*/install.sh "$@"

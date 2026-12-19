#!/usr/bin/env bash
# Instala o Claude Brain no Linux (e macOS). Uso: ./install.sh
set -e
AQUI="$(cd "$(dirname "$0")" && pwd)"
command -v python3 >/dev/null || { echo "Falta o python3. Instale e rode de novo."; exit 1; }

mkdir -p ~/.local/bin ~/.local/share/claude-hub ~/.local/share/icons ~/.local/share/applications ~/.claude/skills ~/Claude
cp "$AQUI"/bin/* ~/.local/bin/
chmod +x ~/.local/bin/claude-brain ~/.local/bin/claude-hub ~/.local/bin/segredo
cp "$AQUI"/lib/* ~/.local/share/claude-hub/
cp -r "$AQUI"/skills/* ~/.claude/skills/
cp "$AQUI"/icones/*.svg ~/.local/share/icons/

# Regras do Claude: não apaga as suas se já existirem
if [ -e ~/.claude/CLAUDE.md ]; then
  cp "$AQUI"/regras/CLAUDE.md ~/.claude/CLAUDE.brain.md
  echo "Você já tem um ~/.claude/CLAUDE.md. As regras do Brain ficaram em ~/.claude/CLAUDE.brain.md: copie o que quiser."
else
  cp "$AQUI"/regras/CLAUDE.md ~/.claude/CLAUDE.md
fi

# Atalhos no menu (só Linux)
if [ "$(uname)" = "Linux" ]; then
  cat > ~/.local/share/applications/claude-brain.desktop <<FIM
[Desktop Entry]
Type=Application
Name=Claude Brain
Comment=Notas, diário e conversas do Claude
Exec=$HOME/.local/bin/claude-brain
Icon=$HOME/.local/share/icons/claude-brain.svg
Terminal=false
Categories=Development;Utility;
FIM
  cat > ~/.local/share/applications/claude-hub.desktop <<FIM
[Desktop Entry]
Type=Application
Name=Claude Hub
Comment=Conversas e pastas do Claude Code
Exec=$HOME/.local/bin/claude-hub
Icon=$HOME/.local/share/icons/claude-hub.svg
Terminal=true
Categories=Development;Utility;
FIM
fi

case ":$PATH:" in *":$HOME/.local/bin:"*) ;; *) echo "Atenção: coloque ~/.local/bin no PATH (adicione  export PATH=\"\$HOME/.local/bin:\$PATH\"  no seu ~/.bashrc).";; esac
echo "Pronto. Abra com:  claude-brain   (app)   ou   claude-hub   (conversas no terminal)"

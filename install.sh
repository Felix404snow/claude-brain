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

# Regras do Claude (o que ele lê em toda conversa): entram no seu CLAUDE.md sem apagar o que já estava lá
python3 "$AQUI"/regras-juntar.py "$AQUI"/regras/CLAUDE.md ~/.claude/CLAUDE.md
command -v update-desktop-database >/dev/null && update-desktop-database ~/.local/share/applications 2>/dev/null || true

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
StartupNotify=true
Categories=Development;Utility;
FIM
  # Ícones na área de trabalho (se a pasta existir)
  AREA="$(command -v xdg-user-dir >/dev/null && xdg-user-dir DESKTOP || echo "$HOME/Desktop")"
  if [ -d "$AREA" ] && [ "$AREA" != "$HOME" ]; then
    for a in claude-brain claude-hub; do
      cp ~/.local/share/applications/$a.desktop "$AREA/$a.desktop"
      chmod +x "$AREA/$a.desktop"
      command -v gio >/dev/null && gio set "$AREA/$a.desktop" metadata::trusted true 2>/dev/null || true
    done
    echo "Ícones criados na área de trabalho. Para fixar no painel: abra o app, clique com o botão direito no ícone dele e escolha Fixar."
  fi
fi

case ":$PATH:" in *":$HOME/.local/bin:"*) ;; *) echo "Atenção: coloque ~/.local/bin no PATH (adicione  export PATH=\"\$HOME/.local/bin:\$PATH\"  no seu ~/.bashrc).";; esac
echo "Pronto. Abra com:  claude-brain   (app)   ou   claude-hub   (conversas no terminal)"

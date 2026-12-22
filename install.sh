#!/usr/bin/env bash
# Instala o Claude Brain no Linux (e macOS). Uso: ./install.sh [--sem-hub] [--sem-fixar]
#   --sem-hub    não baixa o Claude Hub junto
#   --sem-fixar  não fixa os ícones na barra de tarefas
set -e
HUB=1; FIXAR=1
for a in "$@"; do case "$a" in --sem-hub) HUB=0;; --sem-fixar) FIXAR=0;; esac; done
AQUI="$(cd "$(dirname "$0")" && pwd)"
command -v python3 >/dev/null || { echo "Falta o python3. Instale e rode de novo."; exit 1; }

mkdir -p ~/.local/bin ~/.local/share/claude-hub ~/.local/share/icons ~/.local/share/applications ~/.claude/skills ~/Claude
cp "$AQUI"/bin/* ~/.local/bin/
chmod +x ~/.local/bin/claude-brain ~/.local/bin/segredo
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
  # Ícones na área de trabalho (se a pasta existir)
  AREA="$(command -v xdg-user-dir >/dev/null && xdg-user-dir DESKTOP || echo "$HOME/Desktop")"
  if [ -d "$AREA" ] && [ "$AREA" != "$HOME" ]; then
    for a in claude-brain; do
      cp ~/.local/share/applications/$a.desktop "$AREA/$a.desktop"
      chmod +x "$AREA/$a.desktop"
      command -v gio >/dev/null && gio set "$AREA/$a.desktop" metadata::trusted true 2>/dev/null || true
    done
  fi

  # Barra de tarefas
  if [ "$FIXAR" = 1 ]; then
    python3 "$AQUI"/fixar.py claude-brain.desktop && echo "Claude Brain fixado na barra de tarefas." \
      || echo "Este sistema não deixa fixar sozinho: abra o Claude Brain, clique com o botão direito no ícone dele na barra e escolha Fixar."
  fi
fi

case ":$PATH:" in *":$HOME/.local/bin:"*) ;; *) echo "Atenção: coloque ~/.local/bin no PATH (adicione  export PATH=\"\$HOME/.local/bin:\$PATH\"  no seu ~/.bashrc).";; esac
echo "Claude Brain pronto. Abra pelo ícone ou digite:  claude-brain"

# Claude Hub (recomendado): lista das conversas, em https://github.com/Felix404snow/claude-hub
# Se o download falhar, o Brain continua instalado e funcionando
if [ "$HUB" = 1 ]; then
  echo; TMPHUB="$(mktemp -d)"
  if curl -fsSL https://raw.githubusercontent.com/Felix404snow/claude-hub/main/get.sh -o "$TMPHUB/get.sh"; then
    [ "$FIXAR" = 1 ] && OPCAO="" || OPCAO="--sem-fixar"
    bash "$TMPHUB/get.sh" $OPCAO || echo "O Claude Hub não instalou. O Brain funciona sem ele; tente depois: https://github.com/Felix404snow/claude-hub"
  else
    echo "Não consegui baixar o Claude Hub. O Brain funciona sem ele; tente depois: https://github.com/Felix404snow/claude-hub"
  fi
  rm -rf "$TMPHUB"
fi

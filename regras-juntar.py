"""Coloca as regras do Claude Brain dentro do CLAUDE.md do usuário (as instruções que o Claude lê em toda conversa).
Uso: python regras-juntar.py <regras/CLAUDE.md> <~/.claude/CLAUDE.md>
As regras ficam entre duas marcas; rodar de novo só atualiza esse trecho e não mexe no resto do arquivo."""
import os, shutil, sys, time
novo, alvo = sys.argv[1], os.path.expanduser(sys.argv[2])
INI, FIM = "<!-- claude-brain:inicio -->", "<!-- claude-brain:fim -->"
bloco = INI + "\n" + open(novo, encoding="utf-8").read().strip() + "\n" + FIM + "\n"
os.makedirs(os.path.dirname(alvo), exist_ok=True)
atual = open(alvo, encoding="utf-8").read() if os.path.exists(alvo) else ""
if atual.strip():
    shutil.copy(alvo, alvo + ".antes-do-brain-" + time.strftime("%Y%m%d-%H%M%S"))     # cópia de segurança
if INI in atual and FIM in atual:
    a, b = atual.index(INI), atual.index(FIM) + len(FIM)
    final = atual[:a] + bloco.rstrip("\n") + atual[b:]
elif atual.strip() == open(novo, encoding="utf-8").read().strip():
    final = bloco                                              # já eram as regras do Brain, sem as marcas
else:
    final = (atual.rstrip("\n") + "\n\n" if atual.strip() else "") + bloco
open(alvo, "w", encoding="utf-8").write(final)
print("Regras do Claude atualizadas em", alvo)

# Claude Brain

A memória do [Claude Code](https://claude.com/claude-code) no seu computador: um app local onde ficam as notas, o diário e os cards de cada projeto, mais um cofre de chaves que nunca mostra os valores.

Funciona em **Linux** e **Windows** (e deve funcionar no macOS). Só precisa do Python 3: não instala nenhuma biblioteca, exceto `windows-curses` no Windows.

![Tela inicial do Claude Brain](docs/inicio.png)

## Instalar com um comando

**Linux / macOS** (no terminal):

```bash
curl -fsSL https://raw.githubusercontent.com/Felix404snow/claude-brain/main/get.sh | bash
```

**Windows** (no PowerShell):

```powershell
irm https://raw.githubusercontent.com/Felix404snow/claude-brain/main/get.ps1 | iex
```

O instalador coloca os programas no lugar, cria os atalhos **Claude Brain** e **Claude Hub** no menu de aplicativos (Linux) ou no Menu Iniciar (Windows) e adiciona as regras do Brain ao seu `~/.claude/CLAUDE.md`, que é o arquivo de instruções que o Claude Code lê em toda conversa. O que você já tinha nesse arquivo continua lá, e uma cópia de segurança é feita antes.

## O que vem junto

| Programa | O que faz |
|---|---|
| `claude-brain` | App no navegador (em `127.0.0.1:8765`) com projetos, cards ligados entre si, ideias com status, histórico de versões e backups. Também é o comando que o Claude usa para registrar o que fez. |
| `claude-hub` | Lista no terminal das suas conversas e pastas do Claude Code. Navegue com as setas e Enter. |
| `segredo` | Cofre de chaves de API. O Claude usa as chaves com `segredo run <servico> -- <comando>` sem nunca ver o valor. |

Também instala as regras do Claude (`CLAUDE.md`) e quatro skills (`cerebro`, `segredos`, `squarecloud`, `cloudflare`) que ensinam o Claude a usar tudo isso sozinho.

## Telas

| Projeto | Ideias e sugestões |
|---|---|
| ![Página de um projeto](docs/projeto.png) | ![Ideias e sugestões](docs/ideias.png) |

## Instalar pelo código

**Linux / macOS**

```bash
git clone https://github.com/Felix404snow/claude-brain.git
cd claude-brain
./install.sh
```

**Windows** (PowerShell)

```powershell
git clone https://github.com/Felix404snow/claude-brain.git
cd claude-brain
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Depois abra com `claude-brain`.

## Onde ficam as coisas

| Pasta | Conteúdo |
|---|---|
| `~/Claude/` | Seus dados: projetos, cards, diários, histórico e lixeira. É só Markdown, dá para abrir em qualquer editor. |
| `~/.local/bin/` | Os três programas. |
| `~/.local/share/claude-hub/` | Bibliotecas e a página do app. |
| `~/.config/claude-secrets/` | O cofre de chaves. Nunca suba essa pasta para lugar nenhum. |
| `~/.claude/` | Regras (`CLAUDE.md`) e skills do Claude. |

No Windows, `~` é a sua pasta de usuário (`C:\Users\voce`).

## Uso rápido

```bash
claude-brain projetos                         # lista os projetos
claude-brain projeto "Meu site" "O que é"     # cria um projeto
echo "texto" | claude-brain card meu-site mudanca "Título" --tags deploy
claude-brain snapshot "o que mudou"           # salva uma versão
segredo set openai OPENAI_API_KEY             # guarda uma chave (cola quando pedir)
segredo run openai -- python meu_script.py    # usa a chave sem mostrar
```

## Estado

Feito e usado no Linux Mint. A versão para Windows foi adaptada mas ainda não foi testada num Windows de verdade: se algo falhar, abra uma issue.

<p align="center"><b>🇧🇷 Português</b> &nbsp;|&nbsp; <a href="README.en.md">🇺🇸 English</a></p>

![Claude Brain](docs/capa.png)

# Claude Brain

A memória do [Claude Code](https://claude.com/claude-code) no seu computador: um app local onde ficam as notas, o diário e os cards de cada projeto, mais um cofre de chaves que nunca mostra os valores.

Feito para **Linux** (criado e usado todo dia no Linux Mint). Só precisa do Python 3, que já vem no sistema: não instala nenhuma biblioteca. Há também uma versão adaptada para Windows.

![Tela inicial do Claude Brain](docs/inicio.png)

## Recomendado: Claude Hub

O [**Claude Hub**](https://github.com/Felix404snow/claude-hub) mostra todas as suas conversas do Claude Code numa lista: escolha com as setas e continue de onde parou, com as notas do Brain ao lado. **O instalador abaixo já baixa e instala os dois.**

[![Claude Hub](https://raw.githubusercontent.com/Felix404snow/claude-hub/main/docs/inicio.pt.png)](https://github.com/Felix404snow/claude-hub)

Só quer o Brain? No Linux, termine o comando com `| bash -s -- --sem-hub`.

## Instalação

Precisa de: [Claude Code](https://claude.com/claude-code) instalado e **Python 3**.

### 🐧 Linux

1. Abra o terminal (`Ctrl+Alt+T`).
2. Cole este comando e aperte Enter:

```bash
curl -fsSL https://raw.githubusercontent.com/Felix404snow/claude-brain/main/get.sh | bash
```

3. Pronto: os ícones **Claude Brain** e **Claude Hub** aparecem na área de trabalho, no menu de aplicativos e fixados na barra de tarefas. Também dá para digitar `claude-brain` no terminal.

A fixação é automática no Cinnamon (Linux Mint), no GNOME (Ubuntu) e, na maioria dos casos, no KDE. Nos outros: abra o app, clique com o botão direito no ícone dele no painel e escolha **Fixar no painel** (o nome muda um pouco em cada sistema).

Não pede senha e não instala nada no sistema: tudo fica na sua pasta de usuário. Se aparecer o aviso de que `~/.local/bin` não está no PATH, rode isto e abra o terminal de novo:

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
```

O mesmo comando serve para o macOS.

### 🪟 Windows

1. Instale o [Python 3](https://www.python.org/downloads/) e marque **Add python.exe to PATH** no instalador.
2. Abra o **PowerShell** (Menu Iniciar → digite `powershell`).
3. Cole este comando e aperte Enter:

```powershell
irm https://raw.githubusercontent.com/Felix404snow/claude-brain/main/get.ps1 | iex
```

4. Pronto: os ícones **Claude Brain** e **Claude Hub** aparecem na Área de Trabalho e no Menu Iniciar. Para usar o comando `claude-brain`, feche e abra o PowerShell.

Para deixar fixado embaixo: clique com o botão direito no ícone e escolha **Fixar na barra de tarefas**.

> A versão para Windows foi adaptada do Linux e ainda não foi testada num Windows de verdade. Se algo falhar, abra uma [issue](https://github.com/Felix404snow/claude-brain/issues).

### Instalar pelo código (opcional)

Para quem prefere baixar o repositório antes:

```bash
git clone https://github.com/Felix404snow/claude-brain.git
cd claude-brain
./install.sh                                              # Linux e macOS
powershell -ExecutionPolicy Bypass -File .\install.ps1    # Windows
```

### O que o instalador faz

Coloca os três programas em `~/.local/bin`, cria os ícones **Claude Brain** e **Claude Hub** no menu e na área de trabalho e adiciona as regras do Brain ao seu `~/.claude/CLAUDE.md`, que é o arquivo de instruções que o Claude Code lê em toda conversa. O que você já tinha nesse arquivo continua lá, e uma cópia de segurança é feita antes.

## O que vem junto

| Programa | O que faz |
|---|---|
| `claude-brain` | App no navegador (em `127.0.0.1:8765`) com projetos, cards ligados entre si, ideias com status, histórico de versões e backups. Também é o comando que o Claude usa para registrar o que fez. |
| `claude-hub` | Lista no terminal das suas conversas e pastas do Claude Code. Baixado do [repositório próprio](https://github.com/Felix404snow/claude-hub). |
| `segredo` | Cofre de chaves de API. O Claude usa as chaves com `segredo run <servico> -- <comando>` sem nunca ver o valor. |

Também instala as regras do Claude (`CLAUDE.md`) e seis skills, que são instruções que o Claude carrega só quando precisa:

| Skill | Para quê |
|---|---|
| `cerebro` | Registrar o que fez, pensou e sugeriu no Brain. |
| `economia` | Gastar menos tokens: ler só o trecho necessário, cortar saída de comandos, guardar o que aprendeu para não explorar de novo. |
| `design` | Fazer sites e telas com aparência profissional e guardar cores e estilo como contexto do projeto. |
| `segredos` | Usar chaves do cofre sem ver os valores. |
| `squarecloud` | Deploy na Square Cloud. |
| `cloudflare` | Domínios e DNS na Cloudflare. |

## Telas

Todas as telas abaixo usam dados de exemplo.

| Projeto | Ideias e sugestões |
|---|---|
| ![Página de um projeto](docs/projeto.png) | ![Ideias e sugestões](docs/ideias.png) |
| Cada projeto tem notas, diário e cards. | O Claude sugere, você aprova e ele faz. |

| Chaves | Grafo |
|---|---|
| ![Cofre de chaves](docs/chaves.png) | ![Grafo de ligações](docs/grafo.png) |
| Só nomes e status. O valor nunca aparece. | Como os cards se ligam entre si. |

| Contextos | Mudanças |
|---|---|
| ![Contextos por tópico](docs/contextos.png) | ![Histórico de mudanças](docs/mudancas.png) |
| O que já foi decidido, por tópico (cores viram paleta). | Cada versão salva, com título, para ver e restaurar. |

| Um card aberto |
|---|
| ![Card aberto](docs/card.png) |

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

## Licença

[MIT](LICENSE). Você pode usar, copiar, modificar e distribuir à vontade, **desde que mantenha os créditos**: o aviso de copyright e o arquivo `LICENSE` precisam continuar junto com qualquer cópia ou versão modificada.

Se usar o Claude Brain no seu projeto, um link para [github.com/Felix404snow/claude-brain](https://github.com/Felix404snow/claude-brain) é bem-vindo.

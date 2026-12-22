<p align="center"><a href="README.md">🇧🇷 Português</a> &nbsp;|&nbsp; <b>🇺🇸 English</b></p>

![Claude Brain](docs/capa.png)

# Claude Brain

A memory for [Claude Code](https://claude.com/claude-code) on your computer: a local app that keeps the notes, journal and cards of each project, plus a key vault that never shows the values.

Made for **Linux** (built and used every day on Linux Mint). It only needs Python 3, which already comes with the system: no libraries to install. There is also a version adapted for Windows.

> **Note:** the app interface, the commands and the rules given to Claude are written in Brazilian Portuguese. The screenshots below show the app as it is.

![Claude Brain home screen](docs/inicio.png)

## Recommended: Claude Hub

[**Claude Hub**](https://github.com/Felix404snow/claude-hub) shows all your Claude Code conversations in a list: pick one with the arrow keys and continue where you stopped, with the Brain notes next to it. **The installer below already downloads and installs both.**

[![Claude Hub](https://raw.githubusercontent.com/Felix404snow/claude-hub/main/docs/inicio.en.png)](https://github.com/Felix404snow/claude-hub)

Only want the Brain? On Linux, end the command with `| bash -s -- --sem-hub`.

## Installation

You need: [Claude Code](https://claude.com/claude-code) installed and **Python 3**.

### 🐧 Linux

1. Open the terminal (`Ctrl+Alt+T`).
2. Paste this command and press Enter:

```bash
curl -fsSL https://raw.githubusercontent.com/Felix404snow/claude-brain/main/get.sh | bash
```

3. Done: the **Claude Brain** and **Claude Hub** icons appear on the desktop, in the applications menu and pinned to the taskbar. You can also type `claude-brain` in the terminal.

Pinning is automatic on Cinnamon (Linux Mint), GNOME (Ubuntu) and, in most cases, KDE. On others: open the app, right-click its icon on the panel and choose **Pin to panel** (the name changes a little on each system).

It asks for no password and installs nothing system-wide: everything stays in your user folder. If you see the warning that `~/.local/bin` is not in the PATH, run this and open the terminal again:

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
```

The same command works on macOS.

### 🪟 Windows

1. Install [Python 3](https://www.python.org/downloads/) and tick **Add python.exe to PATH** in the installer.
2. Open **PowerShell** (Start Menu → type `powershell`).
3. Paste this command and press Enter:

```powershell
irm https://raw.githubusercontent.com/Felix404snow/claude-brain/main/get.ps1 | iex
```

4. Done: the **Claude Brain** and **Claude Hub** icons appear on the Desktop and in the Start Menu. To use the `claude-brain` command, close and reopen PowerShell.

To keep it pinned at the bottom: right-click the icon and choose **Pin to taskbar**.

> The Windows version was adapted from the Linux one and has not been tested on a real Windows machine yet. If something fails, open an [issue](https://github.com/Felix404snow/claude-brain/issues).

### Install from source (optional)

If you prefer to download the repository first:

```bash
git clone https://github.com/Felix404snow/claude-brain.git
cd claude-brain
./install.sh                                              # Linux and macOS
powershell -ExecutionPolicy Bypass -File .\install.ps1    # Windows
```

### What the installer does

It puts the three programs in `~/.local/bin`, creates the **Claude Brain** and **Claude Hub** icons in the menu and on the desktop, and adds the Brain rules to your `~/.claude/CLAUDE.md`, the instructions file Claude Code reads in every conversation. Whatever you already had in that file stays there, and a backup copy is made first.

## What is included

| Program | What it does |
|---|---|
| `claude-brain` | App in the browser (at `127.0.0.1:8765`) with projects, cards linked to each other, ideas with status, version history and backups. It is also the command Claude uses to record what it did. |
| `claude-hub` | Terminal list of your Claude Code conversations and folders. Downloaded from [its own repository](https://github.com/Felix404snow/claude-hub). |
| `segredo` | API key vault. Claude uses the keys with `segredo run <service> -- <command>` without ever seeing the value. |

It also installs the rules for Claude (`CLAUDE.md`) and six skills, which are instructions Claude loads only when it needs them:

| Skill | What for |
|---|---|
| `cerebro` | Recording what it did, thought and suggested in the Brain. |
| `economia` | Spending fewer tokens: reading only the needed part, trimming command output, saving what it learned so it does not explore again. |
| `design` | Building sites and screens that look professional, and saving colors and style as project context. |
| `segredos` | Using keys from the vault without seeing the values. |
| `squarecloud` | Deploying to Square Cloud. |
| `cloudflare` | Domains and DNS on Cloudflare. |

## Screens

All screens below use sample data.

| Project | Ideas and suggestions |
|---|---|
| ![A project page](docs/projeto.png) | ![Ideas and suggestions](docs/ideias.png) |
| Each project has notes, a journal and cards. | Claude suggests, you approve and it does the work. |

| Keys | Graph |
|---|---|
| ![Key vault](docs/chaves.png) | ![Link graph](docs/grafo.png) |
| Only names and status. The value never shows. | How the cards link to each other. |

| Contexts | Changes |
|---|---|
| ![Contexts by topic](docs/contextos.png) | ![Change history](docs/mudancas.png) |
| What has already been decided, by topic (colors become a palette). | Every saved version, with a title, to view and restore. |

| An open card |
|---|
| ![Open card](docs/card.png) |

## Where things are kept

| Folder | Contents |
|---|---|
| `~/Claude/` | Your data: projects, cards, journals, history and trash. It is plain Markdown, so any editor can open it. |
| `~/.local/bin/` | The three programs. |
| `~/.local/share/claude-hub/` | Libraries and the app page. |
| `~/.config/claude-secrets/` | The key vault. Never upload this folder anywhere. |
| `~/.claude/` | Claude's rules (`CLAUDE.md`) and skills. |

On Windows, `~` is your user folder (`C:\Users\you`).

## Quick use

```bash
claude-brain projetos                         # list the projects
claude-brain projeto "My site" "What it is"   # create a project
echo "text" | claude-brain card my-site mudanca "Title" --tags deploy
claude-brain snapshot "what changed"          # save a version
segredo set openai OPENAI_API_KEY             # store a key (paste it when asked)
segredo run openai -- python my_script.py     # use the key without showing it
```

## Status

Built and used on Linux Mint. The Windows version was adapted but has not been tested on a real Windows machine yet: if something fails, open an issue.

## License

[MIT](LICENSE). You may use, copy, modify and distribute it freely, **as long as you keep the credits**: the copyright notice and the `LICENSE` file must stay with any copy or modified version.

If you use Claude Brain in your project, a link to [github.com/Felix404snow/claude-brain](https://github.com/Felix404snow/claude-brain) is welcome.

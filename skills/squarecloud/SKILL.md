---
name: squarecloud
description: Fazer deploy, atualizar, ver logs, reiniciar ou configurar apps (bots, sites, APIs) na Square Cloud. Use quando o usuário disser "sobe pra Square Cloud", "faz deploy", "atualiza o bot", "ver logs do app", ou mencionar squarecloud.app.
---

# Square Cloud

Docs (se algo falhar, busque aqui antes de chutar): `curl -sL 'https://docs.squarecloud.app/.well-known/search?q=<termos>'`

## Antes
1. Leia `~/Claude/projetos/<projeto>/NOTAS.md`: pode já ter o **ID do app**.
2. Chave: `segredo has squarecloud SQUARECLOUD_API_KEY`. Se não tiver, peça ao usuário rodar
   `segredo set squarecloud SQUARECLOUD_API_KEY` (chave em squarecloud.app/en/account/security). Ver skill `segredos`.
3. CLI: `command -v squarecloud` ou instalar: `curl -fsSL https://cli.squarecloud.app/install | bash`.

## Arquivo `squarecloud.app` (na raiz do projeto)
`KEY=VALUE` por linha, sem espaços nem aspas. Obrigatórios: `MAIN` (ou `RUNTIME`), `MEMORY` (MB), `VERSION=recommended`, `DISPLAY_NAME`.
Site/API: `SUBDOMAIN=<nome>` e o app deve escutar na **porta 80**. Opcionais: `START`, `AUTORESTART=true`, `DESCRIPTION`.

```
MAIN=index.js
MEMORY=512
VERSION=recommended
DISPLAY_NAME=Meu bot
AUTORESTART=true
```
Crie `squarecloud.ignore` (sintaxe .gitignore) com `.env`, `node_modules`, `.venv`, `__pycache__`, `.git`.

## Comandos (sempre via cofre)
```bash
segredo run squarecloud -- squarecloud upload                    # 1ª vez: cria o app (anote o ID!)
segredo run squarecloud -- squarecloud commit <APP_ID> --restart # atualizar código
segredo run squarecloud -- squarecloud app logs --app <APP_ID>
segredo run squarecloud -- squarecloud app restart --app <APP_ID>
segredo run squarecloud -- squarecloud app env set --app <APP_ID> --from-file .env
```
Use `squarecloud --help` / `<cmd> --help` se um comando mudar.
API direta: `https://api.squarecloud.app/v2/...` com header `Authorization: $SQUARECLOUD_API_KEY` (sem "Bearer").

## Depois
- Salve o **APP_ID**, subdomínio/URL e como atualizar no `NOTAS.md` do projeto; registre o deploy no `DIARIO.md` (skill `cerebro`).
- Variáveis de ambiente mudam só após restart. Upload novo = app novo sem as variáveis antigas.

---
name: segredos
description: Usar chaves de API e tokens (Cloudflare, Square Cloud, Discord, OpenAI etc.) guardadas no cofre local `segredo` sem expor os valores. Use sempre que uma tarefa precisar de uma chave, token, senha de serviço ou variável de ambiente secreta, ou quando o usuário quiser guardar uma.
---

# Cofre `segredo`

Arquivos em `~/.config/claude-secrets/<servico>.env` (permissão 600).
**Proibido:** ler, `cat`, `grep`, `source`, `echo $VAR` ou imprimir esses valores; colocá-los em código, notas, commits ou na resposta.

## Ver o que existe (só nomes)
```bash
segredo list            # ex.: cloudflare: CLOUDFLARE_API_TOKEN
segredo has squarecloud SQUARECLOUD_API_KEY && echo tem
```

## Usar
```bash
segredo run <servico> -- <comando>
segredo run cloudflare,squarecloud -- ./deploy.sh
segredo run cloudflare -- bash -c 'curl -s -H "Authorization: Bearer $CLOUDFLARE_API_TOKEN" ...'
```
Dentro do `bash -c '...'` use aspas simples para a variável ser expandida só lá dentro.
Ao mostrar saída de comandos, não exiba cabeçalhos ou respostas que contenham o token.

## Guardar uma chave nova
Quem digita é o usuário (o valor não deve passar pelo chat). Peça para ele rodar num terminal (Ctrl+Alt+T):
```
segredo set <servico> <NOME_DA_VARIAVEL>
```
Se o usuário colar uma chave no chat mesmo assim: avise que ela ficou no histórico e recomende gerar outra.

## Nomes padrão
| Serviço | Variáveis |
|---|---|
| squarecloud | `SQUARECLOUD_API_KEY` |
| cloudflare | `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID` |
| discord | `DISCORD_TOKEN` |
| github | `GH_TOKEN` |

Para .env de um projeto que precisa das chaves em runtime: gere o arquivo com `segredo run x -- bash -c 'printf "TOKEN=%s\n" "$TOKEN" > .env'`, confirme que `.env` está no `.gitignore` e no `squarecloud.ignore`.

## Chaves no Brain (consulte antes de pedir)
```bash
claude-brain chaves                       # o que existe, status (ok/falhou), projetos e apps/domínios encontrados
claude-brain chave-testar <servico>       # testa na API real (cloudflare, squarecloud, discord, github, openai, anthropic)
claude-brain chave-usar <servico> <projeto> "<onde hospeda / app / domínio>"   # registra o uso
```
- Chave já salva e "ok" serve para qualquer projeto da mesma conta: reutilize, não peça outra.
- Só peça chave nova se não existir, falhar no teste ou o projeto for de outra conta. O usuário cola em **Brain → Chaves → Nova chave**; nunca peça para colar no chat.
- No contexto de deploy do projeto, linke `[[Chave <servico>]]`.
- Erro de autenticação/permissão ao usar: `claude-brain chave-marcar <servico> <invalida|sem-permissao|sem-resposta|falhou> "<motivo: o que tentou, qual permissão falta>" [projeto]`. Não fique tentando de novo com a mesma chave; diga ao usuário o que precisa (ex.: "o token da Cloudflare precisa de Zone:DNS:Edit").

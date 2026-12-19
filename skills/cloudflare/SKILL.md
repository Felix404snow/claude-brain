---
name: cloudflare
description: Gerenciar domínios e DNS na Cloudflare (criar/editar/apagar registros A, CNAME, TXT, apontar domínio para Square Cloud ou outro host, ver zonas, limpar cache). Use quando o usuário falar de domínio, DNS, subdomínio, apontar site, Cloudflare.
---

# Cloudflare (API v4)

Token no cofre: `segredo has cloudflare CLOUDFLARE_API_TOKEN`. Se faltar, peça ao usuário criar em
dash.cloudflare.com → My Profile → API Tokens (modelo "Edit zone DNS") e rodar `segredo set cloudflare CLOUDFLARE_API_TOKEN`.

Helper (sempre assim, o token nunca aparece):
```bash
cf(){ segredo run cloudflare -- bash -c 'curl -sS -H "Authorization: Bearer $CLOUDFLARE_API_TOKEN" -H "Content-Type: application/json" "$@"' _ "$@"; }
API=https://api.cloudflare.com/client/v4
```

## Receitas
```bash
cf "$API/user/tokens/verify" | python3 -m json.tool          # testar token
cf "$API/zones?name=exemplo.com" | python3 -c 'import sys,json;print(json.load(sys.stdin)["result"][0]["id"])'  # ZONE_ID
cf "$API/zones/$ZONE/dns_records?per_page=100" | python3 -c 'import sys,json;[print(r["id"],r["type"],r["name"],r["content"],r["proxied"]) for r in json.load(sys.stdin)["result"]]'
cf -X POST "$API/zones/$ZONE/dns_records" -d '{"type":"CNAME","name":"app","content":"destino.exemplo","proxied":true,"ttl":1}'
cf -X PATCH "$API/zones/$ZONE/dns_records/$REC" -d '{"content":"1.2.3.4"}'
cf -X DELETE "$API/zones/$ZONE/dns_records/$REC"
cf -X POST "$API/zones/$ZONE/purge_cache" -d '{"purge_everything":true}'
```

## Regras
- **Antes de apagar ou alterar** um registro existente, mostre o registro atual e confirme com o usuário.
- Domínio personalizado na Square Cloud: siga a doc deles (busque "custom domain") para saber o CNAME/valor exato.
- Anote ZONE_ID e registros importantes no `NOTAS.md` do projeto (skill `cerebro`), nunca o token.

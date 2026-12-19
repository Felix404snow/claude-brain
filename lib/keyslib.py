"""Chaves no Brain: so nomes, status e onde sao usadas. Os valores ficam no cofre `segredo` e nunca passam por aqui
(exceto ao salvar, direto para o stdin do `segredo set`)."""
import json, os, re, subprocess, sys

import vaultlib as V

SEGREDO = os.path.expanduser("~/.local/bin/segredo")
DIR = "chaves"
PADRAO = {"cloudflare": "CLOUDFLARE_API_TOKEN", "squarecloud": "SQUARECLOUD_API_KEY", "discord": "DISCORD_TOKEN",
          "github": "GITHUB_TOKEN", "openai": "OPENAI_API_KEY", "anthropic": "ANTHROPIC_API_KEY"}
NOME = re.compile(r"^[a-z0-9_.-]+$")

# roda DENTRO de `segredo run`; imprime so dados nao secretos
TESTE = r'''
import json, os, sys, urllib.request, urllib.error
svc, vars_ = sys.argv[1], sys.argv[2:]
def get(url, headers):
    req = urllib.request.Request(url, headers=dict(headers, **{"User-Agent": "brain-keycheck"}))
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, {}
    except Exception as e:
        return 0, {"erro": type(e).__name__}
def val(*names):
    for n in list(names) + vars_:
        if os.environ.get(n):
            return os.environ[n]
    return ""
out = {"ok": False, "code": 0, "info": [], "msg": ""}
if svc == "cloudflare":
    h = {"Authorization": "Bearer " + val("CLOUDFLARE_API_TOKEN")}
    c, d = get("https://api.cloudflare.com/client/v4/zones?per_page=50", h)
    out.update(ok=c == 200 and bool(d.get("success")), code=c, info=["domínio: " + z["name"] for z in d.get("result") or []])
    if not out["ok"]:
        c2, d2 = get("https://api.cloudflare.com/client/v4/user/tokens/verify", h)
        out.update(ok=c2 == 200 and bool(d2.get("success")), code=c2)
        if out["ok"]: out.update(ok=False, parcial=True, msg="token válido, mas sem permissão para ver os domínios (falta Zone:Read)")
elif svc == "squarecloud":
    c, d = get("https://api.squarecloud.app/v2/users/me", {"Authorization": val("SQUARECLOUD_API_KEY")})
    r = d.get("response") or {}
    out.update(ok=c == 200, code=c, info=["app: %s (%s)" % (a.get("name"), a.get("id")) for a in r.get("applications") or []])
    plan = (r.get("user") or {}).get("plan") or {}
    if plan.get("name"): out["info"].insert(0, "plano: " + str(plan["name"]))
elif svc == "discord":
    c, d = get("https://discord.com/api/v10/users/@me", {"Authorization": "Bot " + val("DISCORD_TOKEN")})
    out.update(ok=c == 200, code=c, info=["bot: " + d["username"]] if d.get("username") else [])
elif svc == "github":
    c, d = get("https://api.github.com/user", {"Authorization": "Bearer " + val("GITHUB_TOKEN")})
    out.update(ok=c == 200, code=c, info=["usuário: " + d["login"]] if d.get("login") else [])
elif svc == "openai":
    c, d = get("https://api.openai.com/v1/models", {"Authorization": "Bearer " + val("OPENAI_API_KEY")})
    out.update(ok=c == 200, code=c)
elif svc == "anthropic":
    c, d = get("https://api.anthropic.com/v1/models", {"x-api-key": val("ANTHROPIC_API_KEY"), "anthropic-version": "2023-06-01"})
    out.update(ok=c == 200, code=c)
else:
    out.update(msg="sem teste automático para este serviço", code=-1)
if not out["ok"] and out["code"] != -1 and not out.get("parcial"):
    c = out["code"]
    out["motivo"] = ("sem resposta do serviço (internet ou serviço fora do ar)" if c == 0 else
                     "chave inválida, expirada ou revogada (erro %d)" % c if c in (400, 401) else
                     "chave sem permissão suficiente (erro 403)" if c == 403 else "o serviço respondeu erro %d" % c)
print(json.dumps(out, ensure_ascii=False))
'''

STATUS = {"ok": "Funciona", "invalida": "Inválida", "sem-permissao": "Sem permissão", "sem-resposta": "Sem resposta",
          "falhou": "Não funciona", "nao-testada": "Não testada"}


def _status(res):
    if res.get("ok"):
        return "ok", ""
    if res.get("parcial"):
        return "sem-permissao", res.get("msg", "")
    c = res.get("code")
    st = "sem-resposta" if c == 0 else "invalida" if c in (400, 401) else "sem-permissao" if c == 403 else "falhou"
    return st, res.get("motivo") or res.get("msg") or ""


def _problema(body, texto):
    old = re.search(r"## Problemas\n(.*?)(?=\n## |\Z)", body, re.S)
    ls = [l for l in (old.group(1).splitlines() if old else []) if l.startswith("- ")]
    ls.insert(0, f"- {V.now()} — {texto}")
    return _section(body, "Problemas", ls[:10])


def mark(svc, status, motivo="", project=None):
    """o Claude marca quando a chave falha (ou volta a funcionar) durante o uso real."""
    if status not in STATUS:
        raise ValueError("status inválido: " + ", ".join(STATUS))
    if svc not in vault():
        raise ValueError("chave não existe no cofre")
    m, b = meta(svc)
    m["status"], m["testado"], m["motivo"] = status, V.now(), motivo.replace("\n", " ")[:200]
    if status != "ok":
        onde = f" (em {V.project_title(V.find_project(project) or project)})" if project else ""
        b = _problema(b, f"**{STATUS[status]}**{onde}: {motivo or 'sem detalhes'}")
    save_meta(svc, m, b, f"Chave {svc}: {STATUS[status]}")



def _segredo(*args, stdin=None, timeout=40):
    return subprocess.run([sys.executable, SEGREDO, *args], input=stdin, capture_output=True, text=True, timeout=timeout)


def vault():
    """{servico: [VARIAVEIS]} — so nomes."""
    out = {}
    for line in _segredo("list").stdout.splitlines():
        if ":" in line and not line.startswith("("):
            svc, vs = line.split(":", 1)
            out[svc.strip()] = [v.strip() for v in vs.split(",") if v.strip() and v.strip() != "(vazio)"]
    return out


def card_path(svc):
    return f"{DIR}/{svc}.md"


def meta(svc):
    p = os.path.join(V.VAULT, card_path(svc))
    if not os.path.exists(p):
        return {"tipo": "chave", "titulo": f"Chave {svc}", "servico": svc, "projetos": [], "status": "nao-testada", "testado": ""}, ""
    m, b = V.parse(open(p, encoding="utf-8").read())
    if not isinstance(m.get("projetos"), list):
        m["projetos"] = [x for x in [m.get("projetos")] if x]
    return m, b


def _section(body, title, lines):
    """troca (ou cria) a secao '## title' do corpo."""
    body = re.sub(rf"\n*## {re.escape(title)}\n.*?(?=\n## |\Z)", "", "\n" + body, flags=re.S).strip("\n")
    if lines:
        body = (body + "\n\n" if body else "") + f"## {title}\n" + "\n".join(lines)
    return body


def save_meta(svc, m, body, titulo):
    usos = []
    for p in m.get("projetos") or []:
        usos.append(f"- [[{V.project_title(p)}]]")
    body = _section(body, "Usada em", usos)
    os.makedirs(os.path.join(V.VAULT, DIR), exist_ok=True)
    V.write(card_path(svc), V.render(m, body or f"Chave do serviço **{svc}**. O valor fica só no cofre `segredo`."), titulo)


def listing():
    out = []
    for svc, vs in sorted(vault().items()):
        m, b = meta(svc)
        achados = re.search(r"## Encontrado na conta\n(.*?)(?=\n## |\Z)", b, re.S)
        out.append({"service": svc, "vars": vs, "projetos": m.get("projetos") or [], "status": m.get("status") or "nao-testada",
                    "testado": m.get("testado") or "", "motivo": m.get("motivo") or "",
                    "problemas": [l[2:] for l in ((re.search(r"## Problemas\n(.*?)(?=\n## |\Z)", b, re.S) or [None, ""])[1]).splitlines() if l.startswith("- ")][:3],
                    "info": [l[2:] for l in (achados.group(1).splitlines() if achados else []) if l.startswith("- ")],
                    "path": card_path(svc) if os.path.exists(os.path.join(V.VAULT, card_path(svc))) else "",
                    "auto": svc in PADRAO})
    return out


def set_key(svc, var, value, project=None):
    svc = svc.strip().lower()
    if not NOME.match(svc):
        raise ValueError("nome de serviço inválido (use letras minúsculas, números, - ou _)")
    var = (var or PADRAO.get(svc) or "").strip()
    if not value or "\n" in value:
        raise ValueError("valor vazio ou inválido")
    r = _segredo("set", svc, var, stdin=value + "\n")
    if r.returncode != 0:
        raise ValueError((r.stderr or r.stdout).strip()[:200] or "falha ao salvar")
    m, b = meta(svc)
    m["status"], m["testado"], m["motivo"] = "nao-testada", "", ""
    if project and project not in m["projetos"]:
        m["projetos"].append(project)
    save_meta(svc, m, b, f"Chave salva: {svc}/{var}")
    return test(svc)


def test(svc):
    vs = vault().get(svc)
    if vs is None:
        raise ValueError("chave não existe no cofre")
    r = _segredo("run", svc, "--", sys.executable, "-I", "-c", TESTE, svc, *vs)
    try:
        res = json.loads(r.stdout.strip().splitlines()[-1])
    except Exception:
        res = {"ok": False, "code": 0, "info": [], "msg": "teste não rodou"}
    m, b = meta(svc)
    if res.get("code") != -1:
        st, motivo = _status(res)
        antes = m.get("status")
        m["status"], m["testado"], m["motivo"] = st, V.now(), motivo
        if st == "ok":
            b = _section(b, "Encontrado na conta", [f"- {i}" for i in res.get("info") or []])
        elif st != antes or st != "sem-resposta":
            b = _problema(b, f"**{STATUS[st]}**: {motivo}")
    save_meta(svc, m, b, f"Chave testada: {svc} ({STATUS.get(m.get('status'), 'sem teste')})")
    return dict(res, status=m["status"], motivo=m.get("motivo", ""))


def use(svc, project, nota=""):
    """registra que o projeto usa a chave (e onde esta hospedado, se informado)."""
    p = V.find_project(project)
    if not p:
        raise ValueError("projeto não existe")
    m, b = meta(svc)
    if p not in m["projetos"]:
        m["projetos"].append(p)
    if nota.strip():
        linhas = re.search(r"## Hospedagem e uso\n(.*?)(?=\n## |\Z)", b, re.S)
        ls = [l for l in (linhas.group(1).splitlines() if linhas else []) if l.strip() and not l.startswith(f"- **{V.project_title(p)}:**")]
        ls.append(f"- **{V.project_title(p)}:** {nota.strip()}")
        b = _section(b, "Hospedagem e uso", ls)
    save_meta(svc, m, b, f"Chave {svc} ligada a {V.project_title(p)}")


def unuse(svc, project):
    m, b = meta(svc)
    m["projetos"] = [x for x in m["projetos"] if x != project]
    save_meta(svc, m, b, f"Chave {svc} desligada de {project}")


def delete(svc):
    _segredo("del", svc)
    if os.path.exists(os.path.join(V.VAULT, card_path(svc))):
        V.delete(card_path(svc))

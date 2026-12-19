"""Cofre de notas ~/Claude: projetos, cards linkados, historico de versoes e backups."""
import difflib, hashlib, json, os, re, tarfile, time, unicodedata
from datetime import datetime

HOME = os.path.expanduser("~")
VAULT = os.path.join(HOME, "Claude")
HIST = os.path.join(VAULT, ".historico")
BLOBS = os.path.join(HIST, "blobs")
INDEX = os.path.join(HIST, "index.jsonl")
TRASH = os.path.join(VAULT, ".lixeira")
BACKUPS = os.path.join(HOME, "Claude-backups")

NOMES = {"nota": "Nota", "pensamento": "Pensamento", "ideia": "Ideia", "sugestao": "Sugestão", "decisao": "Decisão", "mudanca": "Mudança", "backup": "Backup", "restauracao": "Restauração", "tarefa": "Tarefa", "contexto": "Contexto", "chave": "Chave"}
TIPOS = ["nota", "pensamento", "ideia", "sugestao", "decisao", "mudanca", "backup", "restauracao", "tarefa", "contexto"]
LINK = re.compile(r"\[\[([^\]|#]+)(?:\|[^\]]*)?\]\]")


COR = re.compile(r"`(#[0-9a-fA-F]{6})`")
IMG = re.compile(r"[`(]((?:~|/)[^`)\n]+?\.(?:png|jpe?g|svg|webp|gif))[`)]", re.I)


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"[^\w\s-]", "", s).strip().lower()
    return re.sub(r"[\s_-]+", "-", s)[:60] or "sem-titulo"


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def safe(rel):
    p = os.path.realpath(os.path.join(VAULT, rel))
    root = os.path.realpath(VAULT)
    if p != root and not p.startswith(root + os.sep):
        raise ValueError("fora do cofre")
    return p


def rel(p):
    return os.path.relpath(p, VAULT)


# ---------- frontmatter ----------
def parse(text):
    meta, body = {}, text
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            for line in text[4:end].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    v = v.strip()
                    if v.startswith("[") and v.endswith("]"):
                        v = [x.strip() for x in v[1:-1].split(",") if x.strip()]
                    meta[k.strip()] = v
            body = text[end + 4:].lstrip("\n")
    return meta, body


def render(meta, body):
    lines = ["---"]
    for k, v in meta.items():
        lines.append(f"{k}: [{', '.join(v)}]" if isinstance(v, list) else f"{k}: {v}")
    return "\n".join(lines) + "\n---\n\n" + body.rstrip() + "\n"


def title_of(path, text=None):
    if text is None:
        try:
            text = open(path, encoding="utf-8").read()
        except OSError:
            return os.path.basename(path)
    meta, body = parse(text)
    if meta.get("titulo"):
        return meta["titulo"]
    m = re.search(r"^# (.+)$", body, re.M)
    return m.group(1).strip() if m else os.path.splitext(os.path.basename(path))[0]


# ---------- historico ----------
def _index():
    out = []
    try:
        with open(INDEX, encoding="utf-8") as fh:
            for line in fh:
                try:
                    out.append(json.loads(line))
                except ValueError:
                    pass
    except FileNotFoundError:
        pass
    return out


def _last_hash(path_rel, idx=None):
    for e in reversed(idx if idx is not None else _index()):
        if e["path"] == path_rel:
            return e.get("hash")
    return None


def snapshot_file(path_rel, title, idx=None, deleted=False):
    """Guarda a versao atual do arquivo se mudou. Retorna a entrada ou None."""
    os.makedirs(BLOBS, exist_ok=True)
    p = safe(path_rel)
    if deleted:
        h = None
    else:
        data = open(p, "rb").read()
        h = hashlib.sha1(data).hexdigest()[:16]
        if _last_hash(path_rel, idx) == h:
            return None
        b = os.path.join(BLOBS, h + ".md")
        if not os.path.exists(b):
            with open(b, "wb") as fh:
                fh.write(data)
    e = {"id": f"{int(time.time()*1000)}-{(h or 'del')[:6]}", "path": path_rel, "ts": now(),
         "title": title or "Alteração", "hash": h, "deleted": deleted}
    with open(INDEX, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(e, ensure_ascii=False) + "\n")
    if idx is not None:
        idx.append(e)
    return e


def tracked_files():
    for root, dirs, files in os.walk(VAULT):
        dirs[:] = [d for d in dirs if not d.startswith(".") and not (root == VAULT and d == "chats")]
        for f in files:
            if f.endswith(".md"):
                yield rel(os.path.join(root, f))


def snapshot_all(title="Alteração automática"):
    idx = _index()
    out = []
    current = set()
    for r in tracked_files():
        current.add(r)
        e = snapshot_file(r, title, idx)
        if e:
            out.append(e)
    known = {}
    for e in idx:
        known[e["path"]] = e
    for r, e in known.items():
        if r not in current and not e.get("deleted"):
            out.append(snapshot_file(r, title + " (apagado)", idx, deleted=True))
    return out


def history(path_rel):
    return [e for e in _index() if e["path"] == path_rel][::-1]


def changes(limit=200):
    return _index()[::-1][:limit]


def blob(h):
    if not h:
        return ""
    return open(os.path.join(BLOBS, h + ".md"), encoding="utf-8").read()


def version(vid):
    idx = _index()
    for i, e in enumerate(idx):
        if e["id"] == vid:
            prev = next((x for x in reversed(idx[:i]) if x["path"] == e["path"]), None)
            new = blob(e["hash"])
            old = blob(prev["hash"]) if prev else ""
            diff = list(difflib.unified_diff(old.splitlines(), new.splitlines(),
                                             "antes", "depois", lineterm="", n=2))
            return {"entry": e, "content": new, "diff": diff}
    raise KeyError("versão não encontrada")


def restore(vid):
    v = version(vid)
    e = v["entry"]
    p = safe(e["path"])
    if os.path.exists(p):
        snapshot_file(e["path"], "Antes de restaurar")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(v["content"])
    orig = re.sub(r"^(Restaurado: )+", "", e["title"])
    return snapshot_file(e["path"], f"Restaurado: versão de {e['ts']} ({orig})")


# ---------- escrita ----------
def write(path_rel, content, title=None):
    p = safe(path_rel)
    if not p.endswith(".md") or (os.sep + "chats" + os.sep) in p:
        raise ValueError("só notas .md fora de chats/")
    if os.path.exists(p):
        snapshot_file(path_rel, "Versão anterior")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(content)
    return snapshot_file(path_rel, title or f"Editado: {title_of(p, content)}")


def delete(path_rel):
    p = safe(path_rel)
    if (os.sep + "chats" + os.sep) in p:
        raise ValueError("não dá pra apagar chats")
    snapshot_file(path_rel, "Antes de apagar")
    dst = os.path.join(TRASH, datetime.now().strftime("%Y%m%d-%H%M%S"), path_rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    os.replace(p, dst)
    return snapshot_file(path_rel, f"Apagado: {os.path.basename(path_rel)}", deleted=True)


def new_project(name, desc=""):
    s = slug(name)
    d = os.path.join(VAULT, "projetos", s)
    os.makedirs(os.path.join(d, "cards"), exist_ok=True)
    notas = os.path.join(d, "NOTAS.md")
    if not os.path.exists(notas):
        write(rel(notas), f"# {name}\n\n{desc or 'O que é este projeto, stack, como rodar e fazer deploy.'}\n\n## Links\n", f"Projeto criado: {name}")
    diario = os.path.join(d, "DIARIO.md")
    if not os.path.exists(diario):
        write(rel(diario), f"# Diário – {name}\n", f"Diário criado: {name}")
    return s


def new_card(project, tipo, titulo, body="", tags=None, links=None):
    tipo = tipo if tipo in TIPOS else "nota"
    if project not in ("", "geral"):
        new_project(project)
        d = os.path.join(VAULT, "projetos", slug(project), "cards")
    else:
        d = os.path.join(VAULT, "conhecimento", "cards")
    os.makedirs(d, exist_ok=True)
    base = slug(titulo)
    p = os.path.join(d, base + ".md")
    n = 2
    while os.path.exists(p) and tipo != "contexto":   # contexto de mesmo titulo e atualizado, nao duplicado
        p = os.path.join(d, f"{base}-{n}.md"); n += 1
    links = [l for l in (links or []) if l]
    text = body.rstrip()
    if links:
        text += "\n\n**Ligado a:** " + " · ".join(f"[[{l}]]" for l in links)
    meta = {"tipo": tipo, "titulo": titulo, "data": now(), "tags": tags or []}
    write(rel(p), render(meta, text), f"{NOMES.get(tipo, tipo)}: {titulo}")
    return rel(p)


def project_title(s):
    try:
        m = re.search(r"^# (.+)$", open(os.path.join(VAULT, "projetos", s, "NOTAS.md"), encoding="utf-8").read(), re.M)
        return m.group(1).strip() if m else s
    except OSError:
        return s


def projects():
    base = os.path.join(VAULT, "projetos")
    out = []
    for s in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        if not os.path.isdir(os.path.join(base, s)):
            continue
        desc = ""
        try:
            body = open(os.path.join(base, s, "NOTAS.md"), encoding="utf-8").read()
            desc = next((l.strip() for l in body.splitlines()[1:] if l.strip() and not l.startswith(("#", "pasta:"))), "")
        except OSError:
            pass
        out.append({"name": s, "title": project_title(s), "desc": desc})
    return out


def find_project(name):
    """Aceita slug ou titulo; devolve o slug existente ou None."""
    for p in projects():
        if slug(name) in (p["name"], slug(p["title"])):
            return p["name"]
    return None


def move_card(path_rel, project):
    src = safe(path_rel)
    dest_p = find_project(project)
    if project != "geral" and not dest_p:
        raise ValueError("projeto não existe")
    dd = os.path.join(VAULT, "conhecimento", "cards") if project == "geral" else os.path.join(VAULT, "projetos", dest_p, "cards")
    os.makedirs(dd, exist_ok=True)
    dst = os.path.join(dd, os.path.basename(src))
    if os.path.abspath(dst) == os.path.abspath(src):
        return rel(src)
    if os.path.exists(dst):
        raise ValueError("já existe um card com esse nome no destino")
    t = title_of(src)
    write(rel(dst), open(src, encoding="utf-8").read(), f"Movido para {project}: {t}")
    delete(path_rel)
    return rel(dst)


# ---------- fluxo de ideias ----------
STATUS = {"pendente": "Pendente", "estudando": "Estudando", "estudada": "Estudada", "aprovada": "Aprovada",
          "fazendo": "Em andamento", "feita": "Feita", "recusada": "Recusada"}
ACIONAVEIS = ("ideia", "sugestao", "tarefa")


def set_status(path_rel, status, titulo_versao=None):
    if status not in STATUS:
        raise ValueError("status inválido")
    p = safe(path_rel)
    meta, body = parse(open(p, encoding="utf-8").read())
    meta["status"] = status
    return write(path_rel, render(meta, body), titulo_versao or f"{STATUS[status]}: {meta.get('titulo') or title_of(p)}")


def add_context(path_rel, texto):
    p = safe(path_rel)
    meta, body = parse(open(p, encoding="utf-8").read())
    bloco = f"\n\n### Contexto seu ({now()})\n{texto.strip()}"
    return write(path_rel, render(meta, body.rstrip() + bloco), f"Contexto: {meta.get('titulo') or title_of(p)}")


def project_dir(project):
    """Pasta real do projeto: 'pasta:' no NOTAS.md, senão a última conversa com esse projeto, senão ~."""
    home = os.path.expanduser("~")
    if project in ("", "geral", "pessoal"):
        return home
    notas = os.path.join(VAULT, "projetos", slug(project), "NOTAS.md")
    try:
        m = re.search(r"^pasta:\s*(.+)$", open(notas, encoding="utf-8").read(), re.M)
        if m and os.path.isdir(os.path.expanduser(m.group(1).strip())):
            return os.path.expanduser(m.group(1).strip())
    except OSError:
        pass
    try:
        import claudelib as L
        for s in L.list_sessions():
            if slug(s["project"]) == slug(project) and s.get("cwd") and os.path.isdir(s["cwd"]):
                return s["cwd"]
    except Exception:
        pass
    return home


# ---------- leitura / grafo ----------
def all_notes():
    out = []
    for r in tracked_files():
        p = os.path.join(VAULT, r)
        try:
            text = open(p, encoding="utf-8").read()
        except OSError:
            continue
        meta, body = parse(text)
        parts = r.split(os.sep)
        project = parts[1] if parts[0] == "projetos" and len(parts) > 2 else ("geral" if parts[0] == "conhecimento" else "")
        out.append({
            "path": r, "title": title_of(p, text), "tipo": meta.get("tipo") or
            ("projeto" if r.endswith("NOTAS.md") else "diario" if r.endswith("DIARIO.md") else "nota"),
            "data": meta.get("data") or datetime.fromtimestamp(os.path.getmtime(p)).strftime("%Y-%m-%d %H:%M"),
            "tags": meta.get("tags") or [], "project": project, "status": meta.get("status") or "",
            "links": sorted(set(m.strip() for m in LINK.findall(body))),
            "cores": list(dict.fromkeys(c.lower() for c in COR.findall(body)))[:12],
            "imgs": list(dict.fromkeys(IMG.findall(body)))[:8],
            "mtime": os.path.getmtime(p),
        })
    return out


def resolve(target, notes):
    t = slug(target)
    for n in notes:
        if slug(n["title"]) == t or slug(os.path.splitext(os.path.basename(n["path"]))[0]) == t:
            return n["path"]
    for n in notes:  # projeto pelo nome
        if n["tipo"] == "projeto" and n["project"] == t:
            return n["path"]
    return None


def graph(project=None):
    """So ligacoes reais [[...]]; NOTAS/DIARIO entram apenas se forem linkados."""
    notes = all_notes()
    scope = [n for n in notes if (not project or n["project"] == project)
             and n["tipo"] not in ("projeto", "diario")]
    paths = {n["path"] for n in scope}
    edges, seen = [], set()
    for n in notes:
        if project and n["project"] != project and n["path"] not in paths:
            continue
        for l in n["links"]:
            dst = resolve(l, notes)
            if not dst or dst == n["path"]:
                continue
            if n["path"] not in paths and dst not in paths:
                continue
            key = tuple(sorted((n["path"], dst)))
            if key in seen:
                continue
            seen.add(key)
            edges.append([n["path"], dst])
            paths.update(key)
    nodes = [n for n in notes if n["path"] in paths]
    return {"nodes": nodes, "edges": edges}


def backlinks(path_rel):
    notes = all_notes()
    me = next((n for n in notes if n["path"] == path_rel), None)
    if not me:
        return []
    out = []
    for n in notes:
        if n["path"] != path_rel and any(resolve(l, notes) == path_rel for l in n["links"]):
            out.append({"path": n["path"], "title": n["title"], "tipo": n["tipo"]})
    return out


# ---------- backups ----------
def backup(nome=None):
    os.makedirs(BACKUPS, exist_ok=True)
    fn = f"claude-{datetime.now():%Y-%m-%d_%H-%M-%S}{'-' + slug(nome) if nome else ''}.tar.gz"
    p = os.path.join(BACKUPS, fn)
    with tarfile.open(p, "w:gz") as tar:
        tar.add(VAULT, arcname="Claude")
    return p


def backups():
    if not os.path.isdir(BACKUPS):
        return []
    out = []
    for f in sorted(os.listdir(BACKUPS), reverse=True):
        if f.endswith(".tar.gz"):
            p = os.path.join(BACKUPS, f)
            out.append({"name": f, "size": os.path.getsize(p),
                        "ts": datetime.fromtimestamp(os.path.getmtime(p)).strftime("%Y-%m-%d %H:%M")})
    return out


def restore_backup(name):
    """Restaura um backup inteiro: faz um backup do estado atual antes."""
    src = os.path.join(BACKUPS, os.path.basename(name))
    if not os.path.isfile(src):
        raise ValueError("backup não existe")
    before = backup("antes-de-restaurar")
    with tarfile.open(src, "r:gz") as tar:
        members = [m for m in tar.getmembers()
                   if m.name == "Claude" or m.name.startswith("Claude/")]
        for m in members:
            if m.issym() or m.islnk() or ".." in m.name.split("/"):
                raise ValueError("backup inválido")
        tar.extractall(os.path.dirname(VAULT), members=members, filter="data")
    snapshot_all(f"Restauração do backup {os.path.basename(name)}")
    return before

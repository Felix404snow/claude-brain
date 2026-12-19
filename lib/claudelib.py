"""Leitura das conversas do Claude Code e do cofre de notas (~/Claude)."""
import glob, json, os, re
from datetime import datetime

HOME = os.path.expanduser("~")
PROJECTS = os.path.join(HOME, ".claude", "projects")
VAULT = os.path.join(HOME, "Claude")
HIDDEN = os.path.join(HOME, ".local", "share", "claude-hub", "ocultas.txt")


def hidden_ids():
    try:
        with open(HIDDEN, encoding="utf-8") as fh:
            return {l.strip() for l in fh if l.strip() and not l.startswith("#")}
    except FileNotFoundError:
        return set()


def hide_session(sid):
    os.makedirs(os.path.dirname(HIDDEN), exist_ok=True)
    if sid not in hidden_ids():
        with open(HIDDEN, "a", encoding="utf-8") as fh:
            fh.write(sid + "\n")
    for old in glob.glob(os.path.join(VAULT, "chats", "*", f"*_{sid[:8]}.md")):
        os.remove(old)


def _text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return " ".join(x.get("text", "") for x in content
                        if isinstance(x, dict) and x.get("type") == "text")
    return ""


def project_name(cwd):
    if not cwd or os.path.normpath(cwd) == HOME:
        return "pessoal"
    return os.path.basename(os.path.normpath(cwd)) or "pessoal"


def session_info(path):
    title = cwd = None
    prompts = []
    try:
        with open(path, encoding="utf-8", errors="ignore") as fh:
            for line in fh:
                if '"type"' not in line:
                    continue
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                t = d.get("type")
                if t in ("ai-title", "custom-title"):
                    title = d.get("customTitle") or d.get("aiTitle") or title
                elif t == "user" and (d.get("origin") or {}).get("kind") == "human":
                    c = _text((d.get("message") or {}).get("content")).strip()
                    if c and not c.startswith("<"):
                        prompts.append(c)
                    cwd = d.get("cwd") or cwd
    except OSError:
        return None
    if not prompts:
        return None
    return {
        "id": os.path.splitext(os.path.basename(path))[0],
        "path": path,
        "title": title or prompts[0].splitlines()[0][:60],
        "cwd": cwd or HOME,
        "project": project_name(cwd),
        "n": len(prompts),
        "prompts": prompts,
        "mtime": os.path.getmtime(path),
    }


def list_sessions():
    out = []
    hid = hidden_ids()
    for f in glob.glob(os.path.join(PROJECTS, "*", "*.jsonl")):
        if os.path.splitext(os.path.basename(f))[0] in hid:
            continue
        s = session_info(f)
        if s:
            out.append(s)
    out.sort(key=lambda s: s["mtime"], reverse=True)
    return out


def _tool_desc(b):
    inp = b.get("input") or {}
    for k in ("description", "file_path", "command", "pattern", "query", "url", "prompt"):
        if inp.get(k):
            return str(inp[k]).splitlines()[0][:140]
    return ""


def load_chat(path):
    """Eventos da conversa: voce, claude (texto) e passos (ferramentas)."""
    ev = []
    with open(path, encoding="utf-8", errors="ignore") as fh:
        for line in fh:
            try:
                d = json.loads(line)
            except ValueError:
                continue
            t = d.get("type")
            ts = d.get("timestamp", "")
            if t == "user" and (d.get("origin") or {}).get("kind") == "human":
                c = _text((d.get("message") or {}).get("content")).strip()
                if c and not c.startswith("<"):
                    ev.append({"role": "user", "text": c, "ts": ts})
            elif t == "assistant":
                for b in (d.get("message") or {}).get("content", []):
                    if b.get("type") == "text" and b.get("text", "").strip():
                        ev.append({"role": "claude", "text": b["text"].strip(), "ts": ts})
                    elif b.get("type") == "tool_use":
                        ev.append({"role": "tool", "name": b.get("name", ""),
                                   "text": _tool_desc(b), "ts": ts})
    return ev


def slug(s):
    s = re.sub(r"[^\w\- ]", "", s, flags=re.UNICODE).strip().lower()
    return re.sub(r"\s+", "-", s)[:50] or "chat"


def export_chats():
    """Escreve cada conversa como markdown em ~/Claude/chats/<projeto>/."""
    n = 0
    for sid in hidden_ids():
        for old in glob.glob(os.path.join(VAULT, "chats", "*", f"*_{sid[:8]}.md")):
            os.remove(old)
    for s in list_sessions():
        d = os.path.join(VAULT, "chats", s["project"])
        os.makedirs(d, exist_ok=True)
        date = datetime.fromtimestamp(s["mtime"]).strftime("%Y-%m-%d")
        out = os.path.join(d, f"{date}_{slug(s['title'])}_{s['id'][:8]}.md")
        for old in glob.glob(os.path.join(d, f"*_{s['id'][:8]}.md")):
            if old != out:
                os.remove(old)
        if os.path.exists(out) and os.path.getmtime(out) >= s["mtime"]:
            continue
        lines = [f"# {s['title']}", "",
                 f"- **Pasta:** `{s['cwd']}`",
                 f"- **Atualizada:** {datetime.fromtimestamp(s['mtime']):%d/%m/%Y %H:%M}",
                 f"- **Mensagens suas:** {s['n']}",
                 f"- **Continuar:** `cd {s['cwd']} && claude --resume {s['id']}`", ""]
        steps = []
        for e in load_chat(s["path"]):
            if e["role"] == "tool":
                steps.append(f"`{e['name']}` {e['text']}")
                continue
            if steps:
                lines += ["<details><summary>Passos (" + str(len(steps)) + ")</summary>", ""]
                lines += [f"- {x}" for x in steps] + ["", "</details>", ""]
                steps = []
            who = "## Você" if e["role"] == "user" else "## Claude"
            lines += [who, "", e["text"], ""]
        with open(out, "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))
        n += 1
    return n

#!/usr/bin/env python3
"""Fixa um aplicativo na barra de tarefas do Linux.  Uso: fixar.py claude-hub.desktop

Pins an application to the Linux taskbar (Cinnamon, GNOME/Ubuntu and KDE Plasma).
Sai com 0 se fixou (ou já estava fixado) e com 1 se este sistema não deixa fazer sozinho.
"""
import ast, glob, json, os, shutil, subprocess, sys


def cinnamon(app):
    """O painel guarda os fixados num JSON por painel. Guarda uma cópia em ~/.local/share/claude-hub."""
    done = False
    for base in ("~/.config/cinnamon/spices", "~/.cinnamon/configs"):
        for f in glob.glob(os.path.expanduser(base + "/grouped-window-list@cinnamon.org/*.json")):
            with open(f, encoding="utf-8") as fh:
                conf = json.load(fh)
            pinned = conf.get("pinned-apps", {}).get("value")
            if not isinstance(pinned, list):
                continue
            if app not in pinned:
                keep = os.path.expanduser("~/.local/share/claude-hub")
                os.makedirs(keep, exist_ok=True)
                shutil.copy2(f, os.path.join(keep, "painel-antes-de-fixar-" + os.path.basename(f)))
                pinned.append(app)
                tmp = f + ".tmp"
                with open(tmp, "w", encoding="utf-8") as fh:
                    json.dump(conf, fh, indent=4, ensure_ascii=False)
                os.replace(tmp, f)
            done = True
    return done


def gnome(app):
    key = ["org.gnome.shell", "favorite-apps"]
    out = subprocess.run(["gsettings", "get"] + key, capture_output=True, text=True)
    if out.returncode:
        return False
    apps = ast.literal_eval(out.stdout.strip().replace("@as ", "", 1))
    if app in apps:
        return True
    return subprocess.run(["gsettings", "set"] + key + [str(apps + [app])]).returncode == 0


def kde(app):
    """Pede ao próprio Plasma. Se a lista ainda é a padrão (vazia), não mexe, para não apagar os ícones."""
    qdbus = next((q for q in ("qdbus6", "qdbus", "qdbus-qt5") if shutil.which(q)), None)
    if not qdbus:
        return False
    script = """
var app = "applications:%s", ok = false;
panels().forEach(function (p) { p.widgets().forEach(function (w) {
  if (w.type != "org.kde.plasma.icontasks" && w.type != "org.kde.plasma.taskmanager") return;
  w.currentConfigGroup = ["General"];
  var l = String(w.readConfig("launchers") || "");
  if (!l) return;
  if (l.split(",").indexOf(app) < 0) { w.writeConfig("launchers", l + "," + app); w.reloadConfig(); }
  ok = true;
}); });
print(ok ? "fixado" : "nao");
""" % app
    out = subprocess.run([qdbus, "org.kde.plasmashell", "/PlasmaShell",
                          "org.kde.PlasmaShell.evaluateScript", script], capture_output=True, text=True)
    return "fixado" in out.stdout


def main():
    app = sys.argv[1]
    desk = os.environ.get("XDG_CURRENT_DESKTOP", "").lower()
    for name, pin in (("cinnamon", cinnamon), ("gnome", gnome), ("kde", kde)):
        if name in desk:
            try:
                return 0 if pin(app) else 1
            except (OSError, ValueError, SyntaxError):
                return 1
    return 1


if __name__ == "__main__":
    sys.exit(main())

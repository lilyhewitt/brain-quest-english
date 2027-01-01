#!/usr/bin/env python3
"""Build index.html and sw.js from src/.

src/template.html, src/base.css and src/build.py are shared by both card apps
(brain-quest-science and brain-quest-english) and should stay identical.
src/app.json holds what differs (title, colours, storage keys, Firebase paths).
src/data.json holds the units and cards.

    python3 src/build.py          # rebuild, keep version
    python3 src/build.py --bump   # rebuild and raise the version (do this before every push)
"""
import json, sys, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
rd = lambda p: open(os.path.join(HERE, p), encoding="utf-8").read()

app = json.loads(rd("app.json"))
data = json.loads(rd("data.json"))

# ---- checks: stop the build rather than ship a broken card ----
ids, problems = set(), []
for u in data:
    for k in ("code", "zh", "color", "g", "cards"):
        if k not in u: problems.append(f"unit {u.get('code')} has no {k}")
    for c in u["cards"]:
        if c["id"] in ids: problems.append(f"duplicate id {c['id']}")
        ids.add(c["id"])
        need = ("fh", "bh") if "fh" in c else ("q", "qz", "a", "az", "s", "pic")
        for k in need:
            if not str(c.get(k, "")).strip(): problems.append(f"{c['id']} has empty {k}")
if problems:
    sys.exit("build stopped:\n  " + "\n  ".join(problems))

if "--bump" in sys.argv:
    app["version"] += 1
    open(os.path.join(HERE, "app.json"), "w", encoding="utf-8").write(json.dumps(app, ensure_ascii=False, indent=2) + "\n")

cfg = {k: app[k] for k in ("key", "devKey", "syncAtKey", "syncPath", "inbox", "dot")}
out = rd("template.html")
rep = {
    "TITLE": app["title"], "THEME": app["theme"], "VERSION": str(app["version"]),
    "CSS": rd("base.css"), "EXTRACSS": app.get("extraCss", ""),
    "DONE_T": app["doneTitle"], "DONE_M": app["doneMsg"], "DONE_PICK": app["donePick"],
    "PICK_NOTE": app.get("pickNote", ""),
    "APPCFG": json.dumps(cfg, ensure_ascii=False),
    "DATA": json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"),
}
out = re.sub(r"\{\{(\w+)\}\}", lambda m: rep[m.group(1)], out)
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(out)

sw = """const C="%s-v%d";
const F=["./","index.html","manifest.webmanifest","icon-192.png","icon-512.png","icon-180.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(F)));self.skipWaiting();});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))));self.clients.claim();});
/* Only this app's own files: network first so updates show at once, cache when offline.
   Family-save and report requests to Firebase are left alone (never cached). */
self.addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET"||new URL(r.url).origin!==location.origin)return;
  e.respondWith(fetch(r,{cache:"no-store"}).then(res=>{if(res.ok){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp));}return res;})
    .catch(()=>caches.match(r,{ignoreSearch:true}).then(m=>m||caches.match("index.html"))));});
""" % (app["cachePrefix"], app["version"])
open(os.path.join(ROOT, "sw.js"), "w", encoding="utf-8").write(sw)
n = sum(len(u["cards"]) for u in data)
print(f"{app['title']} v{app['version']}: {len(data)} units, {n} cards")

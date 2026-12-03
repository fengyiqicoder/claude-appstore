#!/usr/bin/env python3
"""Build Claude AppStore from data/apps.json.

Outputs:
  docs/index.html      the website (GitHub Pages, claudeappstore.000ooo.ooo)
  artifact/store.html  the same page without a document skeleton, published as a Claude artifact
  README.md            the list on GitHub
"""
import json, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
data = json.loads((ROOT / "data/apps.json").read_text())
today = datetime.date.today().isoformat()

# The store page (docs/index.html, docs/zh/index.html, artifact/store.html) shows ONLY these apps, in this order.
# README.md lists the same apps. data/apps.json keeps every entry (community apps included), so nothing is lost
# and jobs that append entries to apps.json cannot change the page or the README.
STORE_APPS = ["document-editor", "spreadsheet", "slide-maker", "pdf-editor", "alt-notion",
              "alt-things", "alt-figma", "photo-editor", "whiteboard", "mind-map"]
# Help links on the page: official docs about installing, not community posts or demos.
PAGE_OFFICIAL = ["https://x.com/ClaudeDevs/status/2125315491522650299",
                 "https://claude.com/resources/articles/install-as-app",
                 "https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app",
                 "https://support.claude.com/en/articles/16994751-artifacts-admin-guide-for-team-and-enterprise-plans"]
by_id = {a["id"]: a for a in data["apps"]}
missing_ids = [i for i in STORE_APPS if i not in by_id]
if missing_ids:
    raise SystemExit(f"STORE_APPS not in apps.json: {missing_ids}")
page_data = {"apps": [dict(by_id[i]) for i in STORE_APPS],
             "official": [x for x in data["official"] if x["url"] in PAGE_OFFICIAL],
             "prompts": [], "guides": []}

# Screenshots: docs/shots/<id>/<n>.webp, count in apps.json "shots". The artifact gets the same files as
# supporting files (artifact/files.json), at most MAX_ART_FILES; past that, apps at the end of STORE_APPS
# lose their last screenshot in the artifact only ("ashots").
MAX_ART_FILES = 250
for a in page_data["apps"]:
    n = a.get("shots", 0)
    if not n:
        raise SystemExit(f"{a['id']}: no screenshots")
    missing = [i for i in range(1, n + 1) if not (ROOT / f"docs/shots/{a['id']}/{i}.webp").exists()]
    if missing:
        raise SystemExit(f"{a['id']}: shots={n} but missing {missing}")
total = sum(a["shots"] for a in page_data["apps"])
for a in reversed(page_data["apps"]):
    while total > MAX_ART_FILES and a.get("ashots", a["shots"]) > 1:
        a["ashots"] = a.get("ashots", a["shots"]) - 1; total -= 1
art_files = {f"shots/{a['id']}/{i}.webp": f"docs/shots/{a['id']}/{i}.webp"
             for a in page_data["apps"] for i in range(1, a.get("ashots", a["shots"]) + 1)}
# Pictures for the "How to install" steps (docs/shots/guide): 2.webp and 2-zh.webp (the store), 3, 4, 5 (from the
# owner's screen recording). The page asks for these exact names.
GUIDE = ["2", "2-zh", "3", "4", "5"]
for n in GUIDE:
    if not (ROOT / f"docs/shots/guide/{n}.webp").exists():
        raise SystemExit(f"missing docs/shots/guide/{n}.webp")
    art_files[f"shots/guide/{n}.webp"] = f"docs/shots/guide/{n}.webp"

tpl = (ROOT / "site/template.html").read_text()
start, end = tpl.index("/*APPS_DATA*/"), tpl.index("/*END*/") + len("/*END*/")
page = tpl[:start] + json.dumps(page_data, ensure_ascii=False) + tpl[end:]
page = page.replace("/*UPDATED*/", today)
import urllib.parse
ICONS = {f.stem: f.read_text() for f in sorted((ROOT / "data/icons").glob("*.svg")) if f.stem in STORE_APPS or f.stem == "store"}
i0, i1 = page.index("/*ICONS*/"), page.index("/*ENDICONS*/") + len("/*ENDICONS*/")
page = page[:i0] + json.dumps(ICONS, ensure_ascii=False).replace("</", "<\\/") + page[i1:]
ZH = json.loads((ROOT / "data/zh.json").read_text()) if (ROOT / "data/zh.json").exists() else {}
ZH = {"apps": {k: v for k, v in ZH.get("apps", {}).items() if k in STORE_APPS},
      "official": {k: v for k, v in ZH.get("official", {}).items() if k in PAGE_OFFICIAL}}
z0, z1 = page.index("/*ZH_DATA*/"), page.index("/*END_ZH*/") + len("/*END_ZH*/")
page = page[:z0] + json.dumps(ZH, ensure_ascii=False).replace("</", "<\\/") + page[z1:]
FAVICON = "data:image/svg+xml," + urllib.parse.quote(ICONS.get("store", ""), safe=":/=,;'")

art_url = (ROOT / "data/artifact_url.txt").read_text().strip() if (ROOT / "data/artifact_url.txt").exists() else ""
page = page.replace("/*STORE_ARTIFACT*/", art_url)
(ROOT / "artifact").mkdir(exist_ok=True)
(ROOT / "artifact/store.html").write_text(page)
(ROOT / "artifact/files.json").write_text(json.dumps(art_files, indent=1) + "\n")
site_page = page.replace("const SITE = /*SITE*/false;", "const SITE = true;")

STORE = "https://claudeappstore.000ooo.ooo"
ALT = f'<link rel="alternate" hreflang="en" href="{STORE}/"><link rel="alternate" hreflang="zh-CN" href="{STORE}/zh/"><link rel="alternate" hreflang="x-default" href="{STORE}/">'
def site_head(lang):
    zh = lang == "zh"
    title = "Claude AppStore：别再为 App 付费了" if zh else "Claude AppStore: Stop paying for apps"
    desc = ("Word、Excel、PowerPoint、PDF 编辑、Notion、Things、Figma、修图、Miro 和 Xmind 的免费 AI 替代，跑在你已有的 Claude 套餐上，装到 Mac 或 Windows 就能用。" if zh
            else "Free AI alternatives to Word, Excel, PowerPoint, PDF editors, Notion, Things, Figma, photo editors, Miro and Xmind. They run on the Claude plan you already have and install on your Mac or Windows.")
    # Chinese browsers landing on the English page go to /zh/ unless they chose English
    redirect = "" if zh else """<script>try{if(/^zh/i.test(navigator.language||"")&&!/[?&]lang=en/.test(location.search)&&localStorage.getItem("lang")!=="en")location.replace("zh/"+location.hash)}catch(e){}</script>"""
    return f"""<!doctype html>
<html lang="{'zh-CN' if zh else 'en'}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="canonical" href="{STORE}/{'zh/' if zh else ''}">
{ALT}{redirect}
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="icon" href="{FAVICON}">
<style>:root{{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px);height:100%}}[hidden]{{display:none!important}}</style>
</head><body>
"""
(ROOT / "docs").mkdir(exist_ok=True)
(ROOT / "docs/zh").mkdir(exist_ok=True)
(ROOT / "docs/index.html").write_text(site_head("en") + site_page.replace("/*LANG*/null", '"en"') + "\n</body></html>\n")
(ROOT / "docs/zh/index.html").write_text(site_head("zh") + site_page.replace("/*LANG*/null", '"zh"') + "\n</body></html>\n")
(ROOT / "docs/CNAME").write_text("claudeappstore.000ooo.ooo\n")

# README: the same ten apps as the page, in the same order
def entry(a):
    name = f"[{a['name']}]({a['artifact']})" if a.get("artifact") else a["name"]
    tgt = a.get("target", "")
    was = f"Instead of {tgt if ' ' not in tgt else tgt.lower()}: " if tgt else ""
    return f"- **{name}** - {was}{a['subtitle']}. ([source]({a['post']}))"
def links(items):
    return "\n".join(f"- [{x['title']}]({x['url']}) - {x['note']}" for x in items)

readme = f"""# Claude AppStore

> **Stop paying for apps.** Free AI alternatives to Word, Excel, PowerPoint, PDF editors, Notion, Things, Figma, photo editors, Miro and Xmind. They run on the Claude plan you already have and install on your Mac or Windows.

**Browse the store: [claudeappstore.000ooo.ooo]({STORE})**, or install the store itself as an app: [open it in Claude](ARTIFACT_URL) and choose *Install as app*.

On November 24, 2026, Anthropic shipped **Install as app** (beta) in Claude for Mac and Windows: ask Claude to build an artifact, pick *Install as app*, and it gets its own icon and window. Installed apps can use Claude and your connectors, and, if you allow it, send notifications, add a menu bar item, or read files. ([announcement](https://x.com/ClaudeDevs/status/2125315491522650299))

Each app below is made by this project; the source link is next to it. Open one in Claude for Mac or Windows and choose *Install as app*. Not affiliated with Anthropic or the makers of the apps they replace.

## Contents

- [Apps](#apps)
- [How to install](#how-to-install)
- [Good to know](#good-to-know)
- [License](#license)

## Apps

""" + "\n".join(entry(a) for a in page_data["apps"]) + """

## How to install

""" + links(page_data["official"]) + """

## Good to know

From the [help center guide](https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app):

- Needs Claude for Mac or Windows 6.28899.0 or later. Beta on Free, Pro, Max, Ultra, Team and Enterprise; Enterprise owners must turn it on.
- You must be online and signed in to Claude Desktop to open an installed app, and its requests to Claude count toward your plan's usage limits.
- Editing the artifact updates the installed app. Apps ask before using notifications, keyboard shortcuts, floating windows, files or full computer access.
- Docs, Slides and Sheets artifacts can't be installed. "Add to Dock" or browser shortcuts are just shortcuts, without these desktop features.

## License

[CC0](LICENSE)
"""
art = (ROOT / "data/artifact_url.txt")
readme = readme.replace("ARTIFACT_URL", art.read_text().strip() if art.exists() else STORE)
(ROOT / "README.md").write_text(readme)
print(f"built: {len(page_data['apps'])} apps on the page and in README ({len(data['apps'])} kept in apps.json), {today}, {len(art_files)} artifact image files")

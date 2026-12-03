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
GUIDE = ["2", "2-zh", "3", "4", "5", "copy"]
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

# README (English) and README.zh-CN.md: the same ten apps as the page, in the same order, with pictures
ISSUE = "https://github.com/fengyiqicoder/claude-appstore/issues/new"
HELP = "https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app"
ART = (ROOT / "data/artifact_url.txt")
ART = ART.read_text().strip() if ART.exists() else STORE
def links(items, zh=False):
    return "\n".join(f"- [{x['title']}]({x['url']}) - {x['note']}" for x in items)
def cell(a, zh):
    z = ZH["apps"].get(a["id"], {}) if zh else {}
    name, sub = z.get("name", a["name"]), z.get("subtitle", a["subtitle"])
    tgt = a.get("target", "")
    if zh: was = "替代 " + {"photo editors": "照片编辑软件"}.get(tgt, tgt)
    else: was = "Instead of " + (tgt if " " not in tgt else tgt.lower())
    o, src = ("在 Claude 里打开", "源码") if zh else ("Open in Claude", "Source")
    return (f'<td width="50%" valign="top">\n<a href="{a["artifact"]}"><img src="docs/shots/{a["id"]}/1.webp" alt="{name}"></a>\n'
            f'<p><img src="data/icons/{a["id"]}.svg" width="40" align="left" alt=""><b><a href="{a["artifact"]}">{name}</a></b><br>{sub}</p>\n'
            f'<p><sub>{was} · <a href="{a["artifact"]}">{o}</a> · <a href="{a["post"]}">{src}</a></sub></p>\n</td>')
def gallery(zh):
    apps = page_data["apps"]; rows = []
    for i in range(0, len(apps), 2):
        pair = [cell(x, zh) for x in apps[i:i + 2]]
        if len(pair) == 1: pair.append('<td width="50%"></td>')
        rows.append("<tr>\n" + "\n".join(pair) + "\n</tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"

readme = f"""<p align="center"><img src="data/icons/store.svg" width="96" alt="Claude AppStore"></p>
<h1 align="center">Claude AppStore</h1>
<p align="center"><b>The free app store that runs on Claude.</b></p>
<p align="center"><a href="{STORE}">Browse the store</a> · <a href="{ART}">Install the store as an app</a> · <a href="README.zh-CN.md">中文</a></p>

<p align="center"><a href="{STORE}"><img src="docs/shots/readme/store-en.webp" alt="The Claude AppStore home page with ten apps" width="900"></a></p>

## What this is

Claude for Mac and Windows can turn an artifact into a real app with its own window and icon ([Install as app](https://x.com/ClaudeDevs/status/2125315491522650299), in beta since November 24, 2026). Claude AppStore is a store for those apps: ten free alternatives to software people pay for, each with Claude built in.

- **Free.** No subscription, no new account, no API key. The apps run on the Claude plan you already have.
- **Familiar.** Each alternative follows the layout, names and shortcuts of the app it replaces, so there is nothing new to learn.
- **Your real files.** Open and save `.docx`, `.xlsx`, `.pptx`, `.pdf` and `.xmind`. Files stay on your computer; only what you send to Claude leaves it.
- **Claude in the same place everywhere.** Every app has one Ask Claude button at the top right. Attach files to a question with the paperclip, or drop them in.
- **Open.** Every app is a single HTML file with its own repository. Read it, fork it, change it.

## Apps

{gallery(False)}

## Install an app

1. Get [Claude for Mac or Windows](https://claude.ai/download) (6.28899.0 or later) and sign in.
2. In [the store]({STORE}), pick an app and click **Get**.
3. Your browser asks to open Claude: allow it.
4. The app opens in Claude. Click **Share** at the top right, then **Create a copy**.

   <img src="docs/shots/guide/copy.webp" width="520" alt="The Share menu in Claude with a Create a copy button (shown in Chinese)">
5. In your copy, click **Install as app** and confirm.
6. Open it from the Dock or Launchpad on a Mac, or the Start menu on Windows.

**Why the copy?** Claude switches off the parts that call Claude for anyone who opens someone else's shared artifact. A copy belongs to you, so Ask Claude works in it and its requests count toward your own plan. The apps remind you when you are still in the shared original.

Your copy does not update when the store version changes. For a new version, get the app from the store again.

## How it is built

Each app is one self-contained HTML file published as a Claude artifact. It uses Claude's artifact features for the model, files and the desktop window, plus open-source libraries loaded in the browser. There is no server.

| Path | What it is |
|---|---|
| `apps/<id>/index.html` | The app, a single file. `FEATURES.md` beside it lists every control and how it is implemented. |
| `data/apps.json`, `data/zh.json` | The store's catalogue, in English and Chinese. |
| `data/icons/` | App icons, drawn for this project. |
| `site/template.html`, `build.py` | The store page. `python3 build.py` writes the website (`docs/`), the store artifact (`artifact/`) and this README. |
| `docs/` | The website, served by GitHub Pages at [claudeappstore.000ooo.ooo]({STORE}). |

Each app also has its own repository with its build sources; the **Source** link under each app above goes there.

## Submit your app

Made an artifact that works as an app? [Open an issue]({ISSUE}) with the artifact link, one sentence on what it does and a screenshot.

## Good to know

From Anthropic's [help center guide]({HELP}):

- Needs Claude for Mac or Windows 6.28899.0 or later. Beta on Free, Pro, Max, Ultra, Team and Enterprise; Enterprise owners must turn it on.
- You must be online and signed in to Claude Desktop to open an installed app, and its requests to Claude count toward your plan's usage limits.
- Apps ask before using notifications, keyboard shortcuts, floating windows, files or full computer access.
- Docs, Slides and Sheets artifacts can't be installed.

More from Anthropic:

""" + links(page_data["official"]) + """

## Disclaimer

An independent project. Not affiliated with, endorsed by or connected to Anthropic, Microsoft, Adobe, Notion, Cultured Code, Figma, Miro, Xmind or any other company named here. Product names are used only to say what each app is an alternative to. No original logos or artwork are used.

## License

[CC0](LICENSE)
"""
(ROOT / "README.md").write_text(readme)

readme_zh = f"""<p align="center"><img src="data/icons/store.svg" width="96" alt="Claude AppStore"></p>
<h1 align="center">Claude AppStore</h1>
<p align="center"><b>一个建在 Claude 上的免费应用商店</b></p>
<p align="center"><a href="{STORE}/zh/">逛商店</a> · <a href="{ART}">把商店装成 app</a> · <a href="README.md">English</a></p>

<p align="center"><a href="{STORE}/zh/"><img src="docs/shots/readme/store-zh.webp" alt="Claude AppStore 首页，共十个 app" width="900"></a></p>

## 这是什么

Claude 的 Mac 和 Windows 桌面端可以把工件变成真正的 app，有自己的窗口和图标（[Install as app](https://x.com/ClaudeDevs/status/2125315491522650299)，2026 年 11 月 24 日开始测试）。Claude AppStore 是这类 app 的商店：十个免费的替代品，对应大家平时要花钱买的软件，每个都内置 Claude。

- **免费。**不用订阅，不用新注册账号，不用 API key，用的是你已有的 Claude 套餐。
- **不用重新学。**每个替代品都沿用原软件的布局、叫法和快捷键。
- **用你自己的文件。**能打开和保存 `.docx`、`.xlsx`、`.pptx`、`.pdf`、`.xmind`。文件留在你的电脑上，只有你发给 Claude 的内容会离开电脑。
- **Claude 的入口到处一样。**每个 app 右上角都有一个 Ask Claude 按钮，提问时可以用回形针附加文件，也可以直接拖进去。
- **开源。**每个 app 就是一个 HTML 文件，各有自己的仓库，可以读、可以 fork、可以改。

## App

{gallery(True)}

## 怎么安装

1. 下载 [Claude for Mac 或 Windows](https://claude.ai/download)（6.28899.0 或更高版本）并登录。
2. 在[商店]({STORE}/zh/)里挑一个 app，点**获取**。
3. 浏览器问要不要打开 Claude，选允许。
4. app 在 Claude 里打开后，点右上角的**分享**，再选**创建副本**。

   <img src="docs/shots/guide/copy.webp" width="520" alt="Claude 里点开分享菜单，里面有创建副本按钮">
5. 在你的副本里点**安装为 app** 并确认。
6. 在 Mac 的程序坞或启动台、Windows 的开始菜单里打开它。

**为什么要创建副本？**别人分享的工件里，调用 Claude 的部分是被 Claude 关掉的。副本属于你自己，所以里面的 Ask Claude 能用，用量算在你自己的套餐里。如果你还在别人分享的原件里，app 会提醒你。

副本不会跟着商店里的新版本自动更新。想要新版本，回商店重新获取。

## 怎么做出来的

每个 app 都是一个独立的 HTML 文件，发布成 Claude 工件。模型、文件和桌面窗口用的是 Claude 工件自带的能力，其余是浏览器里加载的开源库，没有服务器。

| 路径 | 内容 |
|---|---|
| `apps/<id>/index.html` | app 本身，单个文件。旁边的 `FEATURES.md` 列出每个控件和它的实现方式。 |
| `data/apps.json`、`data/zh.json` | 商店目录，英文和中文。 |
| `data/icons/` | app 图标，都是为这个项目画的。 |
| `site/template.html`、`build.py` | 商店页面。`python3 build.py` 生成网站（`docs/`）、商店工件（`artifact/`）和 README。 |
| `docs/` | 网站，用 GitHub Pages 发布在 [claudeappstore.000ooo.ooo]({STORE})。 |

每个 app 另有自己的仓库，里面有构建源码，上面每个 app 下的**源码**链接就是。

## 提交你的 app

做了一个能当 app 用的工件？[提一个 issue]({ISSUE})，带上工件链接、一句话介绍和一张截图。

## 注意事项

来自 Anthropic 的[帮助文章]({HELP})：

- 需要 Claude for Mac 或 Windows 6.28899.0 及以上版本。Free、Pro、Max、Ultra、Team 和 Enterprise 都能用（测试版）；Enterprise 需要所有者开启。
- 打开装好的 app 时必须联网并登录 Claude 桌面端，它向 Claude 发的请求计入你套餐的用量。
- app 在使用通知、快捷键、浮动窗口、文件或完整电脑访问前都会先问你。
- Docs、Slides 和 Sheets 类型的工件不能安装。

## 声明

这是一个独立项目，与 Anthropic、Microsoft、Adobe、Notion、Cultured Code、Figma、Miro、Xmind 以及文中提到的其他公司都没有关联，也没有得到它们的认可。提到产品名只是为了说明每个 app 替代的是什么。没有使用任何原厂 logo 或图片。

## 许可

[CC0](LICENSE)
"""
(ROOT / "README.zh-CN.md").write_text(readme_zh)
print(f"built: {len(page_data['apps'])} apps on the page and in README ({len(data['apps'])} kept in apps.json), {today}, {len(art_files)} artifact image files")

// Shared test harness for the apps in apps/<id>/index.html.
// Serves an app the way the artifact runtime does (wrapped in a document skeleton, CDN scripts only,
// window.claude.use stubbed) and gives the checks in smoke.mjs / deadbuttons.mjs a page to drive.
import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
export const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
export const CACHE = path.join(ROOT, "tests/.cache");
export const OUT = path.join(ROOT, "tests/out");
fs.mkdirSync(CACHE, { recursive: true });
fs.mkdirSync(OUT, { recursive: true });

function loadPlaywright() {
  for (const p of ["playwright", "playwright-core", "/opt/node-tools/node_modules/playwright"]) {
    try { return require(p); } catch {}
  }
  throw new Error("playwright not found: npm i playwright-core, or set NODE_PATH");
}
export const { chromium } = loadPlaywright();

export function appIds() {
  return fs.readdirSync(path.join(ROOT, "apps"), { withFileTypes: true })
    .filter(d => d.isDirectory() && !d.name.startsWith("_") && fs.existsSync(path.join(ROOT, "apps", d.name, "index.html")))
    .map(d => d.name).sort();
}

export function parseArgs(argv) {
  const ids = argv.filter(a => !a.startsWith("--"));
  const flags = Object.fromEntries(argv.filter(a => a.startsWith("--")).map(a => {
    const [k, v] = a.slice(2).split("="); return [k, v ?? true];
  }));
  return { ids: !ids.length || ids.includes("all") ? appIds() : ids, flags };
}

// The hosts the artifact CSP lets a page load from. Everything else is refused, like the real runtime.
const CDN = /^https:\/\/(cdnjs\.cloudflare\.com|cdn\.jsdelivr\.net|unpkg\.com|fonts\.googleapis\.com|fonts\.gstatic\.com)\//;
const ORIGIN = "https://app.test";

// The CDNs are reached through the npm registry (same files, and it works behind proxies that block
// the CDN hosts): jsdelivr/unpkg "/npm/<pkg>@<ver>/<path>" and cdnjs "/ajax/libs/<lib>/<ver>/<file>".
const CDNJS_PKG = { "pdf.js": "pdfjs-dist", "paper.js": "paper" };
const pending = new Map();
async function npmDir(pkg, ver) {
  const dir = path.join(CACHE, "npm", pkg.replace("/", "__") + "@" + ver);
  if (fs.existsSync(path.join(dir, "package"))) return path.join(dir, "package");
  if (pending.has(dir)) return pending.get(dir);
  const p = (async () => {
    const base = pkg.split("/").pop();
    const r = await fetch(`https://registry.npmjs.org/${pkg}/-/${base}-${ver}.tgz`);
    if (!r.ok) throw new Error(`npm ${pkg}@${ver}: ${r.status}`);
    fs.mkdirSync(dir, { recursive: true });
    const tgz = path.join(dir, "pkg.tgz");
    fs.writeFileSync(tgz, Buffer.from(await r.arrayBuffer()));
    execFileSync("tar", ["-xzf", tgz, "-C", dir]);
    // some packages unpack to a folder other than "package"
    if (!fs.existsSync(path.join(dir, "package"))) {
      const sub = fs.readdirSync(dir).find(n => n !== "pkg.tgz");
      fs.renameSync(path.join(dir, sub), path.join(dir, "package"));
    }
    return path.join(dir, "package");
  })();
  pending.set(dir, p);
  return p;
}
const TYPES = { js: "application/javascript", mjs: "application/javascript", css: "text/css", json: "application/json",
  wasm: "application/wasm", woff2: "font/woff2", woff: "font/woff", ttf: "font/ttf", map: "application/json" };
async function cdnFetch(url) {
  const u = new URL(url);
  if (/fonts\.(googleapis|gstatic)\.com/.test(u.host)) // fonts are cosmetic; serve nothing so pages fall back
    return { status: 200, contentType: u.host.includes("googleapis") ? "text/css" : "font/woff2", body: Buffer.from("") };
  let pkg, ver, file, cands;
  if (u.host === "cdnjs.cloudflare.com") {
    const m = u.pathname.match(/^\/ajax\/libs\/([^/]+)\/([^/]+)\/(.+)$/);
    if (!m) throw new Error("cdnjs path " + u.pathname);
    pkg = CDNJS_PKG[m[1]] || m[1]; ver = m[2]; file = m[3];
    cands = [file, "dist/" + file, "build/" + file, "umd/" + file, "lib/" + file, "js/" + file];
  } else {
    const m = u.pathname.replace(/^\/npm\//, "/").match(/^\/((?:@[^/]+\/)?[^@/]+)@([^/]+)\/(.+)$/);
    if (!m) throw new Error("npm path " + u.pathname);
    [, pkg, ver, file] = m; cands = [file];
  }
  const dir = await npmDir(pkg, ver);
  for (const c of [...cands, ...cands.filter(c => /\.min\.js$/.test(c)).map(c => c.replace(/\.min\.js$/, ".js"))]) {
    const f = path.join(dir, c);
    if (fs.existsSync(f) && fs.statSync(f).isFile())
      return { status: 200, contentType: TYPES[c.split(".").pop()] || "application/octet-stream", body: fs.readFileSync(f) };
  }
  return { status: 404, contentType: "text/plain", body: Buffer.from("not in npm package: " + url) };
}

// The page as the platform serves it: the artifact file inside a document skeleton.
function wrap(id) {
  const src = fs.readFileSync(path.join(ROOT, "apps", id, "index.html"), "utf8");
  return `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"></head><body>${src}</body></html>`;
}

// window.claude stub. Modes: "browser" (desktop has only install), "installed" (full desktop API).
// window.__STUB.sample controls sample(): {mode:"ok"|"not_granted"|"rate_limited"|"offline"|"truncated"|"badjson"|"slow"|"null", text, json}
function stubScript(opts) {
  return `(() => {
  const OPTS = ${JSON.stringify(opts)};
  const S = window.__STUB = { mode: OPTS.mode, winOpts: [], saves: [], dock: 0, sampleCalls: [], tts: 0,
    sample: Object.assign({ mode: "ok", text: "OK", json: {} }, OPTS.sample || {}) };
  if (OPTS.storageThrows) {
    const thrower = { get() { throw new DOMException("denied", "SecurityError"); } };
    try { Object.defineProperty(window, "localStorage", thrower); } catch {}
    try { Object.defineProperty(window, "indexedDB", thrower); } catch {}
  }
  const err = (code, text) => Object.assign(new Error(code), { code, message: code, text });
  function deep(name, thenable) {
    const fn = function () {};
    return new Proxy(fn, {
      get(t, k) {
        if (k === "then") return thenable ? (res) => res(deep(name, false)) : undefined;
        if (k === Symbol.toPrimitive) return () => "";
        if (typeof k === "symbol") return undefined;
        return deep(name + "." + k, false);
      },
      apply(t, self, args) {
        const n = name;
        if (n.endsWith("install.state")) return Promise.resolve("installed");
        if (n.endsWith("permissions.state")) return Promise.resolve("granted");
        if (n.endsWith("os.platform")) return Promise.resolve(OPTS.platform || "darwin");
        if (n.endsWith("window.setOptions")) { S.winOpts.push(args[0]); return Promise.resolve(); }
        if (n.endsWith("dock.setIcon")) { S.dock++; return Promise.resolve(); }
        if (/\\.fs\\./.test(n)) return Promise.reject(err("ENOENT"));
        return deep(n + "()", true);
      }
    });
  }
  async function sample(input, o = {}) {
    S.sampleCalls.push({ input: typeof input === "string" ? input.slice(0, 2000) : input, tools: !!o.tools });
    const m = S.sample.mode;
    if (m === "not_granted" || m === "rate_limited" || m === "refused" || m === "session_expired") throw err(m);
    if (m === "offline") throw err("network_error");
    if (m === "slow") await new Promise((r, j) => { const t = setTimeout(r, 10000); o.signal?.addEventListener("abort", () => { clearTimeout(t); j(err("cancelled")); }); });
    if (typeof S.sample.handler === "function") return S.sample.handler(input, o);
    const text = m === "badjson" ? "Sorry, here you go: {not json" : String(S.sample.text);
    try { o.onText?.({ text, delta: text }); } catch {}
    return { text, truncated: m === "truncated" };
  }
  sample.json = async (input, o = {}) => {
    const r = await sample(input, o);
    if (S.sample.mode === "badjson") throw err("invalid_json", r.text);
    return S.sample.json;
  };
  sample.limits = async () => ({ maxPromptBytes: 262144, images: { maxImages: 20, mediaTypes: ["image/png", "image/jpeg", "image/webp", "image/gif"] } });
  const downloads = { save: async (f) => { S.saves.push({ filename: f?.filename, size: (f?.data?.length ?? f?.data?.size ?? f?.data?.byteLength ?? 0) }); return { saved: true }; } };
  const tts = new Proxy({}, { get: (t, k) => k === "then" ? undefined : async () => { S.tts++; } });
  const desktop = OPTS.mode === "installed" ? deep("desktop", false)
    : { install: { state: async () => "available", request: async () => {} } };
  window.claude = { use: async (n) => {
    if (n === "sample") return S.sample.mode === "null" ? null : sample;
    if (n === "desktop") return desktop;
    if (n === "downloads") return downloads;
    if (n === "tts") return tts;
    return null;
  } };
  // the runtime opens nothing for these
  window.alert = () => {}; window.confirm = () => false; window.prompt = () => null; window.print = () => {};
})();`;
}

export async function launch() {
  const executablePath = process.env.CHROME_PATH || undefined;
  return chromium.launch({ executablePath, headless: true, args: ["--no-sandbox", "--disable-gpu", "--font-render-hinting=none"] });
}

// Open one app. Returns {page, ctx, errors, consoleErrors, csp, close}
export async function openApp(browser, id, { locale = "en-US", mode = "browser", width = 1280, height = 800,
  colorScheme = "light", storageThrows = false, sample, platform } = {}) {
  const ctx = await browser.newContext({ locale, viewport: { width, height }, colorScheme, acceptDownloads: false,
    extraHTTPHeaders: { "accept-language": locale } });
  await ctx.addInitScript(stubScript({ mode, storageThrows, sample, platform }));
  const errors = [], consoleErrors = [], blocked = [];
  await ctx.route("**/*", async (route) => {
    const url = route.request().url();
    if (url === ORIGIN + "/" || url.startsWith(ORIGIN + "/?")) return route.fulfill({ status: 200, contentType: "text/html; charset=utf-8", body: wrap(id) });
    if (url.startsWith("data:") || url.startsWith("blob:")) return route.continue();
    if (CDN.test(url)) {
      try { const r = await cdnFetch(url); if (r.status >= 400) blocked.push(r.status + " " + url); return route.fulfill({ status: r.status, contentType: r.contentType, body: r.body, headers: { "access-control-allow-origin": "*" } }); }
      catch (e) { blocked.push("fetch failed " + url); return route.abort(); }
    }
    blocked.push(url);
    return route.abort("blockedbyclient");
  });
  const page = await ctx.newPage();
  page.on("pageerror", e => errors.push(String(e && e.stack || e).split("\n").slice(0, 3).join(" | ")));
  page.on("console", m => { if (m.type() === "error") consoleErrors.push(m.text().slice(0, 300)); });
  await page.goto(ORIGIN + "/", { waitUntil: "load", timeout: 60000 });
  await page.waitForTimeout(800);
  return { page, ctx, errors, consoleErrors, blocked, close: () => ctx.close() };
}

// Visible interactive controls with a hit test at their centre. Runs in the page.
export const CONTROLS_JS = `(() => {
  const sel = 'button,a[href],input:not([type=hidden]),select,textarea,[contenteditable=""],[contenteditable=true],[role=button],[role=menuitem],[role=tab]';
  const vw = innerWidth, vh = innerHeight, out = [];
  // A painted layer over most of the window (a dialog's backdrop, a start screen) legitimately covers what is
  // behind it. A layer nobody can see that still takes the clicks is the bug this check exists for.
  const painted = (cs) => { const m = cs.backgroundColor.match(/rgba?\(([^)]+)\)/); const a = m ? m[1].split(',').map(Number) : [0, 0, 0, 0];
    return (a.length < 4 || a[3] > 0.02) && cs.backgroundColor !== 'transparent' || cs.backdropFilter !== 'none' || cs.backgroundImage !== 'none'; };
  // the layer (dialog, or painted fixed/absolute box over half the window) that holds el, if any
  const modalLayer = (el) => { if (!el || !el.closest) return null;
    const d = el.closest('dialog[open],[role=dialog],[aria-modal=true]'); if (d) return d;
    for (let e = el; e && e !== document.body; e = e.parentElement) { const cs = getComputedStyle(e);
      if (cs.position === 'fixed' || cs.position === 'absolute') { const r = e.getBoundingClientRect();
        if (r.width * r.height >= 0.5 * vw * vh && painted(cs)) return e; } }
    return null; };
  // covered by a modal layer that does not itself hold the control (an app whose main view is a full-window layer still counts)
  const underModal = (top, el) => { const L = modalLayer(top); return !!L && !L.contains(el); };
  const label = (el) => (el.getAttribute('aria-label') || el.title || el.textContent || el.placeholder || el.name || el.id || el.className || el.tagName).toString().replace(/\\s+/g, ' ').trim().slice(0, 50);
  const region = (el) => { for (let e = el; e && e !== document.documentElement; e = e.parentElement) {
      const cs = getComputedStyle(e); const r = cs.getPropertyValue('app-region') || cs.getPropertyValue('-webkit-app-region');
      if (r === 'no-drag') return 'no-drag'; if (r === 'drag') return 'drag'; } return ''; };
  document.querySelectorAll(sel).forEach((el, i) => {
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || +cs.opacity === 0 || cs.pointerEvents === 'none') return;
    if (el.disabled) return;
    // content of a closed <details> keeps its boxes in current Chromium but is not shown
    const d = el.closest('details:not([open])'); if (d && !el.closest('summary')) return;
    if (el.type === 'file' || el.type === 'range' && +cs.opacity < 0.05) return;
    const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    if (cx < 0 || cy < 0 || cx >= vw || cy >= vh) return;
    // clipped by a scrolling ancestor
    let clipped = false; for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
      const ps = getComputedStyle(p); if (/(auto|scroll|hidden)/.test(ps.overflow + ps.overflowX + ps.overflowY)) {
        const pr = p.getBoundingClientRect(); if (cx < pr.left || cx > pr.right || cy < pr.top || cy > pr.bottom) { clipped = true; break; } } }
    if (clipped) return;
    const top = document.elementFromPoint(cx, cy);
    const ok = !!top && (top === el || el.contains(top) || top.contains(el) && top.tagName === 'LABEL' || top.closest('label') === el.closest('label') && el.closest('label'));
    out.push({ i, bottom: Math.round(r.bottom), cy: Math.round(cy), tag: el.tagName.toLowerCase(), label: label(el), x: Math.round(cx), y: Math.round(cy), top: Math.round(r.top),
      covered: !ok, by: ok ? '' : (top ? (top.tagName.toLowerCase() + (top.id ? '#' + top.id : '') + (top.className && typeof top.className === 'string' ? '.' + top.className.trim().split(/\\s+/).slice(0, 2).join('.') : '')) : 'nothing'),
      byModal: !ok && underModal(top, el), region: region(el) });
  });
  return out;
})()`;

export function writeReport(name, data) {
  const f = path.join(OUT, name);
  fs.writeFileSync(f, typeof data === "string" ? data : JSON.stringify(data, null, 2));
  return f;
}

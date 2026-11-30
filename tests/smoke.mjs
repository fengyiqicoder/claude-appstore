// Smoke test (TEST_STANDARD §2.1 + §2.3 matrix) for every app or the ones named.
//   node tests/smoke.mjs [id ...|all] [--jobs=3]
// Per app: en/zh x browser/installed at 1280, then en and zh at 900/600/400 in light and dark.
// Fails on: page errors, controls covered by a non-modal layer, controls under the installed drag strip
// or inside app-region:drag without no-drag, horizontal page scroll, a request outside the CSP hosts.
import { launch, openApp, parseArgs, CONTROLS_JS, writeReport } from "./lib.mjs";

const { ids, flags } = parseArgs(process.argv.slice(2));
const jobs = +flags.jobs || 3;

const MAIN = [
  { locale: "en-US", mode: "browser" }, { locale: "zh-CN", mode: "browser" },
  { locale: "en-US", mode: "installed" }, { locale: "zh-CN", mode: "installed" },
];
const SIZES = [];
for (const width of [900, 600, 400]) for (const colorScheme of ["light", "dark"]) for (const locale of ["en-US", "zh-CN"])
  SIZES.push({ width, colorScheme, locale, mode: width === 400 ? "browser" : "installed" });

async function one(browser, id) {
  const res = { id, combos: 0, problems: [], warnings: [] };
  const add = (combo, kind, detail) => res.problems.push({ combo, kind, detail });
  for (const c of [...MAIN, ...SIZES]) {
    const tag = `${c.locale}/${c.mode}/${c.width || 1280}/${c.colorScheme || "light"}`;
    let app;
    try {
      app = await openApp(browser, id, c);
      const { page } = app;
      if (c.mode === "installed") await page.waitForTimeout(400);
      const ctrls = await page.evaluate(CONTROLS_JS);
      const info = await page.evaluate(() => ({
        sw: document.scrollingElement.scrollWidth, cw: document.scrollingElement.clientWidth,
        winOpts: window.__STUB.winOpts, dock: window.__STUB.dock, title: document.title,
      }));
      res.combos++;
      for (const e of app.errors) add(tag, "pageerror", e);
      for (const b of app.blocked) add(tag, "blocked-request", b);
      if (info.sw > info.cw + 1) add(tag, "h-scroll", `scrollWidth ${info.sw} > ${info.cw}`);
      const covered = ctrls.filter(x => x.covered && !x.byModal);
      for (const x of covered.slice(0, 12)) add(tag, "covered", `${x.tag} "${x.label}" @${x.x},${x.y} under ${x.by}`);
      if (covered.length > 12) add(tag, "covered", `+${covered.length - 12} more`);
      if (c.mode === "installed") {
        const opts = info.winOpts.at(-1) || {};
        const dh = +opts.dragHeight || 0;
        if (new Set(info.winOpts.map(o => JSON.stringify(o))).size > 1) add(tag, "winopts-changed", JSON.stringify(info.winOpts));
        // centre under the strip or inside a drag region: the control cannot be clicked at all
        const under = ctrls.filter(x => !x.byModal && (x.cy < dh || x.region === "drag"));
        for (const x of under.slice(0, 12)) add(tag, "drag-strip", `${x.tag} "${x.label}" top=${x.top} region=${x.region || "-"} dragHeight=${dh}`);
        // only the top few pixels under the strip: clickable, but a click on its top edge is lost
        const edge = ctrls.filter(x => !x.byModal && x.cy >= dh && x.top < dh && x.region !== "drag");
        for (const x of edge.slice(0, 6)) res.warnings.push({ combo: tag, kind: "drag-strip-edge", detail: `${x.tag} "${x.label}" top=${x.top} dragHeight=${dh}` });
        if (!info.dock) add(tag, "no-dock-icon", "desktop.app.dock.setIcon never called");
        res.dragHeight = dh;
      }
      if (c.locale === "en-US" && !c.width && c.mode === "browser") res.title = info.title;
    } catch (e) {
      add(tag, "crash", String(e).split("\n")[0]);
    } finally { await app?.close().catch(() => {}); }
  }
  return res;
}

const browser = await launch();
const results = [];
const queue = [...ids];
await Promise.all(Array.from({ length: Math.min(jobs, queue.length) }, async () => {
  while (queue.length) {
    const id = queue.shift();
    const r = await one(browser, id);
    results.push(r);
    const kinds = {};
    for (const p of r.problems) kinds[p.kind] = (kinds[p.kind] || 0) + 1;
    const w = r.warnings.length ? ` (${r.warnings.length} warnings)` : "";
    console.log(`${r.problems.length ? "FAIL" : "ok  "} ${id.padEnd(18)} ${r.combos} combos ${JSON.stringify(kinds)}${w}`);
  }
}));
await browser.close();
results.sort((a, b) => a.id.localeCompare(b.id));
const f = writeReport(`smoke-${ids.length === 1 ? ids[0] : "all"}.json`, results);
const failing = results.filter(r => r.problems.length).length;
console.log(`\n${results.length - failing}/${results.length} apps clean. Report: ${f}`);
process.exitCode = failing ? 1 : 0;

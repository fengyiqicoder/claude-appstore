// Key paths for the PowerPoint AI Alt changes that bring it in line with Word and Excel AI Alt
// (start in the editor, bring-your-files card, account menu, Design tab theme and variant galleries).
// Real mouse and keyboard through Playwright; runs in the installed window at 1440x900, en-US and zh-CN.
//   node tests/ppt-parity.mjs [--shots]
import { launch, openApp, parseArgs, OUT, writeReport } from "./lib.mjs";

const { flags } = parseArgs(process.argv.slice(2));
const browser = await launch();
const results = [];
let failed = 0;

async function run(locale) {
  const app = await openApp(browser, "slide-maker", { locale, mode: "installed", width: 1440, height: 900 });
  const { page } = app;
  const zh = locale.startsWith("zh");
  const checks = [];
  const check = (name, ok, detail = "") => { checks.push({ name, ok: !!ok, detail }); if (!ok) failed++; };
  const shot = async n => { if (flags.shots) await page.screenshot({ path: `${OUT}/ppt-${locale}-${n}.png` }); };
  const state = () => page.evaluate(() => ({
    view, theme: deck?.theme, accent: deck?.brand?.accent || null, slides: deck?.slides.length,
    bring: !document.getElementById("bringBar").hidden,
    accentCss: getComputedStyle(document.documentElement).getPropertyValue("--accent").trim(),
  }));

  // 1. first launch opens the editor with a blank title slide and the bring card, like Word
  let s = await state();
  check("first launch opens the editor", s.view === "editor", s.view);
  check("blank deck has one slide", s.slides === 1, String(s.slides));
  check("bring card shows on first launch", s.bring);
  check("PowerPoint accent colour", s.accentCss === "#c43e1c", s.accentCss);
  check("bring card text translated", (await page.locator("#bringBar b").innerText()) === (zh ? "把你的 PowerPoint 文件带过来" : "Bring your PowerPoint files"));
  await shot("1-launch");

  // 2. Skip hides the card and it stays hidden after a reload
  await page.click("#bbSkip");
  s = await state();
  check("Skip hides the card", !s.bring);
  // type a title so the deck is saved, then reload: the same deck reopens in the editor
  await page.click("#slideBox [contenteditable]");
  await page.keyboard.type("Quarterly review");
  await page.waitForTimeout(900);
  await page.reload({ waitUntil: "load" });
  await page.waitForTimeout(1200);
  s = await state();
  check("reload reopens the last deck in the editor", s.view === "editor");
  check("reloaded deck kept the typed title", await page.evaluate(() => /Quarterly review/.test(deck.slides[0].title)));
  check("card stays hidden after Skip", !s.bring);

  // 3. Design tab: inline theme gallery and variants
  await page.click('#rtabs [data-tab="design"]');
  const tiles = await page.locator("#themeGal .thb").count();
  check("theme gallery shows every theme", tiles === 13, String(tiles));
  check("current theme is marked", await page.locator('#themeGal .thb.on[data-th="office"]').count() === 1);
  await shot("2-design");
  await page.click('#themeGal .thb[data-th="ink"]');
  s = await state();
  check("clicking a theme tile applies it", s.theme === "ink", s.theme);
  check("the clicked tile is marked", await page.locator('#themeGal .thb.on[data-th="ink"]').count() === 1);
  const vars = await page.locator("#varGal .thb").count();
  check("four variants for the theme", vars === 4, String(vars));
  check("variant 1 marked by default", await page.locator("#varGal .thb.on").first().getAttribute("data-acc") === "38BDF8");
  await page.click("#varGal .thb:nth-child(2)");
  s = await state();
  check("variant 2 sets the accent", s.accent === "C43E1C", String(s.accent));
  const titleColour = await page.evaluate(() => {
    const el = [...document.querySelectorAll("#slideBox .sl *")].find(n => getComputedStyle(n).color === "rgb(196, 62, 28)" || getComputedStyle(n).backgroundColor === "rgb(196, 62, 28)" || getComputedStyle(n).borderColor === "rgb(196, 62, 28)");
    return !!el;
  });
  check("slide uses the variant accent", titleColour);
  await page.keyboard.press(process.platform === "darwin" ? "Meta+z" : "Control+z");
  await page.waitForTimeout(200);
  s = await state();
  check("undo takes the variant back", s.accent === null, String(s.accent));
  await page.click("#varGal .thb:nth-child(3)");
  await page.click('#themeGal .thb[data-th="paper"]');
  s = await state();
  check("a new theme starts at variant 1", s.theme === "paper" && s.accent === null, `${s.theme} ${s.accent}`);
  await page.click("#themeBtn");
  check("More Themes opens the full picker", await page.locator("#pop:not([hidden]) .lgrid button").count() === 13);
  await page.keyboard.press("Escape");
  await page.mouse.click(700, 600);

  // 4. account button: set the name used on comments
  await page.click("#acctBtn");
  await page.locator("#pop .pin input").fill("Edmund");
  await page.keyboard.press("Enter");
  check("account initial shows the name", (await page.locator("#acctIn").innerText()) === "E");
  check("name is the comment author", await page.evaluate(() => cmAuthor() === "Edmund"));
  await shot("3-account");

  // 5. the home page with Claude generation is still one click away
  await page.click("#acctBtn");
  await page.locator("#pop .mi", { hasText: zh ? "所有演示文稿" : "All presentations" }).click();
  await page.waitForTimeout(400);
  s = await state();
  check("All presentations opens the home page", s.view === "home", s.view);
  check("the saved deck is listed under Recent", await page.locator("#recent").innerText().then(t => /Quarterly review/.test(t)));
  await shot("4-home");

  check("no page errors", !app.errors.length, app.errors.join(" ; "));
  results.push({ locale, checks });
  await app.close();
}

for (const l of ["en-US", "zh-CN"]) await run(l);

// 6. a fresh window with a saved deck but no Skip: Create with Claude goes to the outline form
{
  const app = await openApp(browser, "slide-maker", { locale: "en-US", mode: "installed", width: 1440, height: 900 });
  const { page } = app;
  const checks = [];
  await page.click("#bbClaude");
  await page.waitForTimeout(400);
  const v = await page.evaluate(() => ({ view, focus: document.activeElement?.id }));
  checks.push({ name: "Create with Claude opens the topic box", ok: v.view === "home" && v.focus === "topicIn", detail: JSON.stringify(v) });
  if (!(v.view === "home" && v.focus === "topicIn")) failed++;
  results.push({ locale: "en-US (Create with Claude)", checks });
  await app.close();
}

await browser.close();
for (const r of results) {
  console.log(`\n${r.locale}`);
  for (const c of r.checks) console.log(`  ${c.ok ? "pass" : "FAIL"} ${c.name}${c.detail && !c.ok ? "  (" + c.detail + ")" : ""}`);
}
const total = results.reduce((n, r) => n + r.checks.length, 0);
console.log(`\n${total - failed}/${total} checks passed. Report: ${writeReport("ppt-parity.json", results)}`);
process.exitCode = failed ? 1 : 0;

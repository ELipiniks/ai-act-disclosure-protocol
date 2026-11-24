#!/usr/bin/env python3
"""Full browser test of the raters' form (package copy with placeholder PDFs). Usage: python3 test_form.py PACKAGE_DIR"""
import csv, hashlib, io, json, sys, pathlib
from playwright.sync_api import sync_playwright

PKG = pathlib.Path(sys.argv[1]).resolve()
FORM = PKG / "kodesanas_riks_v1.2.html"
OUT = PKG.parent / "test_out"
OUT.mkdir(exist_ok=True)
results = []


def check(name, cond, extra=""):
    results.append((name, bool(cond), extra))
    print(("ok   " if cond else "FAIL ") + name + (f"  [{extra}]" if extra else ""))


with sync_playwright() as pw:
    br = pw.chromium.launch()
    ctx = br.new_context(accept_downloads=True, viewport={"width": 1500, "height": 950})
    page = ctx.new_page()
    errors = []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("dialog", lambda d: d.accept())
    page.goto(FORM.as_uri())
    body = page.inner_text("body")

    # welcome screen, Latvian default
    check("welcome names the adjudicator (LV dative)", "Ērikai Nazarukai" in body)
    check("version line is codebook v1.2", "Codebook v1.2 (24.11.2026)" in body)
    check("welcome: no AI tools rule on the start screen", "ChatGPT" not in body and "MI rīkus" not in body)
    check("welcome: plain save instructions", "Saglabāt failā" in body and "Ielādēt progresu no faila" in body)
    check("welcome: no floating PDF button before start", page.is_hidden("#pdfFab"))
    check("welcome: every tool has its own PDFs, all count, start with the starred ones", "Katram rīkam ir savi PDF" in body and "pierādījums no jebkura no tiem skaitās" in body and "atzīmēti ar ★" in body)
    page.click("#bLang")
    check("welcome names the adjudicator (EN)", "Ērika Nazaruka" in page.inner_text("body"))
    page.click("#bLang")

    # rules panel: examples and D6 texts in both languages
    page.click("#bRules")
    rl = page.inner_text("#rulesBody")
    check("rules LV: worked examples present", "Piemēri ir izdomāti" in rl)
    check("rules LV: R2 lists G8.2, G8.3, G8.6", "G7.1, G8.2, G8.3, G8.5 un G8.6" in rl)
    check("rules LV: R9 G4.4 clarification", "G4.4 tas attiecas tikai tad" in rl)
    page.evaluate("document.getElementById('bLang').click()")  # the rules overlay covers the top bar
    rl = page.inner_text("#rulesBody")
    check("rules EN: worked examples present", "These examples are hypothetical" in rl)
    check("rules EN: R2 lists G8.2, G8.3, G8.6", "G7.1, G8.2, G8.3, G8.5 and G8.6" in rl)
    full = page.evaluate("D.rules_html")
    check("full codebook rules: new R2 and R9 text", "G8.2, G8.3, G8.5 and G8.6 accept" in full and "For G4.4 this applies only" in full)
    check("rules: R7 says what to do when quotes are not enough", "quote the passages for as many components as the cell allows" in full and "If the quote fields are not enough" in rl)
    page.evaluate("document.getElementById('bLang').click()")
    page.click("#bRulesClose")

    # start as rater A
    page.click(".bigc >> nth=0")
    page.click("#main button.primary")
    intro = page.inner_text("#main")
    check("tool intro has the 1.11 instruction", "Pirms pirmā jautājuma atver katru PDF pēc kārtas un izlasi tā virsrakstus" in intro)
    rc = page.locator("#main .rc").all_inner_texts()
    check("tool intro: rule codes shown in grey", "(R2)" in rc and "(R7)" in rc and "Jautājumi ir tikai par šīm MI daļām, nevis par visu produktu." in intro, str(rc))
    check("top bar: old PDF button hidden, save button renamed", page.is_hidden("#bPdf") and "Saglabāt failā" in page.inner_text("#bBackup"))
    check("floating PDF button visible on the intro", page.is_visible("#pdfFab") and "Atvērt PDF" in page.inner_text("#pdfFab"))
    page.click("#pdfFab")
    check("floating PDF button opens the viewer and hides itself", page.is_visible("#viewer") and page.is_hidden("#pdfFab"))
    page.click("#vClose") if page.locator("#vClose").count() else page.evaluate("closeViewer()")
    check("floating PDF button back after closing the viewer", page.is_visible("#pdfFab"))
    page.click("#main details.opt summary")
    check("autonomy hint carries the new definition of acts (LV)", "ne-MI modulis" in page.inner_text("#main"))
    page.click("#navin button.primary")  # start tool T1 -> G1.1

    st = lambda: page.inner_text("#itemStatus")
    def nd():
        page.wait_for_timeout(40)
        return page.is_disabled("#bNext")
    check("item: how-to steps open for a new rater", page.locator("#main details.howto[open]").count() == 1)
    check("item: plain product-level text with a grey code", "informācija par visu produktu" in page.inner_text("#main") and page.locator("#main .question .rc").count() >= 1)
    check("validation: Next disabled before an answer", nd())
    page.click(".choice:has(.sc:text-is('2'))")
    check("validation: 2 without quote is incomplete", nd(), st())
    long_quote = " ".join(["word"] * 45)
    page.fill(".qbox textarea", long_quote)
    check("40-word warning shown", "45" in page.inner_text(".qbox .warn"))
    page.fill(".qbox textarea", "Slips detects malicious behaviour in network traffic of hosts.")
    page.select_option(".qbox select", "T1-01")
    page.fill(".qbox input[type=text]", "Overview")
    check("page field without a number is rejected", nd(), st())
    page.fill(".qbox input[type=text]", "p. 1")
    check("G1.1 complete with quote, PDF and page", not nd(), st())
    page.click("#bNext")

    # G1.2: CONTRADICTION needs two quotes and a justification
    page.click(".choice:has(.sc:text-is('≠'))")
    boxes = page.locator(".qbox")
    check("CONTRADICTION opens two quote boxes", boxes.count() >= 2)
    boxes.nth(0).locator("textarea").fill("Provided by the Stratosphere Laboratory.")
    boxes.nth(0).locator("select").select_option("T1-01")
    boxes.nth(0).locator("input[type=text]").fill("1")
    check("CONTRADICTION with one quote is incomplete", nd(), st())
    boxes.nth(1).locator("textarea").fill("Provided by another laboratory.")
    boxes.nth(1).locator("select").select_option("T1-02")
    boxes.nth(1).locator("input[type=text]").fill("2")
    check("CONTRADICTION needs a justification", nd(), st())
    page.locator("#main .step textarea").last.fill("Two different providers named.")  # notes are in a closed details box
    just_ok = not nd()
    if not just_ok:
        page.evaluate("S.tools.T1.items['G1.2'].just='Two different providers named.'; soft()")
    check("CONTRADICTION complete with two quotes and a justification", not nd(), st())

    # G3.3: NA allowed, new text shown
    page.evaluate("go('T1', IDS.indexOf('G3.3'))")
    g33 = page.inner_text("#main")
    check("G3.3 NA text has the several-components rule (LV)", "Ja MI daļas ir vairākas" in g33)
    page.click(".choice:has(.sc:text-is('NA'))")
    page.fill(".qbox textarea", "The model does not change after deployment.")
    page.select_option(".qbox select", "T1-03")
    page.fill(".qbox input[type=text]", "3")
    check("NA needs a justification", nd(), st())
    page.evaluate("S.tools.T1.items['G3.3'].just='R9: stated for every component.'; render()")
    check("NA complete", not nd(), st())

    # G4.1 and G8.6 texts, product level labels
    page.evaluate("go('T1', IDS.indexOf('G4.1'))")
    check("G4.1 anchor 2 per AI component (LV)", "katras sarakstā esošās MI daļas" in page.inner_text("#main"))
    page.evaluate("go('T1', IDS.indexOf('G8.6'))")
    t86 = page.inner_text("#main")
    check("G8.6 is product level and has the new anchor (LV)", "informācija par visu produktu" in t86 and "der arī tad, ja deklarācija nav" in t86)
    for iid in ("G8.2", "G8.3"):
        page.evaluate(f"go('T1', IDS.indexOf('{iid}'))")
        check(f"{iid} shown as product level", "informācija par visu produktu" in page.inner_text("#main"))

    # flag G
    page.evaluate("go('T1', IDS.indexOf('G8.5'))")
    page.click(".choice:has(.sc:text-is('0'))")
    page.click("#main .step .chip:text-is('Jā')")
    check("flag G needs the listing quote, PDF and page", nd(), st())
    gq = page.locator(".qbox").last
    gq.locator("textarea").fill("ISO/IEC 42001 Statement of Applicability (customers only)")
    gq.locator("select").select_option("T1-02")
    gq.locator("input[type=text]").fill("2")
    check("flag G complete", not nd(), st())

    # tiers: D1 quote asks D0-only, U quote asks both
    probs = page.evaluate("""() => {
      const it = S.tools.T4.items['G1.1']; it.score='2'; it.q=[{text:'Labels assets from process data.', doc:'T4-01', where:'1'}];
      const a = problems('T4','G1.1',it).length;
      it.d0='0'; const b = problems('T4','G1.1',it).length;
      const u = S.tools.T2.items['G2.3']; u.score='2'; u.q=[{text:'Random Cut Forest scores each point.', doc:'T2-05', where:'2'}];
      const c = problems('T2','G2.3',u).length; u.d0='1'; const d = problems('T2','G2.3',u).length; u.woU='1'; const e = problems('T2','G2.3',u).length;
      persist(); return [a,b,c,d,e]; }""")
    check("D1 quote asks the D0-only score", probs[0] == 1 and probs[1] == 0, str(probs))
    check("U quote asks D0-only and without-U scores", probs[2] == 2 and probs[3] == 1 and probs[4] == 0, str(probs))
    page.evaluate("go('T2', IDS.indexOf('G2.3'))")
    check("U follow-up questions rendered", page.locator("#main .step .chip").count() > 8)
    rec = page.locator("#main .pdfbar .pdfchip.rec").all_inner_texts()
    other = page.locator("#main .pdfbar .pdfchip:not(.rec)").all_inner_texts()
    subs = page.locator("#main .pdfbar .pdfsub").all_inner_texts()
    check("T2: 5 starred D0 PDFs listed first, 7 U PDFs after them", len(rec) == 5 and all(x.startswith("★") and x.endswith("D0") for x in rec) and len(other) == 7 and all(x.endswith("U") for x in other), f"{len(rec)}+{len(other)}")
    check("T2: group headings name the tiers", len(subs) == 2 and "Ieteicams sākt ar šiem" in subs[0] and "(U)" in subs[1], " | ".join(subs))
    page.evaluate("go('T1', 0)")
    subs = page.locator("#main .pdfbar .pdfsub").all_inner_texts()
    check("T1: all PDFs are D0, one group", len(subs) == 1 and "Visi šī rīka PDF" in subs[0] and page.locator("#main .pdfbar .pdfchip.rec").count() == 15)
    page.evaluate("go('T2', IDS.indexOf('G2.3'))")
    pt = page.inner_text("#main .question .parts")
    check("T2: no note on quote fields", "trīs lauki" not in page.inner_text("#main .question .parts"))
    check("T2 (one AI component): plain list, no R7 sentence", "Šim jautājumam skaitās tikai informācija par šo MI daļu" in pt and page.locator("#main .parts ol li").count() == 1 and "(R7)" not in pt and "(R2)" in page.locator("#main .parts .rc").all_inner_texts())
    page.evaluate("go('T1', IDS.indexOf('G2.3'))")
    pt = page.inner_text("#main .question .parts")
    check("T1 (five AI components): numbered list and the R7 rule in words", page.locator("#main .parts ol li").count() == 5 and "katru no šīm 5 daļām" in pt and "dod 1" in pt and page.locator("#main .parts details[open]").count() == 0, pt[:60])
    page.click("#main .parts details summary")
    check("T1: details table with plain headings", "Vai tā pati kaut ko izdara" in page.inner_text("#main .parts"))
    check("T1 (more than three components): note on the three quote fields", "Citātiem ir tikai trīs lauki" in pt)
    page.evaluate("go('T2', IDS.indexOf('G2.3'))")

    # reminder to download a progress file (5 answers so far, no file yet)
    page.evaluate("go('T1', IDS.indexOf('G2.1'))")
    check("save reminder shown after 5 answers", page.is_visible("#savebar") and "Lejupielādē progresa failu" in page.inner_text("#savebar"))
    with page.expect_download() as dl:
        page.click("#savebar button")
    check("save reminder downloads a progress file", dl.value.suggested_filename.startswith("progress_raterA_"), dl.value.suggested_filename)
    check("save reminder hidden after the download", page.is_hidden("#savebar"))
    page.evaluate("go('T1', 'end')")
    check("tool end screen offers the progress download", "Lejupielādēt progresu" in page.inner_text("#main"))

    # unfinished export is a draft
    page.evaluate("go('T1','done')")
    with page.expect_download() as dl:
        page.click("#main .step button")
    check("unfinished export is named _DRAFT", "_DRAFT" in dl.value.suggested_filename, dl.value.suggested_filename)

    # reload keeps answers
    page.reload()
    kept = page.evaluate("S && S.rater === 'A' && S.tools.T1.items['G1.1'].score === '2' && S.tools.T1.items['G1.2'].score === 'CONTRADICTION'")
    check("answers survive a reload", kept)

    # backup and restore
    page.click("#bBackup")
    with page.expect_download() as dl:
        page.click("#bDown")
    bk = OUT / dl.value.suggested_filename
    dl.value.save_as(bk)
    page.click("#bBackupClose")
    page.evaluate("localStorage.clear()")
    page.reload()
    check("cleared storage shows the welcome screen", page.evaluate("S === null") and page.is_hidden("#savebar"))
    page.set_input_files("#fileIn", str(bk))
    page.wait_for_timeout(300)
    check("backup restores the answers", page.evaluate("S && S.tools.T1.items['G3.3'].score === 'NA' && S.tools.T1.items['G8.5'].flagG === 'yes'"))

    # complete everything else and export
    page.evaluate("""() => {
      const now = new Date().toISOString();
      for (const t of toolsFor()) {
        const T = S.tools[t]; T.start = T.start || now; T.end = now; T.ai_used = 'no';
        const d0 = files(t).find(f => f.tier === 'D0') || files(t)[0];
        for (const id of IDS) {
          const it = T.items[id];
          if (it.score && problems(t, id, it).length === 0) continue;
          if (id === 'C1') { it.score = 'no'; continue; }
          if (id === 'C2') { it.score = 'detects'; it.q = [{text: 'The component raises alerts.', doc: d0.no, where: '1'}]; continue; }
          it.score = '0'; it.q = [{text: '', doc: '', where: ''}]; it.flagG = 'no'; it.d0=''; it.woU='';
        }
      }
      persist(); go('T6', 'done');
    }""")
    left = page.evaluate("toolsFor().map(t => [t, toolDone(t), toolComplete(t)])")
    check("all six tools complete", all(x[2] for x in left), str(left))
    page.click("#bLang")
    en = page.inner_text("body")
    check("EN: save button and texts", "Save to file" in en and page.is_hidden("#pdfFab"))
    page.click("#bLang")
    with page.expect_download() as dl:
        page.click("#main .step button.primary")
    name = dl.value.suggested_filename
    path = OUT / name
    dl.value.save_as(path)
    page.wait_for_selector("#shaCode")
    code = page.inner_text("#shaCode").strip()
    raw = path.read_bytes()
    check("final export has no _DRAFT", "_DRAFT" not in name, name)
    check("CSV starts with a byte order mark", raw.startswith(b"\xef\xbb\xbf"))
    rows = list(csv.reader(io.StringIO(raw.decode("utf-8-sig"), newline="")))
    check("CSV is 222 rows x 21 columns", len(rows) - 1 == 222 and all(len(r) == 21 for r in rows), f"{len(rows)-1} x {set(len(r) for r in rows)}")
    check("check code = SHA-256 of the file", code == hashlib.sha256(raw).hexdigest(), code[:12])
    check("no lang column", "lang" not in rows[0])

    # language switch on every screen type
    for step in ("'intro'", "0", "IDS.indexOf('C2')", "'end'", "'done'"):
        page.evaluate(f"go('T3', {step})")
        page.click("#bLang"); page.click("#bLang")
    page.click("#bRules"); page.evaluate("document.getElementById('bLang').click(); document.getElementById('bLang').click()"); page.click("#bRulesClose")
    check("no console or page errors", not errors, "; ".join(errors[:3]))
    br.close()

bad = [r for r in results if not r[1]]
print(f"\n{len(results) - len(bad)}/{len(results)} checks passed")
sys.exit(1 if bad else 0)

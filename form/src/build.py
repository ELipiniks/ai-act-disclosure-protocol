#!/usr/bin/env python3
"""Build the offline rater form: data.json + live codebook text -> one HTML file.

Usage: python3 build.py CODEBOOK_MD OUT_HTML [--anonymous] [--examples] [--lang-field] [--pdf-base=DIR]
                        [--adjudicator="NAME"] [--adjudicator-lv="VĀRDS datīvā"]

Without --adjudicator the form keeps the review placeholder. The raters' package is built with the
adjudicator's name and title, the repository copy is not.
"""
import html, json, re, sys

CB, OUT = sys.argv[1], sys.argv[2]
ANON = "--anonymous" in sys.argv
EXAMPLES = "--examples" in sys.argv  # D5: worked examples in the Rules panel (approved 24.11.2026, codebook section 11)
LANG_FIELD = "--lang-field" in sys.argv  # D5: CSV column lang, not used (decided 24.11.2026)
def opt(name, default=""):
    return next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{name}=")), default)


PDF_BASE = opt("pdf-base")
ADJ, ADJ_LV = opt("adjudicator"), opt("adjudicator-lv")
assert bool(ADJ) == bool(ADJ_LV), "give --adjudicator and --adjudicator-lv together"
HERE = __file__.rsplit("/", 1)[0]
D = json.load(open(f"{HERE}/data.json"))
md = open(CB, encoding="utf-8").read().splitlines()


def section(start, stop):
    a = next(i for i, l in enumerate(md) if l.startswith(start))
    b = next(i for i, l in enumerate(md) if i > a and l.startswith(stop))
    return md[a:b]


def inline(s):
    s = s.replace("\\_", "_").replace("\\*", "*")
    s = html.escape(s, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)


def to_html(lines):
    out, para, table, ul = [], [], [], []

    def flush():
        nonlocal para, table, ul
        if para:
            out.append("<p>" + " ".join(inline(x) for x in para) + "</p>")
        if ul:
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in ul) + "</ul>")
        if table:
            rows = [r for r in table if not re.match(r"^\|\s*-", r)]
            cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
            h = "".join(f"<th>{inline(c)}</th>" for c in cells[0])
            b = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in cells[1:])
            out.append(f'<div class="tw"><table><tr>{h}</tr>{b}</table></div>')
        para, table, ul = [], [], []

    for l in lines:
        if l.startswith("### "):
            flush(); out.append(f"<h4>{inline(l[4:])}</h4>")
        elif l.startswith("## "):
            flush(); out.append(f"<h3>{inline(l[3:])}</h3>")
        elif l.startswith("|"):
            if para or ul:
                flush()
            table.append(l)
        elif l.startswith("- "):
            if para or table:
                flush()
            ul.append(l[2:])
        elif not l.strip():
            flush()
        else:
            if table or ul:
                flush()
            para.append(l)
    flush()
    return "\n".join(out)


step4 = section("**Step 4.", "**Step 5.")
rules_html = (
    "<h3>How to code (codebook, section 2, step 4)</h3>" + to_html(step4[1:])
    + to_html(section("## 4. Scores and flags", "## 5."))
    + to_html(section("## 5. General decision rules", "## 6."))
    + to_html(section("## 3. Sources and tiers", "## 4."))
)

kw = {}
for l in section("**Keywords per group.**", "## 4."):
    m = re.match(r"^\|\s*(G\d)\s*\|\s*(.+?)\s*\|$", l)
    if m:
        kw[m.group(1)] = m.group(2)
assert len(kw) == 8, kw

# The form shows the items from data.json. They must be the codebook items word for word.
cb_items, cur = [], None
for l in md:
    m = re.match(r"^\*\*(G\d\.\d) (.+?)\.\*\* Basis: (.+?)\.( Product level\.)?$", l)
    if m:
        cur = {"id": m.group(1), "title": m.group(2), "basis": m.group(3), "product": bool(m.group(4)), "lines": []}
        cb_items.append(cur)
    elif cur is not None and l.startswith("- "):
        cur["lines"].append(l[2:].replace("\\_", "_"))
    elif cur is not None and (l.startswith("#") or l.startswith("**G")):
        cur = None
assert len(cb_items) == 35, len(cb_items)
for a, b in zip(cb_items, D["items"]):
    assert a == {k: b[k] for k in ("id", "title", "basis", "product", "lines")}, ("data.json differs from the codebook", a["id"])
cb_ver = re.match(r"^# Codebook v(\d+\.\d+):", md[0]).group(1)
assert D["version"].startswith(f"Codebook v{cb_ver} "), (D["version"], cb_ver)

D["rules_html"] = rules_html
D["keywords"] = kw
D["folders"] = {"T1": "T1_Slips", "T2": "T2_Malcolm", "T3": "T3_SecurityOnion", "T4": "T4_AkamaiGuardicore",
                "T5": "T5_ExtraHop", "T6": "T6_Darktrace"}
D["short"] = {"T1": "Slips", "T2": "Malcolm", "T3": "Security Onion", "T4": "Akamai Guardicore", "T5": "ExtraHop", "T6": "Darktrace"}
D["adjudicator"] = "the adjudicator" if ANON else "the adjudicator, " + (ADJ or "[name removed for review]")
for t, docs in D["docs"].items():
    for d in docs:
        assert d["access"] in ("PUBLIC", "GATED", "FREE-REG", "NOT AVAILABLE"), d

# ---- Latvian texts (concise translation, logic stays from the EN codebook) ----
LV = json.load(open(f"{HERE}/lv.json", encoding="utf-8"))


def parts(lines):
    out = {}
    cur = None
    for l in lines:
        m = re.match(r"^(Question|2|1|0|NA|Note): ", l)
        if m:
            cur = m.group(1)
            out[cur] = out.get(cur, 0) + 1
    return out


for it in D["items"]:
    lv = LV["items"][it["id"]]
    en_p, lv_p = parts(it["lines"]), parts(lv["lines"])
    assert lv_p.get("Question") == 1 and lv_p.get("2") == 1, it["id"]
    for k in ("1", "0", "Note"):
        assert en_p.get(k, 0) == lv_p.get(k, 0), (it["id"], k, en_p, lv_p)
    en_na = next((l for l in it["lines"] if l.startswith("NA: ")), "NA: never")
    assert (not en_na.startswith("NA: never")) == ("NA" in lv_p), (it["id"], "NA")
    it["lv"] = lv
assert set(LV["items"]) == {i["id"] for i in D["items"]}
for g in D["groups"]:
    g["lv"] = LV["groups"][g["id"]]
for c in D["context"]:
    c["lv"] = LV["context"][c["id"]]
D["context"][0]["q_short"] = "Does the provider publicly state how it classifies its AI under the AI Act (for example \"not high-risk\" or \"limited-risk\")?"
D["context"][1]["q_short"] = "What is the highest autonomy of the AI that the PDFs document: detects, recommends or acts?"
assert len(LV["components"]) == len(D["components"])
for c, l in zip(D["components"], LV["components"]):
    c["lv"] = l
D["pdf_base"] = PDF_BASE
D["lang_field"] = LANG_FIELD
D["rules_short"] = {k: open(f"{HERE}/rules_{k}.html", encoding="utf-8").read() for k in ("lv", "en")}
if EXAMPLES:
    for k in ("lv", "en"):
        D["rules_short"][k] += "\n" + open(f"{HERE}/examples/examples_{k}.html", encoding="utf-8").read()
D["adjudicator_lv"] = "koordinatoram" if ANON else (ADJ_LV or "[vārds izņemts recenzijai]")

data = json.dumps(D, ensure_ascii=False)
assert "</script" not in data.lower()
tpl = open(f"{HERE}/template3.html", encoding="utf-8").read()
assert tpl.count("__DATA__") == 1
open(OUT, "w", encoding="utf-8").write(tpl.replace("__DATA__", data))
print("wrote", OUT, len(tpl) + len(data), "bytes;", "rules", len(rules_html), "chars")

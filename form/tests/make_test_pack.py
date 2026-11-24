#!/usr/bin/env python3
"""Make a test copy of the coding package: a built form next to the tool folders, one placeholder PDF per listed file.

Usage: python3 make_test_pack.py FORM_HTML OUT_DIR
Then:  python3 test_form.py OUT_DIR   (Playwright with Chromium)
"""
import json, os, re, shutil, sys

form, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
shutil.copy(form, os.path.join(out, "kodesanas_riks_v1.2.html"))
D = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', open(form, encoding="utf-8").read(), re.S).group(1))
PDF = (b"%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj 2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj "
       b"3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 200 200]>>endobj\ntrailer<</Root 1 0 R>>\n%%EOF\n")
n = 0
for t, docs in D["docs"].items():
    os.makedirs(os.path.join(out, D["folders"][t]), exist_ok=True)
    for d in docs:
        if d["access"] not in ("GATED", "NOT AVAILABLE"):
            open(os.path.join(out, D["folders"][t], d["file"]), "wb").write(PDF)
            n += 1
print("placeholder PDFs:", n)

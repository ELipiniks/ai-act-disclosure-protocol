#!/usr/bin/env python3
"""Build the evidence-pack manifest (SHA-256 per file).

Usage: python3 make_manifest.py [pack_folder]
Reads evidence_pack_urls.csv in the pack folder, finds each listed file in the
tool sub-folders, and writes manifest.csv and manifest_problems.txt.
Manifest columns follow codebook v1.1, step 2: file, URL, tier (pre-assigned),
access (PUBLIC, FREE-REG, GATED), version or date shown on the page, date saved,
SHA-256. The source archives in _arhivs_repo are listed for reproducibility only;
raters do not receive them.
"""
import csv
import datetime as dt
import hashlib
import os
import sys

PACK = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(__file__))
LIST = os.path.join(PACK, "evidence_pack_urls.csv")
SKIP_DIRS = {"_arhivs_repo", "_kalibracijas_paka", "_kodesanas_paka", "_to_delete", "_kodesana", "_analize"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    rows = list(csv.DictReader(open(LIST, encoding="utf-8")))
    on_disk = {}
    for root, dirs, files in os.walk(PACK):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        for name in files:
            if name.lower().endswith((".pdf", ".html", ".htm", ".png", ".txt", ".md")) and root != PACK:
                on_disk.setdefault(name.lower(), []).append(os.path.join(root, name))

    problems = []
    out = []
    listed = set()
    for r in rows:
        fn = r["file_name"].lower()
        listed.add(fn)
        paths = on_disk.get(fn, [])
        rec = {k: r.get(k, "") for k in ("tool_id", "doc_no", "file_name", "url", "access", "tier", "version_or_date", "title")}
        if r["access"] in ("GATED", "NOT AVAILABLE"):
            rec.update(present=r["access"] + " (not saved)", sha256="", bytes="", date_saved="", path="")
        elif not paths:
            rec.update(present="MISSING", sha256="", bytes="", date_saved="", path="")
            problems.append(f"MISSING {r['doc_no']} {r['file_name']} {r['url']}")
        else:
            p = paths[0]
            if len(paths) > 1:
                problems.append(f"DUPLICATE {r['file_name']}: {paths}")
            st = os.stat(p)
            rec.update(present="Y", sha256=sha256(p), bytes=st.st_size,
                       date_saved=dt.datetime.utcfromtimestamp(st.st_mtime).strftime("%Y-%m-%d"),
                       path=os.path.relpath(p, PACK))
            if r["tool_id"] == "T5" and not r.get("version_or_date", "").strip():
                problems.append(f"NO VERSION RECORDED {r['doc_no']} (ExtraHop: write the version banner or date in version_or_date)")
            if st.st_size < 5000:
                problems.append(f"SMALL FILE (check content) {p} {st.st_size} bytes")
        out.append(rec)

    for name, paths in on_disk.items():
        if name not in listed:
            for p in paths:
                problems.append(f"NOT IN LIST {os.path.relpath(p, PACK)}")

    arch = os.path.join(PACK, "_arhivs_repo")
    if os.path.isdir(arch):
        for name in sorted(os.listdir(arch)):
            p = os.path.join(arch, name)
            st = os.stat(p)
            out.append({"tool_id": "REPO", "doc_no": "", "file_name": name, "url": "codeload.github.com (pinned commit in file name)",
                        "access": "PUBLIC", "tier": "", "version_or_date": "commit in file name",
                        "title": "source archive (reproducibility only, not given to raters)", "present": "Y", "sha256": sha256(p), "bytes": st.st_size,
                        "date_saved": dt.datetime.utcfromtimestamp(st.st_mtime).strftime("%Y-%m-%d"),
                        "path": os.path.relpath(p, PACK)})

    cols = ["tool_id", "doc_no", "file_name", "title", "url", "tier", "access", "version_or_date", "date_saved", "present", "sha256", "bytes", "path"]
    with open(os.path.join(PACK, "manifest.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(out)
    with open(os.path.join(PACK, "manifest_problems.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(problems) + ("\n" if problems else "No problems found.\n"))
    present = sum(1 for o in out if o["present"] == "Y")
    print(f"manifest.csv: {len(out)} rows, {present} files hashed, {len(problems)} problems (see manifest_problems.txt)")


if __name__ == "__main__":
    main()

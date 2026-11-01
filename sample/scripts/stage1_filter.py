"""Stage 1 of the open-source screening: AI/ML term filter.

A repository passes stage 1 when an AI/ML term occurs in its GitHub description,
its topics or its README (all from the archived search, data/gh_search_2026-10-25.tgz),
or in its documentation files (*.md, *.rst, *.adoc, *.txt; data/docs_ai_hits.json,
produced by clone_docs.sh and grep_docs.py). Repositories without any such term are
excluded with the reason "no AI/ML term".

Usage: python3 stage1_filter.py
The script compares its result with screening/oss/stage1_excluded.csv and prints
whether the excluded set is reproduced.
"""
import csv, io, json, os, re, tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
AI_TERMS = ["ai", "anomaly detection model", "artificial intelligence", "autoencoder", "deep learning",
            "deep-learning", "generative ai", "gnn", "gpt", "graph neural", "isolation forest",
            "large language model", "llm", "llms", "lstm", "machine learning", "machine-learning", "ml",
            "neural network", "random forest", "supervised learning", "trained model", "unsupervised", "xgboost"]
PATTERNS = [re.compile(r"(?<![a-z0-9])" + re.escape(t) + r"(?![a-z0-9])") for t in AI_TERMS]

tar = tarfile.open(os.path.join(ROOT, "data", "gh_search_2026-10-25.tgz"))
repos = json.load(tar.extractfile("repos_merged.json"))
readmes = {m.name[len("readme/"):-len(".txt")]: m for m in tar.getmembers()
           if m.name.startswith("readme/") and m.name.endswith(".txt")}
docs = json.load(open(os.path.join(ROOT, "data", "docs_ai_hits.json"), encoding="utf-8"))

excluded = []
for r in repos:
    key = r["full_name"].replace("/", "__")
    readme = tar.extractfile(readmes[key]).read().decode("utf-8", "ignore") if key in readmes else ""
    text = " ".join([r.get("description") or "", " ".join(r.get("topics") or []), readme]).lower()
    in_repo_text = any(p.search(text) for p in PATTERNS)
    in_docs = docs.get(r["full_name"], {}).get("ai_lines_total", 0) > 0
    if not (in_repo_text or in_docs):
        excluded.append(r["full_name"])

with open(os.path.join(ROOT, "screening", "oss", "stage1_excluded.csv"), encoding="utf-8") as f:
    recorded = {row["full_name"] for row in csv.DictReader(f)}
print("repositories:", len(repos), "| excluded at stage 1:", len(excluded), "| passed:", len(repos) - len(excluded))
print("reproduces screening/oss/stage1_excluded.csv:", set(excluded) == recorded)

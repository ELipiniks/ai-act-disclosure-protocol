#!/bin/bash
full="$1"; d="clones/${full//\//__}"
[ -d "$d/.git" ] && exit 0
timeout 60 git clone -q --depth 1 --filter=blob:none --no-checkout "https://github.com/$full.git" "$d" 2>/dev/null || { echo "$full CLONEFAIL" >> clone_fail.txt; exit 0; }
cd "$d" && git sparse-checkout set --no-cone '*.md' '*.rst' '*.adoc' '*.txt' '*.MD' >/dev/null 2>&1 && timeout 90 git checkout -q >/dev/null 2>&1 || echo "$full CHECKOUTFAIL" >> ../../clone_fail.txt

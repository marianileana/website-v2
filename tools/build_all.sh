#!/usr/bin/env bash
# Regenerate every derived file, in dependency order.
#   bash tools/build_all.sh
# Needs: python3 with beautifulsoup4, reportlab, Pillow; DejaVu fonts; network for new DOIs (Crossref).
set -euo pipefail
cd "$(dirname "$0")/.."
python3 tools/build_bib.py      # publications.bib, data-key/id, tools/papers.json
python3 tools/sync_stats.py     # every number on the site, from stats.json + papers.json
python3 tools/build_bib.py      # again, so papers.json carries the synced citation counts
python3 tools/build_papers.py   # p/ and ro/p/ pages, preview images, abstracts.json
python3 tools/build_publist.py  # publications.pdf, lista-lucrari.pdf
python3 tools/build_cv.py       # cv.pdf
python3 tools/build_og.py       # og-image.png
python3 tools/build_feed.py     # feed.xml
python3 tools/build_plain.py    # plain-language summaries for the simple view
python3 tools/build_ro.py       # ro/index.html, hreflang, sitemap.xml
echo "build_all: done"

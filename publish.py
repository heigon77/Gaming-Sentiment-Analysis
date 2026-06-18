#!/usr/bin/env python3
"""Prepare a static `site/` folder to publish the dashboard online.

The analysis (Steam/Reddit scraping + ML) runs locally, since those APIs block
cloud servers. This step just packages the generated, self-contained dashboard
for static hosting (e.g. Cloudflare Pages).

    python main.py            # generate output/ locally
    python publish.py         # build site/  (index.html = the dashboard)

`site/` is committed to the repo. Cloudflare Pages (connected to this repo)
redeploys it on every push, so the workflow is:

    python main.py
    python publish.py
    git add site && git commit -m "Update dashboard" && git push

See DEPLOY.md for the one-time Cloudflare Pages setup.
"""

import shutil
from pathlib import Path

OUTPUT = Path("output")
SITE = Path("site")


def main() -> None:
    report = OUTPUT / "report.html"
    if not report.exists():
        raise SystemExit("output/report.html not found. Run `python main.py` first.")

    SITE.mkdir(exist_ok=True)
    shutil.copy(report, SITE / "index.html")

    # include the enriched dataset for download, if present
    csv = OUTPUT / "reviews_enriched.csv"
    if csv.exists():
        shutil.copy(csv, SITE / "reviews_enriched.csv")

    size = (SITE / "index.html").stat().st_size / 1e6
    print(f"site/ ready (index.html, {size:.1f} MB). Deploy it to Cloudflare Pages.")


if __name__ == "__main__":
    main()

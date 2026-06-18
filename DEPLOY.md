# Publishing the dashboard online (Cloudflare Pages)

The analysis runs **locally** (the Steam/Reddit APIs block cloud servers), then
the generated dashboard is published as a **static site**. Cloudflare Pages is
connected to this GitHub repo and redeploys on every push.

## How it works

```
python main.py     ->  output/report.html   (heavy raw output, git-ignored)
python publish.py  ->  site/index.html       (the dashboard, committed)
git push           ->  Cloudflare Pages serves site/  (auto-deploy)
```

`site/` is committed; `output/` is not.

## One-time setup (Cloudflare Pages)

1. Cloudflare dashboard → **Workers & Pages → Create → Pages → Connect to Git**.
2. Select the `Soulslike-Sentiment-Analyzer` repo.
3. Build settings:
   - **Framework preset:** `None`
   - **Build command:** *(leave empty)*
   - **Build output directory:** `site`
4. **Save and Deploy.** The dashboard goes live at `https://<project>.pages.dev`
   and updates on every `git push`.

There is no build step on Cloudflare: it just serves the pre-generated
`site/index.html`.

## Updating

```bash
python main.py            # refresh the data + analysis (locally)
python publish.py         # rebuild site/
git add site
git commit -m "Update dashboard"
git push                  # Cloudflare redeploys automatically
```

> Note: `site/index.html` is a ~9 MB self-contained file, re-committed on each
> update. For very frequent updates, consider Git LFS for `site/*.html` to keep
> the repo history lean.

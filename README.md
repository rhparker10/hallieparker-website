# hallieparker.com

Source for Hallie Parker's website.

- `dist/index.html` — the production, ready-to-host site (plain static HTML/CSS, all images embedded). This is the file that gets deployed — Cloudflare Pages should serve this folder directly with no build command.
- `Main.dc.html`, `build_onepage.py`, `site_common.py`, `canvas.json`, `assets/` — the editable source used to design/preview the site in Claude's design canvas.
- `export_static.py` — regenerates `dist/index.html` from `Main.dc.html` after any content change.

To update the live site: edit the source, run `python3 build_onepage.py` then `python3 export_static.py`, commit, and push. Cloudflare Pages auto-deploys on every push to `main`.

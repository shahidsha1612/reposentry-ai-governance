#!/usr/bin/env python3
"""Build a branded PDF from an AIMS Markdown document.

Usage: python build.py docs/AIMS-01-scope.md
Stops if document control is incomplete, or if a document marked
Approved still has [CONFIRM: ...] items in it.
"""
import html
import re
import subprocess
import sys
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).resolve().parent
REQUIRED = ["doc_id", "title", "subtitle", "version", "status", "classification",
            "owner", "approver", "issue_date", "next_review", "clauses"]
STATUSES = ["Draft", "In review", "Approved", "Superseded"]


def fail(message):
    sys.exit(f"BUILD STOPPED: {message}")


def main():
    if len(sys.argv) != 2:
        fail("give one Markdown file, for example docs/AIMS-01-scope.md")
    source = Path(sys.argv[1]).resolve()
    text = source.read_text(encoding="utf-8")
    parts = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not parts:
        fail("the document control block at the top is missing")
    meta, body = yaml.safe_load(parts[1]), parts[2]

    missing = [k for k in REQUIRED if not str(meta.get(k) or "").strip()]
    if missing:
        fail("document control is missing: " + ", ".join(missing))
    if meta["status"] not in STATUSES:
        fail("status must be one of: " + ", ".join(STATUSES))

    open_items = re.findall(r"\[CONFIRM: ([^\]]+)\]", text)
    if meta["status"] == "Approved" and open_items:
        fail(f"{len(open_items)} item(s) still to confirm:\n- " + "\n- ".join(open_items))

    m = {k: html.escape(str(v)) for k, v in meta.items()}
    content = markdown.markdown(body, extensions=["tables", "sane_lists"])

    def css(value):
        return str(value).replace("\\", "").replace('"', "'").replace("<", "")

    running = f"""@page {{
@top-left {{ content: "{css(meta['doc_id'])}  |  {css(meta['title'])}"; }}
@top-right {{ content: "{css(meta['classification'])}"; }}
@bottom-left {{ content: "Version {css(meta['version'])}  |  {css(meta['status'])}"; }} }}"""

    page = f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8">
<title>{m['doc_id']} {m['title']}</title><meta name="author" content="{m['owner']}">
<link rel="stylesheet" href="{(ROOT / 'brand/style.css').as_uri()}"><style>{running}</style></head><body>
<section class="cover">
<div class="brand">RepoSentry / AI Management System</div>
<div class="docid">{m['doc_id']}</div><h1>{m['title']}</h1><div class="subtitle">{m['subtitle']}</div>
<div class="meta">
<div><span class="label">Version</span>{m['version']}</div>
<div><span class="label">Status</span>{m['status']}</div>
<div><span class="label">Classification</span>{m['classification']}</div>
<div><span class="label">Owner</span>{m['owner']}</div>
<div><span class="label">Issue date</span>{m['issue_date']}</div>
<div><span class="label">Next review</span>{m['next_review']}</div>
<div><span class="label">ISO/IEC 42001</span>{m['clauses']}</div>
</div></section>{content}</body></html>"""
    page = re.sub(r"\[CONFIRM: ([^\]]+)\]", r'<span class="confirm">To confirm: \1</span>', page)

    out = ROOT / "out"
    out.mkdir(exist_ok=True)
    html_file, pdf_file = out / f"{source.stem}.html", out / f"{source.stem}.pdf"
    html_file.write_text(page, encoding="utf-8")
    subprocess.run(["weasyprint", str(html_file), str(pdf_file)], check=True)
    print(f"Built {pdf_file.relative_to(ROOT)} with {len(open_items)} item(s) still to confirm.")


if __name__ == "__main__":
    main()

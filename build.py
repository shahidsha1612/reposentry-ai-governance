#!/usr/bin/env python3
"""Build a branded PDF from an AIMS document.

Usage: python build.py local/docx/AIMS-01-scope.docx   (Word master, kept offline)
       python build.py docs/AIMS-01-scope.md           (Markdown, older drafts)

A Word file must start with the "Document control" table (Field | Value).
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
LABELS = {"document id": "doc_id", "title": "title", "subtitle": "subtitle", "version": "version",
          "status": "status", "classification": "classification", "owner": "owner",
          "approver": "approver", "reviewer": "reviewer", "issue date": "issue_date",
          "next review": "next_review", "iso/iec 42001 clauses": "clauses"}
REQUIRED = ["doc_id", "title", "subtitle", "version", "status", "classification",
            "owner", "approver", "issue_date", "next_review", "clauses"]
STATUSES = ["Draft", "In review", "Approved", "Superseded"]


def fail(message):
    sys.exit(f"BUILD STOPPED: {message}")


def load_markdown(source):
    text = source.read_text(encoding="utf-8")
    parts = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not parts:
        fail("the document control block at the top is missing")
    meta = yaml.safe_load(parts[1])
    return meta, markdown.markdown(parts[2], extensions=["tables", "sane_lists"]), text


def load_docx(source):
    """Read a Word master: the Document control table, then headings, text, lists and tables."""
    from docx import Document
    from docx.table import Table
    from docx.text.paragraph import Paragraph

    doc = Document(source)

    def inline(par):
        out = ""
        for run in par.runs:
            t = html.escape(run.text)
            out += f"<strong>{t}</strong>" if run.bold and t.strip() else t
        return out.replace("</strong><strong>", "")

    meta, parts, in_list, plain = None, [], False, []
    for el in doc.element.body.iterchildren():
        tag = el.tag.rsplit("}", 1)[-1]
        if tag == "tbl":
            rows = [[c.text.strip() for c in r.cells] for r in Table(el, doc).rows]
            plain += [c for r in rows for c in r]
            if meta is None:
                if not rows or [c.lower() for c in rows[0][:2]] != ["field", "value"]:
                    fail("the Word file must start with the Document control table (Field | Value)")
                meta = {LABELS[r[0].lower()]: r[1] for r in rows[1:] if r[0].lower() in LABELS}
                continue
            if in_list:
                parts.append("</ul>"); in_list = False
            head = "".join(f"<th>{html.escape(c)}</th>" for c in rows[0])
            body = "".join("<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
            parts.append(f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>")
            continue
        if tag != "p" or meta is None:
            continue  # everything above the control table is instructions
        par = Paragraph(el, doc)
        text, style = inline(par), (par.style.name if par.style is not None else "")
        plain.append(par.text)
        if not par.text.strip():
            continue
        is_item = el.find(".//{*}numPr") is not None or style.startswith("List")
        if in_list and not is_item:
            parts.append("</ul>"); in_list = False
        if style == "Heading 1":
            parts.append(f"<h2>{text}</h2>")
        elif style == "Heading 2":
            parts.append(f"<h3>{text}</h3>")
        elif style in ("Scope Quote", "Quote", "Intense Quote"):
            parts.append(f"<blockquote><p>{text}</p></blockquote>")
        elif is_item:
            if not in_list:
                parts.append("<ul>"); in_list = True
            parts.append(f"<li>{text}</li>")
        else:
            parts.append(f"<p>{text}</p>")
    if in_list:
        parts.append("</ul>")
    if meta is None:
        fail("the Document control table is missing")
    return meta, "\n".join(parts), "\n".join(plain)


def main():
    if len(sys.argv) != 2:
        fail("give one file, for example local/docx/AIMS-01-scope.docx")
    source = Path(sys.argv[1]).resolve()
    meta, content, text = load_docx(source) if source.suffix == ".docx" else load_markdown(source)

    missing = [k for k in REQUIRED if not str(meta.get(k) or "").strip()]
    if missing:
        fail("document control is missing: " + ", ".join(missing))
    if meta["status"] not in STATUSES:
        fail("status must be one of: " + ", ".join(STATUSES))

    open_items = re.findall(r"\[CONFIRM: ([^\]]+)\]", text)
    if meta["status"] == "Approved" and open_items:
        fail(f"{len(open_items)} item(s) still to confirm:\n- " + "\n- ".join(open_items))

    m = {k: html.escape(str(v)) for k, v in meta.items()}

    # Contents page: give every h2 and h3 an id, then list them with page numbers.
    toc = []

    def anchor(match):
        level, text = match[1], match[2]
        ident = f"s{len(toc) + 1}"
        toc.append((level, ident, text))
        return f'<h{level} id="{ident}">{text}</h{level}>'

    content = re.sub(r"<h([23])>(.*?)</h\1>", anchor, content)
    toc_items = "".join(f'<li class="toc-h{lv}"><a href="#{i}">{t}</a></li>' for lv, i, t in toc)
    contents = f'<section class="toc"><div class="toc-title">Contents</div><ul>{toc_items}</ul></section>'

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
{f'<div><span class="label">Reviewer</span>{m["reviewer"]}</div>' if meta.get("reviewer") else ""}
<div><span class="label">Issue date</span>{m['issue_date']}</div>
<div><span class="label">Next review</span>{m['next_review']}</div>
<div><span class="label">ISO/IEC 42001</span>{m['clauses']}</div>
</div></section>{contents}{content}</body></html>"""
    page = re.sub(r"\[CONFIRM: ([^\]]+)\]", r'<span class="confirm">To confirm: \1</span>', page)

    out = ROOT / "out"
    out.mkdir(exist_ok=True)
    html_file, pdf_file = out / f"{source.stem}.html", out / f"{source.stem}.pdf"
    html_file.write_text(page, encoding="utf-8")
    subprocess.run(["weasyprint", str(html_file), str(pdf_file)], check=True)
    print(f"Built {pdf_file.relative_to(ROOT)} with {len(open_items)} item(s) still to confirm.")

    # Keep a copy in the private folder, named like the Word master (AIMS_4.1_Name.pdf).
    private = ROOT / "local" / "pdf"
    if private.parent.is_dir():
        private.mkdir(exist_ok=True)
        copy = private / f"{source.stem}.pdf"
        copy.write_bytes(pdf_file.read_bytes())
        print(f"Copied to {copy.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

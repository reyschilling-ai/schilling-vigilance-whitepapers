#!/usr/bin/env python3
"""Write clean document metadata (Title, Author, Subject, Keywords) into
every PDF under en/ and de/, based on metadata/papers.json.

Only the document information dictionary is changed; page content and
layout stay untouched. Requires: pip install pypdf

Usage:  python scripts/set_pdf_metadata.py
"""
import json
import re
from pathlib import Path

from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parent.parent
PAPERS = json.loads((ROOT / "metadata" / "papers.json").read_text(encoding="utf-8"))


def short_abstract(text, limit=300):
    sentences = re.split(r"(?<=[.!?])\s+", text)
    out = ""
    for s in sentences:
        if len(out) + len(s) > limit and out:
            break
        out = f"{out} {s}".strip()
    return out


def main():
    for p in PAPERS:
        for lang in ("en", "de"):
            d = p[lang]
            f = ROOT / lang / f"{d['date'][:7]}_{p['slug']}_{lang}.pdf"
            if not f.exists():
                print(f"missing: {f.relative_to(ROOT)}")
                continue
            writer = PdfWriter(clone_from=PdfReader(f))
            writer.add_metadata({
                "/Title": f"{d['title']}: {d['subtitle']}",
                "/Author": "Reinhold J. Schilling",
                "/Subject": short_abstract(d["abstract"]),
                "/Keywords": "; ".join(d["keywords"] + ["Schilling Vigilance", f"White Paper {p['no']}"]),
            })
            tmp = f.with_suffix(".tmp")
            with open(tmp, "wb") as fh:
                writer.write(fh)
            tmp.replace(f)
            print(f"ok: {f.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

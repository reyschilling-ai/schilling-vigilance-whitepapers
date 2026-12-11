#!/usr/bin/env python3
"""Replace Zenodo DOI placeholders with the real DOIs.

Reads dois.json from the repository root. Each key is a PDF name without
extension (e.g. "2026-09_wp01-multi-mah-pharmacovigilance_en"), each value is
the DOI ("10.5281/zenodo.1234567"), a doi.org link or just the Zenodo record
number ("1234567"). Empty values are skipped.

The placeholder 10.5281/zenodo.PENDING_ID_<key> is replaced in README.md,
CITATION.cff and ZENODO_UPLOAD_GUIDE.md (badges, links, APA citations and
identifiers alike).

Usage (from the repository root):
    python scripts/update_dois.py           # replace placeholders
    python scripts/update_dois.py --check   # report only, change nothing
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGETS = ["README.md", "CITATION.cff", "ZENODO_UPLOAD_GUIDE.md"]
PLACEHOLDER = re.compile(r"10\.5281/zenodo\.PENDING_ID_([A-Za-z0-9._-]+?_(?:en|de))\b")
DOI_RE = re.compile(r"^10\.\d{4,9}/\S+$")


def normalise(value):
    v = str(value).strip()
    if not v:
        return None
    v = re.sub(r"^https?://(dx\.)?doi\.org/", "", v)
    v = re.sub(r"^doi:\s*", "", v, flags=re.I)
    if v.isdigit():
        v = f"10.5281/zenodo.{v}"
    if not DOI_RE.match(v):
        raise ValueError(f"not a valid DOI: {value!r}")
    return v


def main():
    check_only = "--check" in sys.argv
    mapping_file = ROOT / "dois.json"
    if not mapping_file.exists():
        sys.exit("dois.json not found in the repository root.")
    raw = json.loads(mapping_file.read_text(encoding="utf-8"))

    dois, errors = {}, []
    for k, v in raw.items():
        try:
            d = normalise(v)
        except ValueError as e:
            errors.append(f"{k}: {e}")
            continue
        if d:
            dois[k] = d
    if errors:
        sys.exit("Fix dois.json first:\n  " + "\n  ".join(errors))

    total_replaced, still_open = 0, set()
    for name in TARGETS:
        f = ROOT / name
        if not f.exists():
            continue
        text = f.read_text(encoding="utf-8")
        count = 0

        def repl(m):
            nonlocal count
            k = m.group(1)
            if k in dois:
                count += 1
                return dois[k]
            still_open.add(k)
            return m.group(0)

        new = PLACEHOLDER.sub(repl, text)
        total_replaced += count
        if count and not check_only:
            f.write_text(new, encoding="utf-8")
        print(f"{name}: {count} placeholder(s) {'would be ' if check_only else ''}replaced")

    print(f"\nDOIs in dois.json: {len(dois)} of {len(raw)} filled")
    if still_open:
        print(f"Still pending ({len(still_open)}):")
        for k in sorted(still_open):
            print(f"  - {k}")
    else:
        print("No open PENDING_ID placeholders.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

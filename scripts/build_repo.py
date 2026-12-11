#!/usr/bin/env python3
"""Generate README.md, ZENODO_UPLOAD_GUIDE.md, CITATION.cff and dois.json
from metadata/papers.json.

Run this only when you add or change a white paper in metadata/papers.json.
It writes fresh PENDING_ID placeholders; afterwards run
    python scripts/update_dois.py
to put the real Zenodo DOIs from dois.json back in.

Usage:  python scripts/build_repo.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPERS = json.loads((ROOT / "metadata" / "papers.json").read_text(encoding="utf-8"))

AUTHOR = "Reinhold J. Schilling"
FAMILY, GIVEN = "Schilling", "Reinhold J."
ORCID_ID = "0009-0007-7827-3286"
ORCID = f"https://orcid.org/{ORCID_ID}"
AFFIL = "Schilling Vigilance"
WEBSITE = "https://schilling-vigilance.com"
WP_PAGE = "https://schilling-vigilance.com/publications/white-papers"
REPO_URL = "https://github.com/reyschilling-ai/schilling-vigilance-whitepapers"
ORCID_BADGE = f"[![ORCID](https://img.shields.io/badge/ORCID-{ORCID_ID.replace('-', '--')}-A6CE39?logo=orcid&logoColor=white)]({ORCID})"

LANG_NAME = {"en": "English", "de": "German"}
LANG_LABEL = {"en": {"de": "German"}, "de": {"en": "Englisch"}}
ISO3 = {"en": "eng", "de": "deu"}
MONTHS = {
    "en": ["January", "February", "March", "April", "May", "June", "July",
           "August", "September", "October", "November", "December"],
    "de": ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli",
           "August", "September", "Oktober", "November", "Dezember"],
}


def other(lang):
    return "de" if lang == "en" else "en"


def key(p, lang):
    return f"{p[lang]['date'][:7]}_{p['slug']}_{lang}"


def path(p, lang):
    return f"{lang}/{key(p, lang)}.pdf"


def doi(p, lang):
    return f"10.5281/zenodo.PENDING_ID_{key(p, lang)}"


def badge(p, lang):
    d = doi(p, lang)
    return f"[![DOI](https://zenodo.org/badge/DOI/{d}.svg)](https://doi.org/{d})"


def full_title(p, lang):
    return f"{p[lang]['title']}: {p[lang]['subtitle']}"


def nice_date(date, lang):
    parts = date.split("-")
    month = MONTHS[lang][int(parts[1]) - 1]
    if len(parts) == 3:
        day = int(parts[2])
        return f"{day} {month} {parts[0]}" if lang == "en" else f"{day}. {month} {parts[0]}"
    return f"{month} {parts[0]}"


def series(p, lang):
    nr = "No." if lang == "en" else "Nr."
    v = p["version"]
    if v[0].isdigit():  # a date, not a version label
        return f"Schilling Vigilance White Paper {nr} {p['no']}"
    return f"Schilling Vigilance White Paper {nr} {p['no']}, {v}"


def apa(p, lang):
    return (f"Schilling, R. J. ({p[lang]['date'][:4]}). *{full_title(p, lang)}* "
            f"({series(p, lang)}). Schilling Vigilance. https://doi.org/{doi(p, lang)}")


def anchor(p, lang):
    return f"wp{p['no']:02d}-{lang}"


# ---------------------------------------------------------------- README
T = {
    "en": dict(
        heading="Schilling Vigilance White Paper Series",
        intro=("Open-access white papers on pharmacovigilance, PSMF governance, vendor oversight, "
               "inspection readiness and the responsible use of artificial intelligence (AI) in "
               "GxP-regulated pharmacovigilance. Every paper is available in English and German. "
               "Each language version is archived on Zenodo with its own DOI."),
        author_h="About the author",
        author=("**Reinhold J. Schilling** is Head of Global Pharmacovigilance and EU Qualified Person "
                "for Pharmacovigilance (EU QPPV), an independent auditor and consultant in "
                "pharmacovigilance governance, and a lecturer in pharmacovigilance. I write this series "
                "independently and publish it under the brand **Schilling Vigilance**."),
        links=f"Website: [{WEBSITE.split('//')[1]}]({WEBSITE}) · ORCID: [{ORCID_ID}]({ORCID}) · All papers online: [{WP_PAGE.split('//')[1]}]({WP_PAGE})",
        table_h="Master overview",
        cols="| No. | Title | Language | Date | Zenodo DOI | Original page |",
        entries_h="Abstracts and citations (English editions)",
        kw="Keywords", cite="How to cite", partner="German edition",
        pdf="PDF", lic_h="License",
        lic=("All white papers in this repository are licensed under "
             "[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). "
             "You may share and adapt them for any purpose, provided you give appropriate credit."),
        disclaimer=("The papers reflect my professional perspective at the stated regulatory cut-off date. "
                    "They are general information, not legal or regulatory advice for a specific case."),
        orig="schilling-vigilance.com",
        switch="[Deutsche Version weiter unten](#deutsch)",
    ),
    "de": dict(
        heading="Schilling Vigilance White Paper Series (Deutsch)",
        intro=("Frei zugängliche Whitepaper zu Pharmakovigilanz, PSMF-Governance, Dienstleistersteuerung, "
               "Inspektionsbereitschaft und dem verantwortungsvollen Einsatz künstlicher Intelligenz (KI) "
               "in der GxP-regulierten Pharmakovigilanz. Jedes Whitepaper liegt auf Englisch und Deutsch vor. "
               "Jede Sprachfassung wird auf Zenodo mit eigener DOI archiviert."),
        author_h="Über den Autor",
        author=("**Reinhold J. Schilling** ist Head of Global Pharmacovigilance und EU-QPPV "
                "(Qualified Person for Pharmacovigilance), unabhängiger Auditor und Berater für "
                "Pharmakovigilanz-Governance sowie Dozent für Pharmakovigilanz. Ich verfasse diese Reihe "
                "unabhängig und veröffentliche sie unter der Marke **Schilling Vigilance**."),
        links=f"Website: [{WEBSITE.split('//')[1]}]({WEBSITE}) · ORCID: [{ORCID_ID}]({ORCID}) · Alle Whitepaper online: [{WP_PAGE.split('//')[1]}]({WP_PAGE})",
        table_h="Übersicht",
        cols="| Nr. | Titel | Sprache | Datum | Zenodo-DOI | Originalseite |",
        entries_h="Kurzfassungen und Zitierhinweise (deutsche Fassungen)",
        kw="Schlagwörter", cite="Zitiervorschlag", partner="Englische Originalfassung",
        pdf="PDF", lic_h="Lizenz",
        lic=("Alle Whitepaper in diesem Repository stehen unter der Lizenz "
             "[Creative Commons Namensnennung 4.0 International (CC BY 4.0)](LICENSE). "
             "Sie dürfen für jeden Zweck geteilt und bearbeitet werden, sofern der Urheber angemessen genannt wird."),
        disclaimer=("Die Whitepaper geben meine fachliche Einschätzung zum jeweils genannten regulatorischen Stichtag wieder. "
                    "Sie sind allgemeine Information und keine Rechts- oder Regulierungsberatung im Einzelfall. "
                    "Die deutschen Fassungen sind Übersetzungen; bei Abweichungen ist die englische Fassung maßgeblich."),
        orig="schilling-vigilance.com",
        switch="[English version above](#schilling-vigilance-white-paper-series)",
    ),
}


def readme_section(lang):
    t = T[lang]
    o = other(lang)
    out = [f"# {t['heading']}" if lang == "en" else f'<a id="deutsch"></a>\n\n# {t["heading"]}', ""]
    if lang == "en":
        out += [f"{ORCID_BADGE} [![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Website](https://img.shields.io/badge/Website-schilling--vigilance.com-0A66C2)]({WEBSITE})", ""]
    out += [t["intro"], "", t["switch"], "", f"## {t['author_h']}", "", t["author"], "", t["links"], "",
            f"## {t['table_h']}", "", t["cols"], "|---:|---|---|---|---|---|"]
    for p in PAPERS:
        title = (f"[{p[lang]['title']}]({path(p, lang)})<br>"
                 f"<sub>{LANG_LABEL[lang][o]}: [{p[o]['title']}]({path(p, o)})</sub>")
        langs = "EN / DE"
        dois = f"{lang.upper()}: {badge(p, lang)}<br>{o.upper()}: {badge(p, o)}"
        out.append(f"| {p['no']} | {title} | {langs} | {p[lang]['date']} | {dois} | [{t['orig']}]({WP_PAGE}) |")
    out += ["", f"## {t['entries_h']}", ""]
    for p in PAPERS:
        d = p[lang]
        out += [f'<a id="{anchor(p, lang)}"></a>', "",
                f"### {p['no']}. {d['title']}", "", f"*{d['subtitle']}*", "",
                f"{series(p, lang)} · {nice_date(d['date'], lang)} · "
                f"{t['pdf']}: [`{path(p, lang)}`]({path(p, lang)}) · "
                f"{t['partner']}: [{p[o]['title']}](#{anchor(p, o)}) · {badge(p, lang)}", "",
                d["abstract"], "",
                f"**{t['kw']}:** " + " · ".join(d["keywords"]), "",
                f"**{t['cite']} (APA 7):**", "", "```text",
                apa(p, lang).replace("*", ""),
                f"ORCID: {ORCID}", "```", ""]
    out += [f"## {t['lic_h']}", "", t["lic"], "", t["disclaimer"], ""]
    return "\n".join(out)


def build_readme():
    excluded_note = ("<!-- White Paper No. 11 is intentionally not part of this repository "
                     "(reserved for a conference, not published). -->")
    body = readme_section("en") + "\n---\n\n" + readme_section("de") + "\n" + excluded_note + "\n"
    (ROOT / "README.md").write_text(body, encoding="utf-8")


# ---------------------------------------------------------- Zenodo guide
def zenodo_description(p, lang):
    o = other(lang)
    if lang == "en":
        src = (f"Originally published by {AFFIL} at {WP_PAGE} ({series(p, lang)}). "
               f"German edition: \"{full_title(p, o)}\", https://doi.org/{doi(p, o)}")
    else:
        src = (f"Erstveröffentlichung durch {AFFIL} unter {WP_PAGE} ({series(p, lang)}). "
               f"Deutsche Fassung der englischen Originalausgabe \"{full_title(p, o)}\", "
               f"https://doi.org/{doi(p, o)}; bei Abweichungen ist die englische Fassung maßgeblich.")
    return f"{p[lang]['abstract']}\n\n{src}"


def build_guide():
    o_lines = [
        "# Zenodo Upload Guide",
        "",
        "Every PDF in this repository gets its **own Zenodo record and its own DOI**: 19 white papers × 2 languages = "
        f"{len(PAPERS) * 2} uploads. Each block below holds the exact values for the Zenodo upload form "
        "(https://zenodo.org/uploads/new). Copy field by field.",
        "",
        "## Workflow",
        "",
        "1. Sign in to Zenodo with ORCID (or link ORCID in your Zenodo profile) so the records are attached to your ORCID iD.",
        "2. Upload the English and the German edition of one paper one after the other. In each form, click "
        "**Get a DOI now!** (\"Reserve DOI\") before publishing and note the reserved DOI.",
        "3. Enter the reserved DOIs in `dois.json` (see below). If you already know both DOIs of a pair, replace the "
        "`PENDING_ID` placeholder in the partner reference of the description field before you publish.",
        "4. Under **Related works**, link the two language editions to each other: in the German record add the "
        "English DOI with relation *Is variant form of*; in the English record add the German DOI with relation "
        "*Is original form of*. Resource type of the related work: *Publication / Working paper*.",
        "5. Optional: add both records to a Zenodo community, e.g. one called *Schilling Vigilance White Paper Series*.",
        "6. Publish. A published DOI cannot be deleted, only versioned, so check title, author and PDF before you click **Publish**.",
        "",
        "## After the uploads: insert the DOIs automatically",
        "",
        "`dois.json` in the repository root lists one key per PDF. Paste the DOI (e.g. `10.5281/zenodo.1234567`), the "
        "full `https://doi.org/...` link or only the record number (`1234567`) as the value:",
        "",
        "```json",
        "{",
        f'  "{key(PAPERS[0], "en")}": "10.5281/zenodo.1234567",',
        f'  "{key(PAPERS[0], "de")}": "1234568"',
        "}",
        "```",
        "",
        "Then run from the repository root:",
        "",
        "```bash",
        "python scripts/update_dois.py            # replaces all PENDING_ID placeholders that have a DOI",
        "python scripts/update_dois.py --check    # only lists which placeholders are still open",
        "git add README.md CITATION.cff ZENODO_UPLOAD_GUIDE.md dois.json",
        'git commit -m "docs: add Zenodo DOIs"',
        "git push",
        "```",
        "",
        "Keys with an empty value are skipped, so you can run the script after every batch of uploads.",
        "The script only needs Python 3.8 or newer, no extra packages.",
        "",
        "## Fields that are the same for every upload",
        "",
        "| Zenodo field | Value |",
        "|---|---|",
        "| Resource type | Publication → Working paper |",
        f"| Creators | Family name: `{FAMILY}` · Given names: `{GIVEN}` · ORCID: `{ORCID_ID}` · Affiliation: `{AFFIL}` · Role: (leave empty / author) |",
        "| License | Creative Commons Attribution 4.0 International (CC-BY-4.0) |",
        "| Access | Open |",
        f"| Publisher | `{AFFIL}` (optional field; otherwise Zenodo) |",
        "",
        "---",
        "",
    ]
    for p in PAPERS:
        o_lines += [f"## White Paper {p['no']}: {p['en']['title']}", ""]
        for lang in ("en", "de"):
            d = p[lang]
            o_lines += [
                f"### {LANG_NAME[lang]} edition · `{path(p, lang)}`",
                "",
                "```text",
                "Resource type:     Publication > Working paper",
                f"Title:             {full_title(p, lang)}",
                f"Publication date:  {d['date'] if len(d['date']) == 10 else d['date'] + '-01'}",
                f"Creators:          Family name: {FAMILY} | Given names: {GIVEN} | ORCID: {ORCID_ID} | Affiliation: {AFFIL}",
                f"Language:          {ISO3[lang]}",
                f"Version:           {p['version']}",
                f"Keywords:          {'; '.join(d['keywords'])}",
                "License:           Creative Commons Attribution 4.0 International",
                "```",
                "",
                "Description:",
                "",
                "```text",
                zenodo_description(p, lang),
                "```",
                "",
                f"Related work: `https://doi.org/{doi(p, other(lang))}` · relation: "
                f"*{'Is original form of' if lang == 'en' else 'Is variant form of'}*",
                "",
            ]
        o_lines += ["---", ""]
    (ROOT / "ZENODO_UPLOAD_GUIDE.md").write_text("\n".join(o_lines), encoding="utf-8")


# ------------------------------------------------------------ CITATION
def yq(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def build_cff():
    kws = ["pharmacovigilance", "drug safety", "PSMF", "QPPV", "GVP", "artificial intelligence",
           "GxP", "inspection readiness", "vendor oversight", "white paper"]
    L = [
        "cff-version: 1.2.0",
        'message: "If you use these white papers, please cite the individual paper with its Zenodo DOI (see README.md) or cite this collection as below."',
        'title: "Schilling Vigilance White Paper Series: Pharmacovigilance, PSMF Governance and AI in GxP (English and German editions)"',
        "type: dataset",
        "authors:",
        f"  - family-names: {yq(FAMILY)}",
        f"    given-names: {yq(GIVEN)}",
        f"    orcid: {yq(ORCID)}",
        f"    affiliation: {yq(AFFIL)}",
        f"    website: {yq(WEBSITE)}",
        f"repository-code: {yq(REPO_URL)}",
        f"url: {yq(WP_PAGE)}",
        "license: CC-BY-4.0",
        'date-released: "2026-12-11"',
        'version: "2026.12"',
        "abstract: " + yq("Bilingual (English/German) collection of the Schilling Vigilance White Paper Series by "
                          "Reinhold J. Schilling on pharmacovigilance governance, PSMF, vendor and partner oversight, "
                          "inspection readiness and the validated, human-overseen use of artificial intelligence in "
                          "EU pharmacovigilance. Each language edition is archived on Zenodo with its own DOI."),
        "keywords:",
    ] + [f"  - {yq(k)}" for k in kws] + ["identifiers:"]
    for p in PAPERS:
        for lang in ("en", "de"):
            desc = f"White Paper No. {p['no']} ({lang.upper()}): {p[lang]['title']}"
            L += ["  - type: doi",
                  f"    value: {yq(doi(p, lang))}",
                  f"    description: {yq(desc)}"]
    (ROOT / "CITATION.cff").write_text("\n".join(L) + "\n", encoding="utf-8")


def build_dois_json():
    f = ROOT / "dois.json"
    current = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    out = {}
    for p in PAPERS:
        for lang in ("en", "de"):
            k = key(p, lang)
            out[k] = current.get(k, "")
    f.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_readme()
    build_guide()
    build_cff()
    build_dois_json()
    print(f"Built README.md, ZENODO_UPLOAD_GUIDE.md, CITATION.cff, dois.json for {len(PAPERS)} papers.")

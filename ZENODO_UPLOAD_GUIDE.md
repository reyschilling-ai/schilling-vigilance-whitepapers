# Zenodo Upload Guide

Every PDF in this repository gets its **own Zenodo record and its own DOI**: 19 white papers × 2 languages = 104 uploads. Each block below holds the exact values for the Zenodo upload form (https://zenodo.org/uploads/new). Copy field by field.

## Workflow

1. Sign in to Zenodo with ORCID (or link ORCID in your Zenodo profile) so the records are attached to your ORCID iD.
2. Upload the English and the German edition of one paper one after the other. In each form, click **Get a DOI now!** ("Reserve DOI") before publishing and note the reserved DOI.
3. Enter the reserved DOIs in `dois.json` (see below). If you already know both DOIs of a pair, replace the `PENDING_ID` placeholder in the partner reference of the description field before you publish.
4. Under **Related works**, link the two language editions to each other: in the German record add the English DOI with relation *Is variant form of*; in the English record add the German DOI with relation *Is original form of*. Resource type of the related work: *Publication / Working paper*.
5. Optional: add both records to a Zenodo community, e.g. one called *Schilling Vigilance White Paper Series*.
6. Publish. A published DOI cannot be deleted, only versioned, so check title, author and PDF before you click **Publish**.

## After the uploads: insert the DOIs automatically

`dois.json` in the repository root lists one key per PDF. Paste the DOI (e.g. `10.5281/zenodo.1234567`), the full `https://doi.org/...` link or only the record number (`1234567`) as the value:

```json
{
  "2026-09_wp01-multi-mah-pharmacovigilance_en": "10.5281/zenodo.1234567",
  "2026-09_wp01-multi-mah-pharmacovigilance_de": "1234568"
}
```

Then run from the repository root:

```bash
python scripts/update_dois.py            # replaces all PENDING_ID placeholders that have a DOI
python scripts/update_dois.py --check    # only lists which placeholders are still open
git add README.md CITATION.cff ZENODO_UPLOAD_GUIDE.md dois.json
git commit -m "docs: add Zenodo DOIs"
git push
```

Keys with an empty value are skipped, so you can run the script after every batch of uploads.
The script only needs Python 3.8 or newer, no extra packages.

## Fields that are the same for every upload

| Zenodo field | Value |
|---|---|
| Resource type | Publication → Working paper |
| Creators | Family name: `Schilling` · Given names: `Reinhold J.` · ORCID: `0009-0007-7827-3286` · Affiliation: `Schilling Vigilance` · Role: (leave empty / author) |
| License | Creative Commons Attribution 4.0 International (CC-BY-4.0) |
| Access | Open |
| Publisher | `Schilling Vigilance` (optional field; otherwise Zenodo) |

---

## White Paper 1: Pharmacovigilance Across Multiple Marketing Authorisation Holders

### English edition · `en/2026-09_wp01-multi-mah-pharmacovigilance_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pharmacovigilance Across Multiple Marketing Authorisation Holders: Five governance decisions that determine inspection readiness in the EU/EEA, the United Kingdom and Switzerland
Publication date:  2026-09-01
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Rev. 0
Keywords:          pharmacovigilance; marketing authorisation holder; QPPV; PSMF; inspection readiness; Day 0; United Kingdom; Switzerland
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
One medicinal product may have several marketing authorisation holders (MAHs), a shared safety database and several regulatory reporting routes across the EU/EEA, the United Kingdom and Switzerland. Each entity boundary has to be mapped, governed and evidenced, because an affiliate or contractor may receive a case before the central safety team does while the reporting clock and the MAH's accountability are already running. This white paper examines five governance decisions: the topology of the pharmacovigilance system, the authority and access of named persons such as the QPPV, Day 0 across organisational hand-offs, territorial reporting rules, and documented MAH oversight. The scope is post-marketing spontaneous individual case safety reports for human medicines. The paper closes with a twelve-question inspection-readiness check that MAHs, QPPVs and auditors can apply directly to their own multi-market set-up.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 1, Rev. 0). German edition: "Pharmakovigilanz über mehrere Zulassungsinhaber hinweg: Fünf Governance-Entscheidungen, die über die Inspektionsbereitschaft in EU/EWR, Vereinigtem Königreich und Schweiz entscheiden", https://doi.org/10.5281/zenodo.25089651
```

Related work: `https://doi.org/10.5281/zenodo.25089651` · relation: *Is original form of*

### German edition · `de/2026-09_wp01-multi-mah-pharmacovigilance_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pharmakovigilanz über mehrere Zulassungsinhaber hinweg: Fünf Governance-Entscheidungen, die über die Inspektionsbereitschaft in EU/EWR, Vereinigtem Königreich und Schweiz entscheiden
Publication date:  2026-09-01
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Rev. 0
Keywords:          Pharmakovigilanz; Zulassungsinhaber; QPPV; PSMF; Inspektionsbereitschaft; Day 0; Vereinigtes Königreich; Schweiz
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Ein Arzneimittel kann mehrere Zulassungsinhaber, eine gemeinsame Sicherheitsdatenbank und mehrere regulatorische Meldewege in EU/EWR, Vereinigtem Königreich und Schweiz haben. Jede Grenze zwischen den Gesellschaften muss abgebildet, gesteuert und nachgewiesen werden, denn eine Tochtergesellschaft oder ein Dienstleister erhält einen Fall oft früher als das zentrale Safety-Team, während Meldefrist und Verantwortung des Zulassungsinhabers bereits laufen. Dieses Whitepaper untersucht fünf Governance-Entscheidungen: die Topologie des Pharmakovigilanz-Systems, Befugnisse und Zugriffsrechte benannter Personen wie der QPPV, Day 0 über organisatorische Übergaben hinweg, territoriale Melderegeln und die dokumentierte Aufsicht durch den Zulassungsinhaber. Betrachtet werden Spontanberichte (ICSRs) zu Humanarzneimitteln nach der Zulassung. Den Abschluss bildet ein Inspektionsbereitschafts-Check mit zwölf Fragen, den Zulassungsinhaber, QPPVs und Auditoren direkt auf ihre eigene Mehrländer-Struktur anwenden können.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 1, Rev. 0). Deutsche Fassung der englischen Originalausgabe "Pharmacovigilance Across Multiple Marketing Authorisation Holders: Five governance decisions that determine inspection readiness in the EU/EEA, the United Kingdom and Switzerland", https://doi.org/10.5281/zenodo.25089645; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089645` · relation: *Is variant form of*

---

## White Paper 2: The AI-Enabled PSMF

### English edition · `en/2026-09_wp02-ai-enabled-psmf_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             The AI-Enabled PSMF: From Periodic Document Maintenance to a Controlled Digital Representation of the Pharmacovigilance System
Publication date:  2026-09-01
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Rev. 0
Keywords:          PSMF; pharmacovigilance system master file; artificial intelligence; QPPV; data governance; inspection readiness; GVP Module II
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
The pharmacovigilance system master file (PSMF) must describe the pharmacovigilance system as it actually operates, yet it is usually maintained by periodic manual consolidation that lags behind organisational reality. This white paper argues that the PSMF should remain a controlled regulatory document while its maintenance moves to governed, effective-dated and evidence-linked system data. It introduces the PSMF Consistency Triangle, the PSMF Truth Chain and the Source-to-Statement Rule, defines PSMF information objects, temporal truth for historical reconstruction and a country PV profile, and sets clear boundaries for what AI may and may not do in PSMF maintenance. The paper closes with an operating model and a bounded pilot that marketing authorisation holders can use as a starting point. Scope: EU human-medicines pharmacovigilance, regulatory position as of 23 September 2026.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 2, Rev. 0). German edition: "Die KI-gestützte PSMF: Von der periodischen Dokumentpflege zur kontrollierten digitalen Abbildung des Pharmakovigilanz-Systems", https://doi.org/10.5281/zenodo.25089657
```

Related work: `https://doi.org/10.5281/zenodo.25089657` · relation: *Is original form of*

### German edition · `de/2026-09_wp02-ai-enabled-psmf_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Die KI-gestützte PSMF: Von der periodischen Dokumentpflege zur kontrollierten digitalen Abbildung des Pharmakovigilanz-Systems
Publication date:  2026-09-01
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Rev. 0
Keywords:          PSMF; Pharmakovigilanz-Stammdokumentation; künstliche Intelligenz; QPPV; Data Governance; Inspektionsbereitschaft; GVP-Modul II
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Die Pharmakovigilanz-Stammdokumentation (PSMF) muss das Pharmakovigilanz-System so beschreiben, wie es tatsächlich arbeitet. In der Praxis wird sie jedoch meist durch periodische manuelle Konsolidierung gepflegt und hinkt der Organisation hinterher. Dieses Whitepaper vertritt die Position, dass die PSMF ein kontrolliertes regulatorisches Dokument bleiben soll, ihre Pflege aber auf gesteuerte, stichtagsbezogene und mit Nachweisen verknüpfte Systemdaten umgestellt wird. Es führt das PSMF-Konsistenzdreieck, die PSMF-Wahrheitskette und die Quelle-zu-Aussage-Regel ein, definiert PSMF-Informationsobjekte, die zeitliche Gültigkeit für die historische Rekonstruktion sowie ein PV-Länderprofil und zieht klare Grenzen für den Einsatz von KI in der PSMF-Pflege. Abschließend werden ein Betriebsmodell und ein eng begrenzter Pilot vorgestellt, mit dem Zulassungsinhaber beginnen können. Geltungsbereich: EU-Pharmakovigilanz für Humanarzneimittel, regulatorischer Stand 23. September 2026.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 2, Rev. 0). Deutsche Fassung der englischen Originalausgabe "The AI-Enabled PSMF: From Periodic Document Maintenance to a Controlled Digital Representation of the Pharmacovigilance System", https://doi.org/10.5281/zenodo.25089654; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089654` · relation: *Is variant form of*

---

## White Paper 3: EU PSMF and UK PSMF

### English edition · `en/2026-09_wp03-eu-uk-psmf-startups_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             EU PSMF and UK PSMF: What start-ups really need to do
Publication date:  2026-09-01
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Rev. 0
Keywords:          PSMF; UK PSMF; MHRA; QPPV; start-ups; Regulation (EU) 2025/1466; pharmacovigilance
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Start-ups and small pharmaceutical companies preparing marketing authorisations in the EU, the United Kingdom or both need a pharmacovigilance system master file (PSMF) in each jurisdiction. This practical white paper explains the differences in plain language: an EU PSMF does not cover UK authorisations, the UK PSMF has its own MHRA number and must be electronically accessible in the UK, and one EU-based QPPV can cover both markets when a UK national contact person is nominated. It reflects the amended EU implementing rules under Regulation (EU) 2025/1466, fully applicable since 12 February 2026, and the current MHRA position. The paper recommends one pharmacovigilance system, one shared core text and two properly registered master files, and provides a seven-step action plan, a divergence register for requirements that drift apart, and a checklist for founders and regulatory or pharmacovigilance leads.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 3, Rev. 0). German edition: "EU-PSMF und UK-PSMF: Was Start-ups wirklich tun müssen", https://doi.org/10.5281/zenodo.25089661
```

Related work: `https://doi.org/10.5281/zenodo.25089661` · relation: *Is original form of*

### German edition · `de/2026-09_wp03-eu-uk-psmf-startups_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             EU-PSMF und UK-PSMF: Was Start-ups wirklich tun müssen
Publication date:  2026-09-01
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Rev. 0
Keywords:          PSMF; UK-PSMF; MHRA; QPPV; Start-ups; Verordnung (EU) 2025/1466; Pharmakovigilanz
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Start-ups und kleine pharmazeutische Unternehmen, die Zulassungen in der EU, im Vereinigten Königreich oder in beiden Märkten vorbereiten, benötigen in jedem Rechtsraum eine Pharmakovigilanz-Stammdokumentation (PSMF). Dieses praxisorientierte Whitepaper erklärt die Unterschiede in klarer Sprache: Eine EU-PSMF deckt keine britischen Zulassungen ab, die UK-PSMF hat eine eigene MHRA-Nummer und muss im Vereinigten Königreich elektronisch zugänglich sein, und eine in der EU ansässige QPPV kann beide Märkte abdecken, wenn zusätzlich eine nationale Kontaktperson im Vereinigten Königreich benannt wird. Berücksichtigt sind die durch die Verordnung (EU) 2025/1466 geänderten EU-Durchführungsvorschriften, die seit 12. Februar 2026 vollständig gelten, sowie die aktuelle Position der MHRA. Empfohlen werden ein Pharmakovigilanz-System, ein gemeinsamer Kerntext und zwei ordnungsgemäß registrierte Stammdokumentationen. Dazu gibt es einen Aktionsplan in sieben Schritten, ein Abweichungsregister und eine Checkliste.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 3, Rev. 0). Deutsche Fassung der englischen Originalausgabe "EU PSMF and UK PSMF: What start-ups really need to do", https://doi.org/10.5281/zenodo.25089659; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089659` · relation: *Is variant form of*

---

## White Paper 4: Pharmacovigilance in a Multi-Entity Marketing Authorisation Structure

### English edition · `en/2026-09_wp04-multi-entity-mah-pv_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pharmacovigilance in a Multi-Entity Marketing Authorisation Structure: Five decisions that determine inspection readiness across the EU, the United Kingdom and Switzerland
Publication date:  2026-09-01
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Rev. 0
Keywords:          pharmacovigilance; marketing authorisation holder; QPPV; PSMF; Windsor Framework; Swissmedic; inspection readiness; safety data exchange agreements
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Where marketing authorisations in different markets are held by different legal entities of one group, pharmacovigilance responsibilities cross legal and operational boundaries. UK and Swiss establishment rules matter for authorisation but do not prescribe a single group operating model. Based on publicly available legislation, agency guidance and published inspection information, this white paper examines five decisions: system topology, named-person roles and access, Day 0 across delegated intake, local reporting and notification, and evidence of oversight. The organisational arrangements used are composite teaching examples, not an account of any specific company. The proposed twelve-question framework tests whether responsibilities, information flows and documentary evidence align, and it distinguishes recommended frequencies and controls from legal reporting obligations. The paper addresses QPPVs, heads of pharmacovigilance and auditors in groups operating under EU, Windsor Framework and Swissmedic requirements.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 4, Rev. 0). German edition: "Pharmakovigilanz in einer Zulassungsstruktur mit mehreren Gesellschaften: Fünf Entscheidungen, die über die Inspektionsbereitschaft in EU, Vereinigtem Königreich und Schweiz entscheiden", https://doi.org/10.5281/zenodo.25089667
```

Related work: `https://doi.org/10.5281/zenodo.25089667` · relation: *Is original form of*

### German edition · `de/2026-09_wp04-multi-entity-mah-pv_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pharmakovigilanz in einer Zulassungsstruktur mit mehreren Gesellschaften: Fünf Entscheidungen, die über die Inspektionsbereitschaft in EU, Vereinigtem Königreich und Schweiz entscheiden
Publication date:  2026-09-01
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Rev. 0
Keywords:          Pharmakovigilanz; Zulassungsinhaber; QPPV; PSMF; Windsor-Rahmen; Swissmedic; Inspektionsbereitschaft; SDEA
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Wenn Zulassungen in verschiedenen Märkten von unterschiedlichen Gesellschaften einer Gruppe gehalten werden, überschreiten Pharmakovigilanz-Verantwortlichkeiten rechtliche und operative Grenzen. Die britischen und schweizerischen Niederlassungsregeln sind für die Zulassung relevant, schreiben aber kein einheitliches Betriebsmodell für die Gruppe vor. Auf Basis öffentlich zugänglicher Rechtsvorschriften, Behördenleitlinien und veröffentlichter Inspektionsinformationen untersucht dieses Whitepaper fünf Entscheidungen: Systemtopologie, Rollen und Zugriffsrechte benannter Personen, Day 0 bei delegierter Fallannahme, lokale Meldungen und Anzeigen sowie Nachweise der Aufsicht. Die verwendeten Organisationsbeispiele sind zusammengesetzte Lehrbeispiele und beschreiben kein bestimmtes Unternehmen. Das vorgeschlagene Prüfraster mit zwölf Fragen testet, ob Verantwortlichkeiten, Informationsflüsse und Dokumentation zusammenpassen, und trennt empfohlene Frequenzen und Kontrollen von gesetzlichen Meldepflichten. Zielgruppe sind QPPVs, PV-Leitungen und Auditoren in Unternehmensgruppen.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 4, Rev. 0). Deutsche Fassung der englischen Originalausgabe "Pharmacovigilance in a Multi-Entity Marketing Authorisation Structure: Five decisions that determine inspection readiness across the EU, the United Kingdom and Switzerland", https://doi.org/10.5281/zenodo.25089663; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089663` · relation: *Is variant form of*

---

## White Paper 5: Controlled Digital Intake: From Social-Media Message to Controlled Action

### English edition · `en/2026-09_wp05-controlled-digital-intake_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Controlled Digital Intake: From Social-Media Message to Controlled Action: An evidence-based pilot design for pharmacovigilance and product-quality intake using n8n and bounded AI
Publication date:  2026-09-24
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Rev. 0
Keywords:          pharmacovigilance; social media; ICH E2D(R1); product quality; n8n; artificial intelligence; reconciliation; human oversight
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Company-managed digital channels can contain suspected adverse reactions, exposure information, medication errors, quality defects and mixed safety-quality reports. The main failure mode is not a wrong AI label in isolation but an interaction that is never captured, accepted by a qualified function or reconciled. This white paper proposes an intended-use boundary, a source-to-disposition control chain and a risk-based silent-mode evaluation for an intake workflow orchestrated with n8n and bounded AI. It distinguishes routine channel surveillance from organised data collection under ICH E2D(R1), separates the time of posting from organisational awareness and ICSR reporting clocks, and treats urgent escalation and dual routing to pharmacovigilance and Quality as independent controls. Release decisions are taken separately for capture, routing, AI influence and customer-facing messages. The design is illustrative and is neither a validated deployment nor a legal classification.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 5, Rev. 0). German edition: "Kontrollierte digitale Fallannahme: Von der Social-Media-Nachricht zur kontrollierten Bearbeitung: Ein evidenzbasiertes Pilotdesign für die Annahme von Pharmakovigilanz- und Produktqualitätsmeldungen mit n8n und begrenzter KI", https://doi.org/10.5281/zenodo.25089673
```

Related work: `https://doi.org/10.5281/zenodo.25089673` · relation: *Is original form of*

### German edition · `de/2026-09_wp05-controlled-digital-intake_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Kontrollierte digitale Fallannahme: Von der Social-Media-Nachricht zur kontrollierten Bearbeitung: Ein evidenzbasiertes Pilotdesign für die Annahme von Pharmakovigilanz- und Produktqualitätsmeldungen mit n8n und begrenzter KI
Publication date:  2026-09-24
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Rev. 0
Keywords:          Pharmakovigilanz; Social Media; ICH E2D(R1); Produktqualität; n8n; künstliche Intelligenz; Abgleich; menschliche Aufsicht
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Unternehmenseigene digitale Kanäle können Verdachtsfälle von Nebenwirkungen, Expositionsinformationen, Medikationsfehler, Qualitätsmängel und gemischte Sicherheits- und Qualitätsmeldungen enthalten. Das Hauptrisiko ist nicht ein einzelnes falsches KI-Label, sondern eine Interaktion, die nie erfasst, von einer qualifizierten Funktion übernommen oder abgeglichen wird. Dieses Whitepaper schlägt eine Abgrenzung der Zweckbestimmung, eine Kontrollkette von der Quelle bis zur Erledigung und eine risikobasierte Silent-Mode-Evaluierung für einen mit n8n und begrenzter KI orchestrierten Annahmeprozess vor. Es unterscheidet die routinemäßige Kanalüberwachung von organisierter Datenerhebung nach ICH E2D(R1), trennt den Zeitpunkt des Postings von der Kenntnisnahme durch das Unternehmen und den ICSR-Meldefristen und behandelt dringende Eskalation sowie die parallele Weiterleitung an Pharmakovigilanz und Qualität als unabhängige Kontrollen. Freigaben erfolgen getrennt für Erfassung, Weiterleitung, KI-Einfluss und kundenseitige Nachrichten. Das Design ist beispielhaft und weder eine validierte Implementierung noch eine rechtliche Einordnung.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 5, Rev. 0). Deutsche Fassung der englischen Originalausgabe "Controlled Digital Intake: From Social-Media Message to Controlled Action: An evidence-based pilot design for pharmacovigilance and product-quality intake using n8n and bounded AI", https://doi.org/10.5281/zenodo.25089671; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089671` · relation: *Is variant form of*

---

## White Paper 6: Beyond "Human in the Loop"

### English edition · `en/2026-09_wp06-beyond-human-in-the-loop_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Beyond "Human in the Loop": Designing Effective Human Oversight in Pharmacovigilance AI
Publication date:  2026-09-25
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Rev. 0
Keywords:          human oversight; artificial intelligence; pharmacovigilance; human-in-the-loop; Human Correction Burden; CIOMS Working Group XIV; quality system
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
A reviewer's name on an AI-generated pharmacovigilance record does not establish an effective control. The reviewer may be unable to see an omitted fact, distinguish source evidence from generated text, act before a reporting deadline or stop an unsafe process, and may even override a correct result. This white paper therefore assesses oversight at the level of the combined human-AI workflow: important errors detected and corrected in time, errors missed, new errors introduced and resources consumed. It shows that EU pharmacovigilance law and GVP contain no universal rule that a human must inspect every AI-generated field, while task-specific expectations exist, for example for MedDRA coding. The paper proposes a reviewer evidence package, a decision framework for full, sampled and exception review, the Human Correction Burden metric, direct testing of human error detection and a six-stage oversight maturity model.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 6, Rev. 0). German edition: "Mehr als "Human in the Loop": Wirksame menschliche Aufsicht über KI in der Pharmakovigilanz gestalten", https://doi.org/10.5281/zenodo.25089677
```

Related work: `https://doi.org/10.5281/zenodo.25089677` · relation: *Is original form of*

### German edition · `de/2026-09_wp06-beyond-human-in-the-loop_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Mehr als "Human in the Loop": Wirksame menschliche Aufsicht über KI in der Pharmakovigilanz gestalten
Publication date:  2026-09-25
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Rev. 0
Keywords:          menschliche Aufsicht; künstliche Intelligenz; Pharmakovigilanz; Human in the Loop; Human Correction Burden; CIOMS-Arbeitsgruppe XIV; Qualitätssystem
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Der Name einer prüfenden Person auf einem KI-generierten Pharmakovigilanz-Datensatz belegt noch keine wirksame Kontrolle. Die Person erkennt möglicherweise keine ausgelassene Tatsache, kann Quellbelege nicht von generiertem Text unterscheiden, handelt nicht rechtzeitig vor einer Meldefrist oder stoppt keinen unsicheren Prozess und überschreibt im ungünstigen Fall sogar ein korrektes Ergebnis. Dieses Whitepaper bewertet Aufsicht deshalb auf der Ebene des gesamten Mensch-KI-Arbeitsablaufs: rechtzeitig erkannte und korrigierte wesentliche Fehler, übersehene Fehler, neu eingebrachte Fehler und eingesetzte Ressourcen. Es zeigt, dass EU-Pharmakovigilanzrecht und GVP keine generelle Pflicht enthalten, jedes KI-generierte Feld einzeln zu prüfen, wohl aber aufgabenspezifische Erwartungen, etwa bei der MedDRA-Kodierung. Vorgeschlagen werden ein Nachweispaket für Prüfende, ein Entscheidungsrahmen für Voll-, Stichproben- und Ausnahmeprüfung, die Kennzahl Human Correction Burden, direkte Tests der menschlichen Fehlererkennung und ein sechsstufiges Reifegradmodell.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 6, Rev. 0). Deutsche Fassung der englischen Originalausgabe "Beyond "Human in the Loop": Designing Effective Human Oversight in Pharmacovigilance AI", https://doi.org/10.5281/zenodo.25089675; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089675` · relation: *Is variant form of*

---

## White Paper 7: Changing the Engine While Flying

### English edition · `en/2026-09_wp07-ai-model-change-control_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Changing the Engine While Flying: Maintaining the Validated State When AI Models Change in Pharmaceutical GxP Systems
Publication date:  2026-09-25
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Rev. 0
Keywords:          artificial intelligence; GxP; validation; revalidation; change control; lifecycle assurance; pharmacovigilance
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
A pharmaceutical company may validate an AI-enabled system for a defined task and then find that its supplier updates the underlying model, sometimes behind an unchanged interface. Model weights are only part of the problem: prompts, retrieval sources, embeddings, guardrails, APIs and human workflows can also change system behaviour. This white paper argues that a model change is a change-control trigger, not automatically a full-revalidation trigger. GxP principles require relevant changes to be controlled and systems to stay fit for intended use; they do not require initial validation to be repeated after every update. The paper proposes a four-class change framework (non-impacting, bounded, material and fundamental) and a decision process for proportionate assurance, from documented assessment and focused regression testing to partial revalidation or a new validation baseline. The object of assurance is the complete AI-enabled system in its context of use.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 7, Rev. 0). German edition: "Den Motor im Flug wechseln: Den validierten Zustand erhalten, wenn sich KI-Modelle in pharmazeutischen GxP-Systemen ändern", https://doi.org/10.5281/zenodo.25089681
```

Related work: `https://doi.org/10.5281/zenodo.25089681` · relation: *Is original form of*

### German edition · `de/2026-09_wp07-ai-model-change-control_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Den Motor im Flug wechseln: Den validierten Zustand erhalten, wenn sich KI-Modelle in pharmazeutischen GxP-Systemen ändern
Publication date:  2026-09-25
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Rev. 0
Keywords:          künstliche Intelligenz; GxP; Validierung; Revalidierung; Änderungskontrolle; Lebenszyklus; Pharmakovigilanz
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Ein pharmazeutisches Unternehmen validiert ein KI-gestütztes System für eine definierte Aufgabe und stellt später fest, dass der Anbieter das zugrunde liegende Modell aktualisiert hat, manchmal hinter einer unveränderten Oberfläche. Die Modellgewichte sind dabei nur ein Teil des Problems: Auch Prompts, Retrieval-Quellen, Embeddings, Guardrails, Schnittstellen und menschliche Arbeitsabläufe können das Systemverhalten verändern. Dieses Whitepaper vertritt die Position, dass ein Modellwechsel eine Änderungskontrolle auslöst, aber nicht automatisch eine vollständige Revalidierung. GxP-Grundsätze verlangen, relevante Änderungen zu beherrschen und die Eignung für den vorgesehenen Zweck zu erhalten, nicht jedoch die Wiederholung der Erstvalidierung nach jedem Update. Vorgeschlagen werden ein Änderungsrahmen mit vier Klassen (nicht wirksam, begrenzt, wesentlich, grundlegend) und ein Entscheidungsprozess für angemessene Absicherung, von der dokumentierten Bewertung über gezielte Regressionstests bis zur Teilrevalidierung oder neuen Validierungsbasis.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 7, Rev. 0). Deutsche Fassung der englischen Originalausgabe "Changing the Engine While Flying: Maintaining the Validated State When AI Models Change in Pharmaceutical GxP Systems", https://doi.org/10.5281/zenodo.25089679; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089679` · relation: *Is variant form of*

---

## White Paper 8: Qualifying AI-Enabled Pharmacovigilance Service Providers

### English edition · `en/2026-09_wp08-qualifying-ai-pv-providers_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Qualifying AI-Enabled Pharmacovigilance Service Providers: A Practical Due-Diligence and Oversight Framework
Publication date:  2026-09-25
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Rev. 0
Keywords:          vendor qualification; due diligence; artificial intelligence; pharmacovigilance service providers; outsourcing; PSMF; QPPV oversight
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
A service provider may have a mature quality system and still operate a safety pathway that silently loses a report: an AI classifier rejects a contact before it reaches a reviewer, a model update alters a validated decision, or an interface fails without leaving an item in the PV queue. Conventional supplier qualification does not control these interactions. The central thesis of this white paper is to qualify the whole safety-information pathway, not the vendor's AI claim. The marketing authorisation holder may subcontract PV tasks but stays responsible for its PV quality system and PSMF. The paper proposes a qualification unit (Provider x Service x Technology x Context x Risk x Controls x Evidence), the Answer-Evidence-Risk-Action+ method for turning provider claims into owned MAH decisions, and eight concrete actions, from inventorying AI functions and silent-negative routes to testing the production configuration and mapping PV-task delegation.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 8, Rev. 0). German edition: "KI-gestützte Pharmakovigilanz-Dienstleister qualifizieren: Ein praktischer Rahmen für Due Diligence und Aufsicht", https://doi.org/10.5281/zenodo.25089686
```

Related work: `https://doi.org/10.5281/zenodo.25089686` · relation: *Is original form of*

### German edition · `de/2026-09_wp08-qualifying-ai-pv-providers_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             KI-gestützte Pharmakovigilanz-Dienstleister qualifizieren: Ein praktischer Rahmen für Due Diligence und Aufsicht
Publication date:  2026-09-25
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Rev. 0
Keywords:          Lieferantenqualifizierung; Due Diligence; künstliche Intelligenz; PV-Dienstleister; Outsourcing; PSMF; QPPV-Aufsicht
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Ein Dienstleister kann ein ausgereiftes Qualitätssystem haben und dennoch einen Sicherheitsweg betreiben, auf dem Meldungen unbemerkt verloren gehen: Ein KI-Klassifikator verwirft einen Kontakt, bevor ihn ein Mensch sieht, ein Modellupdate verändert eine validierte Entscheidung oder eine Schnittstelle fällt aus, ohne einen Eintrag in der PV-Warteschlange zu hinterlassen. Die klassische Lieferantenqualifizierung erfasst diese Wechselwirkungen nicht. Die zentrale These dieses Whitepapers lautet: den gesamten Weg der Sicherheitsinformation qualifizieren, nicht das KI-Versprechen des Anbieters. Der Zulassungsinhaber darf PV-Aufgaben auslagern, bleibt aber für sein PV-Qualitätssystem und die PSMF verantwortlich. Vorgeschlagen werden eine Qualifizierungseinheit (Anbieter x Leistung x Technologie x Kontext x Risiko x Kontrollen x Nachweise), die Methode Answer-Evidence-Risk-Action+, die Anbieteraussagen in verantwortete Entscheidungen überführt, sowie acht konkrete Maßnahmen bis hin zum Test der Produktivkonfiguration.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 8, Rev. 0). Deutsche Fassung der englischen Originalausgabe "Qualifying AI-Enabled Pharmacovigilance Service Providers: A Practical Due-Diligence and Oversight Framework", https://doi.org/10.5281/zenodo.25089683; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089683` · relation: *Is variant form of*

---

## White Paper 9: One Message, Three Processes

### English edition · `en/2026-09_wp09-pv-complaints-medinfo-interfaces_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             One Message, Three Processes: Managing the Interfaces Between Pharmacovigilance, Product Complaints and Medical Information
Publication date:  2026-09-26
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Rev. 0
Keywords:          pharmacovigilance; product complaints; medical information; Day Zero; source preservation; reconciliation; artificial intelligence
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
A single message can describe a possible adverse reaction, a suspected quality defect and a request for medical information at the same time. Assigning it an exclusive departmental label risks losing one or more of these matters. Drawing on EU pharmacovigilance law, current GVP, ICH E2D(R1), EU GMP and recognised Medical Information practice, this white paper proposes one preserved source interaction with independently owned functional records. Eight explicitly author-proposed frameworks and controls connect recognition, transfer, acknowledgement, follow-up, closure and reconciliation, while records, clocks, decisions and closure criteria stay separate for each function. The aim is coordinated processing, not a merger of Pharmacovigilance, Product Quality and Medical Information. Inspection readiness is demonstrated by reconstructing a real interaction from source to closure, not by presenting a flowchart. The paper also covers Day Zero, source preservation and the role of artificial intelligence at intake.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 9, Rev. 0). German edition: "Eine Nachricht, drei Prozesse: Die Schnittstellen zwischen Pharmakovigilanz, Produktbeanstandungen und Medizinischer Information steuern", https://doi.org/10.5281/zenodo.25089692
```

Related work: `https://doi.org/10.5281/zenodo.25089692` · relation: *Is original form of*

### German edition · `de/2026-09_wp09-pv-complaints-medinfo-interfaces_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Eine Nachricht, drei Prozesse: Die Schnittstellen zwischen Pharmakovigilanz, Produktbeanstandungen und Medizinischer Information steuern
Publication date:  2026-09-26
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Rev. 0
Keywords:          Pharmakovigilanz; Produktbeanstandungen; Medizinische Information; Day Zero; Quellsicherung; Abgleich; künstliche Intelligenz
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Eine einzige Nachricht kann gleichzeitig eine mögliche Nebenwirkung, einen vermuteten Qualitätsmangel und eine medizinische Anfrage enthalten. Wird sie exklusiv einer Abteilung zugeordnet, droht mindestens eines dieser Anliegen verloren zu gehen. Auf Grundlage des EU-Pharmakovigilanzrechts, der aktuellen GVP, ICH E2D(R1), des EU-GMP-Leitfadens und anerkannter Praxis der Medizinischen Information schlägt dieses Whitepaper eine einzige, unverändert gesicherte Quellinteraktion mit eigenständig verantworteten Fachdatensätzen vor. Acht ausdrücklich vom Autor vorgeschlagene Rahmen und Kontrollen verbinden Erkennung, Übergabe, Bestätigung, Nachverfolgung, Abschluss und Abgleich, während Datensätze, Fristen, Entscheidungen und Abschlusskriterien je Funktion getrennt bleiben. Ziel ist eine koordinierte Bearbeitung, keine Zusammenlegung von Pharmakovigilanz, Produktqualität und Medizinischer Information. Inspektionsbereitschaft zeigt sich darin, dass eine reale Interaktion von der Quelle bis zum Abschluss rekonstruiert werden kann, nicht in einem Flussdiagramm.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 9, Rev. 0). Deutsche Fassung der englischen Originalausgabe "One Message, Three Processes: Managing the Interfaces Between Pharmacovigilance, Product Complaints and Medical Information", https://doi.org/10.5281/zenodo.25089688; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089688` · relation: *Is variant form of*

---

## White Paper 10: From AI Pilot to GxP Production

### English edition · `en/2026-09_wp10-ai-pilot-to-gxp-production_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             From AI Pilot to GxP Production: A Stage-Gated Implementation Model for Pharmacovigilance
Publication date:  2026-09-28
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Rev. 0
Keywords:          artificial intelligence; GxP; implementation; silent mode; decision gates; Human Correction Burden; pharmacovigilance
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
A successful AI demonstration establishes possibility; GxP production requires evidence that the service protects patients, regulated records and reporting timelines, operates reliably, remains controllable through change and delivers measurable value. This white paper argues that the defensible release unit is the bounded human-AI service in its documented context of use, not the model or vendor tool alone, and that the marketing authorisation holder remains accountable for supplier-supported PV processes. It joins six author-proposed concepts into one decision architecture: the Controlled Scope Envelope, the Evidence Escalation Principle, the Five-Stage Production Path from feasibility prototype through silent mode to scaled routine operation, Six Decision Gates, the Stage Regression Rule and the Net Benefit Gate, which tests value after Human Correction Burden. The paper clearly separates these operational frameworks from binding legal and regulatory requirements in EU human-medicines pharmacovigilance.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 10, Rev. 0). German edition: "Vom KI-Pilot zur GxP-Produktion: Ein stufenweises Einführungsmodell für die Pharmakovigilanz", https://doi.org/10.5281/zenodo.25089696
```

Related work: `https://doi.org/10.5281/zenodo.25089696` · relation: *Is original form of*

### German edition · `de/2026-09_wp10-ai-pilot-to-gxp-production_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Vom KI-Pilot zur GxP-Produktion: Ein stufenweises Einführungsmodell für die Pharmakovigilanz
Publication date:  2026-09-28
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Rev. 0
Keywords:          künstliche Intelligenz; GxP; Einführung; Silent Mode; Entscheidungstore; Human Correction Burden; Pharmakovigilanz
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Eine erfolgreiche KI-Demonstration zeigt, was möglich ist. Für den GxP-Produktivbetrieb braucht es Nachweise, dass der Dienst Patienten, regulierte Aufzeichnungen und Meldefristen schützt, zuverlässig läuft, über Änderungen hinweg beherrschbar bleibt und messbaren Nutzen bringt. Dieses Whitepaper vertritt die Position, dass die vertretbare Freigabeeinheit der begrenzte Mensch-KI-Dienst in seinem dokumentierten Einsatzkontext ist und nicht das Modell oder das Anbieterwerkzeug allein. Der Zulassungsinhaber bleibt auch für von Dienstleistern unterstützte PV-Prozesse verantwortlich. Sechs vom Autor vorgeschlagene Konzepte werden zu einer Entscheidungsarchitektur verbunden: die kontrollierte Einsatzhülle, das Prinzip der Nachweis-Eskalation, der fünfstufige Produktionspfad vom Machbarkeitsprototyp über den Silent Mode bis zum skalierten Routinebetrieb, sechs Entscheidungstore, die Regel zur Stufenrückstufung und das Nettonutzen-Tor nach Human Correction Burden. Diese operativen Rahmen werden klar von verbindlichen Anforderungen abgegrenzt.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 10, Rev. 0). Deutsche Fassung der englischen Originalausgabe "From AI Pilot to GxP Production: A Stage-Gated Implementation Model for Pharmacovigilance", https://doi.org/10.5281/zenodo.25089694; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089694` · relation: *Is variant form of*

---

## White Paper 12: Signal Detection in the Age of Artificial Intelligence

### English edition · `en/2026-09_wp12-ai-signal-detection_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Signal Detection in the Age of Artificial Intelligence: From Disproportionality Screening to Human-Governed, AI-Augmented Signal Management
Publication date:  2026-09-01
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          signal detection; signal management; artificial intelligence; disproportionality analysis; machine learning; pharmacovigilance; human oversight
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Signal detection is entering a period of significant technological change. Pharmacovigilance organisations must evaluate growing volumes of individual case safety reports, literature, clinical and observational data, complaints, medication errors and digital sources. This white paper describes how machine learning, natural language processing, knowledge graphs and generative AI can support retrieval, data structuring, pattern recognition, alert prioritisation and evidence synthesis beyond conventional disproportionality screening. It also sets out the material risks: false positives and negatives, bias, data leakage, model drift, limited explainability, automation bias, alert fatigue, hallucinated content, prompt injection and unclear accountability. The central principle is that an AI-generated alert is not a validated signal. Retrospective model performance does not prove better decisions or earlier regulatory action, so the paper proposes a human-governed signal management process in which qualified experts validate, assess and remain accountable for every regulatory conclusion.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 12, Version 1.0). German edition: "Signaldetektion im Zeitalter der künstlichen Intelligenz: Vom Disproportionalitäts-Screening zum menschlich gesteuerten, KI-gestützten Signalmanagement", https://doi.org/10.5281/zenodo.25089700
```

Related work: `https://doi.org/10.5281/zenodo.25089700` · relation: *Is original form of*

### German edition · `de/2026-09_wp12-ai-signal-detection_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Signaldetektion im Zeitalter der künstlichen Intelligenz: Vom Disproportionalitäts-Screening zum menschlich gesteuerten, KI-gestützten Signalmanagement
Publication date:  2026-09-01
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Signaldetektion; Signalmanagement; künstliche Intelligenz; Disproportionalitätsanalyse; maschinelles Lernen; Pharmakovigilanz; menschliche Aufsicht
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Die Signaldetektion steht vor einem tiefgreifenden technologischen Wandel. Pharmakovigilanz-Organisationen müssen wachsende Mengen an Einzelfallberichten, Literatur, klinischen und Beobachtungsdaten, Beanstandungen, Medikationsfehlern und digitalen Quellen auswerten. Dieses Whitepaper beschreibt, wie maschinelles Lernen, Verarbeitung natürlicher Sprache, Wissensgraphen und generative KI über das klassische Disproportionalitäts-Screening hinaus bei Recherche, Datenstrukturierung, Mustererkennung, Priorisierung von Alerts und Evidenzsynthese unterstützen können. Ebenso werden die wesentlichen Risiken dargestellt: falsch positive und falsch negative Ergebnisse, Verzerrungen, Datenabfluss, Modelldrift, eingeschränkte Erklärbarkeit, Automation Bias, Alert-Müdigkeit, halluzinierte Inhalte, Prompt Injection und unklare Verantwortlichkeiten. Leitprinzip ist: Ein KI-generierter Alert ist kein validiertes Signal. Da retrospektive Modellleistung keine besseren Entscheidungen belegt, schlägt das Papier ein menschlich gesteuertes Signalmanagement vor, in dem qualifizierte Fachleute jede regulatorische Schlussfolgerung validieren, bewerten und verantworten.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 12, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Signal Detection in the Age of Artificial Intelligence: From Disproportionality Screening to Human-Governed, AI-Augmented Signal Management", https://doi.org/10.5281/zenodo.25089698; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089698` · relation: *Is variant form of*

---

## White Paper 13: Inspection-Ready AI in Pharmacovigilance

### English edition · `en/2026-10_wp13-inspection-ready-ai-pv_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Inspection-Ready AI in Pharmacovigilance: Governance, lifecycle assurance and transaction-level traceability
Publication date:  2026-10-01
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           1 October 2026
Keywords:          artificial intelligence; inspection readiness; pharmacovigilance; QPPV; GVP; traceability; lifecycle assurance
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Artificial intelligence can improve the speed and consistency of pharmacovigilance, but it does not reduce the accountability of the marketing authorisation holder, including where activities are outsourced. The inspection question is whether AI-supported work can be understood, controlled, monitored and evidenced in practice. This concise white paper structures the answer in three connected levels of control: governance (is the use known, bounded, risk-classified and owned?), lifecycle (was the configured service assessed, tested, released, monitored and changed under control?) and transaction (can a real decision be traced from original source to final disposition?). Timely retrieval and explanation of records cut across all three levels. The paper recommends classifying AI-enabled services by what they do and the consequences of error rather than by labels such as "assistive", maintaining a broad AI inventory, and assuring the configured service and workflow instead of the model or a supplier demonstration alone.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 13). German edition: "Inspektionsreife KI in der Pharmakovigilanz: Governance, Absicherung über den Lebenszyklus und Rückverfolgbarkeit auf Transaktionsebene", https://doi.org/10.5281/zenodo.25089706
```

Related work: `https://doi.org/10.5281/zenodo.25089706` · relation: *Is original form of*

### German edition · `de/2026-10_wp13-inspection-ready-ai-pv_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Inspektionsreife KI in der Pharmakovigilanz: Governance, Absicherung über den Lebenszyklus und Rückverfolgbarkeit auf Transaktionsebene
Publication date:  2026-10-01
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           1 October 2026
Keywords:          künstliche Intelligenz; Inspektionsbereitschaft; Pharmakovigilanz; QPPV; GVP; Rückverfolgbarkeit; Lebenszyklus
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Künstliche Intelligenz kann Pharmakovigilanz schneller und einheitlicher machen, verringert aber nicht die Verantwortung des Zulassungsinhabers, auch nicht bei ausgelagerten Tätigkeiten. Die Inspektionsfrage lautet, ob KI-gestützte Arbeit in der Praxis nachvollzogen, gesteuert, überwacht und belegt werden kann. Dieses kompakte Whitepaper ordnet die Antwort in drei verbundene Kontrollebenen: Governance (ist der Einsatz bekannt, begrenzt, risikoklassifiziert und verantwortet?), Lebenszyklus (wurde der konfigurierte Dienst kontrolliert bewertet, getestet, freigegeben, überwacht und geändert?) und Transaktion (lässt sich eine reale Entscheidung von der Originalquelle bis zur Erledigung zurückverfolgen?). Zeitnahe Bereitstellung und Erläuterung der Aufzeichnungen ziehen sich durch alle drei Ebenen. Empfohlen wird, KI-gestützte Dienste nach ihrer Funktion und den Folgen von Fehlern zu klassifizieren statt nach Etiketten wie "assistierend", ein breites KI-Inventar zu führen und den konfigurierten Dienst samt Arbeitsablauf abzusichern statt nur das Modell.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 13). Deutsche Fassung der englischen Originalausgabe "Inspection-Ready AI in Pharmacovigilance: Governance, lifecycle assurance and transaction-level traceability", https://doi.org/10.5281/zenodo.25089702; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089702` · relation: *Is variant form of*

---

## White Paper 14: Designing a Validatable Patient-Facing Chatbot

### English edition · `en/2026-12_wp14-validatable-patient-chatbot_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Designing a Validatable Patient-Facing Chatbot: Architecture, risk management and statistical validation for Medical Information chatbots with pharmacovigilance and product quality interfaces
Publication date:  2026-12-01
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          chatbot; large language models; computer system validation; medical information; FMEA; pharmacovigilance; GxP; risk management
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Large language models make conversational Medical Information services possible, but a single patient conversation can contain an adverse event, a quality complaint and an emergency at once, which classical computer system validation does not handle well. This white paper presents a worked reference architecture whose central contribution is to separate what the chatbot may say to a patient from what the marketing authorisation holder must capture, screen and act upon for pharmacovigilance and product quality. Emergency triggers bypass the generative model, safety-critical product topics return verbatim approved leaflet or SmPC text, and trained staff screen every conversation independently of model flags. Validation combines scripted tests of deterministic controls with statistical testing of the LLM layer against a frozen reference set, using exact one-sided Clopper-Pearson bounds. The paper also shows formal residual-risk governance, an evidence-based FMEA and lifecycle controls. Scores and sample sizes are illustrative.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 14, Version 1.0). German edition: "Patienten-Chatbots im GxP-Umfeld validierbar gestalten: Ein Praxisleitfaden für Systemarchitektur, Risikomanagement und statistische Validierung an den Schnittstellen von Medical Information, Pharmakovigilanz und Qualitätssicherung", https://doi.org/10.5281/zenodo.25089712
```

Related work: `https://doi.org/10.5281/zenodo.25089712` · relation: *Is original form of*

### German edition · `de/2026-12_wp14-validatable-patient-chatbot_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Patienten-Chatbots im GxP-Umfeld validierbar gestalten: Ein Praxisleitfaden für Systemarchitektur, Risikomanagement und statistische Validierung an den Schnittstellen von Medical Information, Pharmakovigilanz und Qualitätssicherung
Publication date:  2026-12-01
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Chatbot; große Sprachmodelle; Computersystemvalidierung; Medical Information; FMEA; Pharmakovigilanz; GxP; Risikomanagement
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Große Sprachmodelle ermöglichen dialogbasierte Medical-Information-Dienste. Ein einziges Patientengespräch kann jedoch zugleich eine Nebenwirkung, eine Qualitätsbeanstandung und einen Notfall enthalten, und dafür ist die klassische Computersystemvalidierung kaum ausgelegt. Dieses Whitepaper stellt eine ausgearbeitete Referenzarchitektur vor. Ihr Kern ist die Trennung zwischen dem, was der Chatbot einem Patienten sagen darf, und dem, was der Zulassungsinhaber für Pharmakovigilanz und Produktqualität erfassen, prüfen und bearbeiten muss. Notfall-Trigger umgehen das Sprachmodell, sicherheitskritische Produktthemen erhalten ausschließlich wörtlich freigegebene Texte aus Packungsbeilage oder Fachinformation, und geschultes Personal screent jede Konversation unabhängig von Modell-Flags. Die Validierung kombiniert skriptbasierte Tests der deterministischen Schicht mit statistischen Tests der LLM-Schicht an einem eingefrorenen Referenzdatensatz mit exakten einseitigen Clopper-Pearson-Grenzen. Hinzu kommen Restrisiko-Governance, eine evidenzbasierte FMEA und Lebenszykluskontrollen. Bewertungen und Stichprobengrößen sind beispielhaft.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 14, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Designing a Validatable Patient-Facing Chatbot: Architecture, risk management and statistical validation for Medical Information chatbots with pharmacovigilance and product quality interfaces", https://doi.org/10.5281/zenodo.25089710; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089710` · relation: *Is variant form of*

---

## White Paper 15: AI in Literature Screening for Pharmacovigilance

### English edition · `en/2026-12_wp15-ai-literature-screening_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             AI in Literature Screening for Pharmacovigilance: Risk assessment, validation and the AI tool landscape for weekly literature monitoring
Publication date:  2026-12-01
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          literature screening; artificial intelligence; validation; recall; ICSR; risk assessment; pharmacovigilance
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
AI can remove most of the reading work in weekly pharmacovigilance literature screening, but it introduces a new kind of error: an article the system excludes is never seen again by anyone. The paper explains why literature screening is a sensible AI use case, locates the main risk at relevance triage, and offers a method to rate each AI function by output influence and consequence, adding one class when errors are hard to detect. It describes twelve failure modes, from missed search terms to publisher licence breaches, and advises defining the context of use before testing candidate tools on the company's own historical hits. Validation must show recall at least as good as the current human process, with every missed ICSR investigated. The recommended starting point is ranking with full human review, moving towards exclusion only when data supports it.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 15, Version 1.0). German edition: "KI im Literaturscreening der Pharmakovigilanz: Risikobewertung, Validierung und KI-Werkzeuglandschaft für das wöchentliche Literaturmonitoring", https://doi.org/10.5281/zenodo.25089717
```

Related work: `https://doi.org/10.5281/zenodo.25089717` · relation: *Is original form of*

### German edition · `de/2026-12_wp15-ai-literature-screening_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             KI im Literaturscreening der Pharmakovigilanz: Risikobewertung, Validierung und KI-Werkzeuglandschaft für das wöchentliche Literaturmonitoring
Publication date:  2026-12-01
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Literaturscreening; künstliche Intelligenz; Validierung; Trefferquote; ICSR; Risikobewertung; Pharmakovigilanz
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
KI kann den größten Teil der Lesearbeit im wöchentlichen Literaturscreening der Pharmakovigilanz übernehmen, bringt aber eine neue Fehlerart mit sich: Ein Artikel, den das System ausschließt, wird von niemandem mehr gesehen. Alle Gestaltungs- und Validierungsentscheidungen in diesem Whitepaper folgen aus dieser Tatsache. Das Papier erläutert, warum Literaturscreening ein sinnvoller KI-Anwendungsfall ist, verortet das Hauptrisiko bei der Relevanz-Triage und bietet eine Methode, jede KI-Funktion nach Einfluss auf das Ergebnis und Tragweite zu bewerten, mit einer zusätzlichen Klasse, wenn Fehler schwer erkennbar sind. Es beschreibt zwölf Fehlerarten, von fehlenden Suchbegriffen bis zu Verstößen gegen Verlagslizenzen, und empfiehlt, zuerst den Einsatzkontext festzulegen und Werkzeuge dann an eigenen historischen Treffern zu testen. Die Validierung muss eine Trefferquote mindestens auf dem Niveau des bisherigen manuellen Prozesses zeigen, wobei jedes übersehene ICSR untersucht wird. Der empfohlene Einstieg ist Ranking mit vollständiger menschlicher Prüfung.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 15, Version 1.0). Deutsche Fassung der englischen Originalausgabe "AI in Literature Screening for Pharmacovigilance: Risk assessment, validation and the AI tool landscape for weekly literature monitoring", https://doi.org/10.5281/zenodo.25089714; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089714` · relation: *Is variant form of*

---

## White Paper 16: Sub-Vendors in the PSMF

### English edition · `en/2026-12_wp16-sub-vendors-in-psmf_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Sub-Vendors in the PSMF: Why PV-relevant subcontractors belong in the pharmacovigilance system master file, and how MAHs can oversee them without auditing every tier
Publication date:  2026-12-03
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          PSMF; subcontractors; vendor oversight; outsourcing; Regulation (EU) No 520/2012; GVP Module II; pharmacovigilance agreements
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Since 12 February 2026, a pharmacovigilance service provider may only pass a PV task to a subcontractor with the written consent of the marketing authorisation holder (MAH). This white paper asks whether such sub-vendors must also appear in the pharmacovigilance system master file (PSMF) and answers yes for every PV-relevant subcontractor. No provision literally says "list your sub-vendors"; the case rests on how Articles 2, 6 and 13 of Implementing Regulation (EU) No 520/2012 and GVP Module II work together, because the PSMF describes the system that actually operates regardless of contract tier. The paper explains what counts as PV-relevant, why a separate Annex B row per entity is not mandatory when controlled, cross-referenced records serve the same purpose, which five clauses a PV agreement should contain, and why audits performed on behalf of the MAH can be relied upon when the evidence supports it.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 16, Version 1.0). German edition: "Unterauftragnehmer in der PSMF: Warum PV-relevante Unterauftragnehmer in die Pharmakovigilanz-Stammdokumentation gehören und wie Zulassungsinhaber sie beaufsichtigen, ohne jede Ebene selbst zu auditieren", https://doi.org/10.5281/zenodo.25089721
```

Related work: `https://doi.org/10.5281/zenodo.25089721` · relation: *Is original form of*

### German edition · `de/2026-12_wp16-sub-vendors-in-psmf_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Unterauftragnehmer in der PSMF: Warum PV-relevante Unterauftragnehmer in die Pharmakovigilanz-Stammdokumentation gehören und wie Zulassungsinhaber sie beaufsichtigen, ohne jede Ebene selbst zu auditieren
Publication date:  2026-12-03
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          PSMF; Unterauftragnehmer; Dienstleistersteuerung; Outsourcing; Verordnung (EU) Nr. 520/2012; GVP-Modul II; PV-Vereinbarungen
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Seit 12. Februar 2026 darf ein Pharmakovigilanz-Dienstleister eine PV-Aufgabe nur noch mit schriftlicher Zustimmung des Zulassungsinhabers an einen Unterauftragnehmer weitergeben. Dieses Whitepaper prüft, ob solche Unterauftragnehmer auch in der Pharmakovigilanz-Stammdokumentation (PSMF) erscheinen müssen, und bejaht dies für jeden PV-relevanten Unterauftragnehmer. Keine Vorschrift verlangt wörtlich eine Liste der Unterauftragnehmer; die Begründung ergibt sich aus dem Zusammenspiel der Artikel 2, 6 und 13 der Durchführungsverordnung (EU) Nr. 520/2012 mit GVP-Modul II, denn die PSMF beschreibt das tatsächlich arbeitende System unabhängig von der Vertragsebene. Das Papier erläutert, was als PV-relevant gilt, warum eine eigene Annex-B-Zeile je Gesellschaft nicht zwingend ist, wenn gelenkte, querverwiesene Aufzeichnungen denselben Zweck erfüllen, welche fünf Klauseln eine PV-Vereinbarung enthalten sollte und wann Audits im Auftrag des Zulassungsinhabers ausreichen.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 16, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Sub-Vendors in the PSMF: Why PV-relevant subcontractors belong in the pharmacovigilance system master file, and how MAHs can oversee them without auditing every tier", https://doi.org/10.5281/zenodo.25089719; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089719` · relation: *Is variant form of*

---

## White Paper 17: EU Pharma Package & Regulation (EU) 2025/1466: Practical Check for PV Teams

### English edition · `en/2026-12_wp17-eu-pharma-package-pv-check_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             EU Pharma Package & Regulation (EU) 2025/1466: Practical Check for PV Teams: The five PV processes to bring in line in 2027, and how to start preparing for the 2028 transition
Publication date:  2026-12-05
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          EU Pharma Package; Regulation (EU) 2025/1466; pharmacovigilance; inspection readiness; SOP; PSMF; signal management; PSUR
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Many pharmacovigilance departments file the EU Pharma Package under 2028. For the new legislation that is correct, but the amendments that Regulation (EU) 2025/1466 made to Implementing Regulation (EU) No 520/2012 already apply, partly since August 2025 and fully since February 2026, and inspectors test them today. This white paper names the five processes where SOPs most often lag behind the amended text: vendor oversight and subcontracting, the risk-based PV audit programme, PSMF and deviation management, signal management and EudraVigilance, and literature ICSRs, PSURs and PASS. For each it states what usually needs to change and which evidence an inspector will expect, for example written consent for onward subcontracting, auditor independence, DOIs in literature cases or PASS register entries. A 90-day plan closes the gaps while starting the Pharma Package transition. Target readers are EU QPPVs, PV leads, QA auditors and regulatory affairs.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 17, Version 1.0). German edition: "EU-Pharmapaket & Verordnung (EU) 2025/1466: Praxischeck für PV-Teams: Die fünf PV-Prozesse, die 2027 angepasst werden müssen, und wie die Vorbereitung auf den Übergang 2028 beginnt", https://doi.org/10.5281/zenodo.25089726
```

Related work: `https://doi.org/10.5281/zenodo.25089726` · relation: *Is original form of*

### German edition · `de/2026-12_wp17-eu-pharma-package-pv-check_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             EU-Pharmapaket & Verordnung (EU) 2025/1466: Praxischeck für PV-Teams: Die fünf PV-Prozesse, die 2027 angepasst werden müssen, und wie die Vorbereitung auf den Übergang 2028 beginnt
Publication date:  2026-12-05
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          EU-Pharmapaket; Verordnung (EU) 2025/1466; Pharmakovigilanz; Inspektionsbereitschaft; SOP; PSMF; Signalmanagement; PSUR
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Viele Pharmakovigilanz-Abteilungen legen das EU-Pharmapaket unter 2028 ab. Für die neue Gesetzgebung stimmt das, doch die Änderungen der Durchführungsverordnung (EU) Nr. 520/2012 durch die Verordnung (EU) 2025/1466 gelten bereits, teilweise seit August 2025 und vollständig seit Februar 2026, und Inspektoren prüfen sie schon heute. Dieses Whitepaper benennt die fünf Prozesse, in denen SOPs dem geänderten Text am häufigsten hinterherhinken: Dienstleistersteuerung und Unterbeauftragung, risikobasiertes PV-Auditprogramm, PSMF und Abweichungsmanagement, Signalmanagement und EudraVigilance sowie Literatur-ICSRs, PSURs und PASS. Für jeden Prozess wird beschrieben, was sich typischerweise ändern muss und welche Nachweise Inspektoren erwarten, etwa schriftliche Zustimmung zur Weitervergabe, Unabhängigkeit der Auditoren, DOIs in Literaturfällen oder PASS-Registereinträge. Ein 90-Tage-Plan schließt die Lücken und startet zugleich den Übergang zum Pharmapaket. Zielgruppe sind EU-QPPVs, PV-Leitungen, QA-Auditoren und Regulatory Affairs.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 17, Version 1.0). Deutsche Fassung der englischen Originalausgabe "EU Pharma Package & Regulation (EU) 2025/1466: Practical Check for PV Teams: The five PV processes to bring in line in 2027, and how to start preparing for the 2028 transition", https://doi.org/10.5281/zenodo.25089723; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089723` · relation: *Is variant form of*

---

## White Paper 18: SDEA & Subcontractor Oversight in Practice

### English edition · `en/2026-12_wp18-sdea-subcontractor-oversight_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             SDEA & Subcontractor Oversight in Practice: Closing the SDEA blind spot: multi-tier vendor chains, reconciliation gaps and what inspectors check in the PSMF
Publication date:  2026-12-06
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          SDEA; subcontractor oversight; vendor oversight; PSMF; reconciliation; Regulation (EU) 2025/1466; GVP Module III; pharmacovigilance
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Most marketing authorisation holders have signed Safety Data Exchange Agreements (SDEAs) with their partners, and many treat that signature as the end of the job. Inspection findings arise in the space between the contract and daily work: unmapped subcontractors two or three tiers down, a Day 0 that drifts at every hand-over, reconciliations that stop when a partner has nothing to report, and a PSMF that still describes last year's vendor landscape. Since 12 February 2026, Regulation (EU) 2025/1466 has written much of this into law through Articles 6(3), 6(4) and 13(1a) of Regulation (EU) No 520/2012, and GVP Module III Rev. 2 describes how inspectors prepare. This white paper shows how to govern a chain from Tier 1 to Tier 3, which interface clauses need numbers instead of adjectives, how inspectors cross-check the PSMF against contracts and case data, and a 90-day plan to close the gaps.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 18, Version 1.0). German edition: "SDEA- und Unterauftragnehmer-Steuerung in der Praxis: Den blinden Fleck im SDEA schließen: mehrstufige Dienstleisterketten, Lücken im Abgleich und was Inspektoren in der PSMF prüfen", https://doi.org/10.5281/zenodo.25089732
```

Related work: `https://doi.org/10.5281/zenodo.25089732` · relation: *Is original form of*

### German edition · `de/2026-12_wp18-sdea-subcontractor-oversight_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             SDEA- und Unterauftragnehmer-Steuerung in der Praxis: Den blinden Fleck im SDEA schließen: mehrstufige Dienstleisterketten, Lücken im Abgleich und was Inspektoren in der PSMF prüfen
Publication date:  2026-12-06
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          SDEA; Unterauftragnehmer; Dienstleistersteuerung; PSMF; Abgleich; Verordnung (EU) 2025/1466; GVP-Modul III; Pharmakovigilanz
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Kaum ein Pharmakovigilanz-System kommt ohne externe Partner aus, und die meisten Zulassungsinhaber haben mit ihnen Safety Data Exchange Agreements (SDEAs) abgeschlossen. Viele Unternehmen betrachten die Unterschrift als Abschluss der Arbeit. Inspektionsbefunde entstehen jedoch zwischen Vertrag und Tagesgeschäft: nicht erfasste Unterauftragnehmer zwei oder drei Ebenen tiefer, ein Day 0, der sich bei jeder Übergabe verschiebt, Abgleiche, die enden, sobald ein Partner nichts zu melden hat, und eine PSMF, die noch die Dienstleisterlandschaft des Vorjahres beschreibt. Seit 12. Februar 2026 hat die Verordnung (EU) 2025/1466 vieles davon über die Artikel 6(3), 6(4) und 13(1a) der Verordnung (EU) Nr. 520/2012 gesetzlich verankert, und GVP-Modul III Rev. 2 beschreibt die Inspektionsvorbereitung. Dieses Whitepaper zeigt, wie eine Kette von Ebene 1 bis Ebene 3 gesteuert wird, welche Schnittstellenklauseln Zahlen statt Adjektive brauchen, wie Inspektoren PSMF, Verträge und Falldaten abgleichen, und enthält einen 90-Tage-Plan.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 18, Version 1.0). Deutsche Fassung der englischen Originalausgabe "SDEA & Subcontractor Oversight in Practice: Closing the SDEA blind spot: multi-tier vendor chains, reconciliation gaps and what inspectors check in the PSMF", https://doi.org/10.5281/zenodo.25089730; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089730` · relation: *Is variant form of*

---

## White Paper 19: Partner Oversight & PV System Integration at Scale

### English edition · `en/2026-12_wp19-partner-oversight-at-scale_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Partner Oversight & PV System Integration at Scale: Where a PVA ends and an MSA, SOW or IIR clause is enough: EU and MHRA expectations in complex organisations
Publication date:  2026-12-06
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          partner oversight; pharmacovigilance agreement; investigator-initiated research; MHRA; PSMF; vendor oversight; SDEA; pharmacovigilance
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
In a small marketing authorisation holder, partner oversight covers a handful of service providers and licence partners. In larger or fast-growing companies, hundreds of external agreements sit in Medical Affairs, Commercial, Market Access, Clinical Operations and Procurement: master service agreements, statements of work, investigator-initiated research grants, patient support programmes, market research and digital agencies, and regional distributors. EU and MHRA inspections find two opposite failures: under-integration, where safety information is generated without pharmacovigilance knowing, and over-engineering, where every low-risk vendor receives a full pharmacovigilance agreement and an Annex B entry. Both Implementing Regulation (EU) No 520/2012 as amended by Regulation (EU) 2025/1466 and the UK Human Medicines Regulations 2012 ask for a documented system proportionate to risk. This white paper offers a defensible way to decide where a PVA is needed, a governance model for IIRs and SOW-based vendors, an EU-MHRA comparison and a cross-functional operating model.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 19, Version 1.0). German edition: "Partnersteuerung & Integration ins PV-System im großen Maßstab: Wo eine PVA endet und eine Klausel in MSA, SOW oder IIR-Vertrag genügt: Erwartungen von EU-Behörden und MHRA in komplexen Organisationen", https://doi.org/10.5281/zenodo.25089736
```

Related work: `https://doi.org/10.5281/zenodo.25089736` · relation: *Is original form of*

### German edition · `de/2026-12_wp19-partner-oversight-at-scale_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Partnersteuerung & Integration ins PV-System im großen Maßstab: Wo eine PVA endet und eine Klausel in MSA, SOW oder IIR-Vertrag genügt: Erwartungen von EU-Behörden und MHRA in komplexen Organisationen
Publication date:  2026-12-06
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Partnersteuerung; PV-Vereinbarung; Investigator-Initiated Research; MHRA; PSMF; Dienstleistersteuerung; SDEA; Pharmakovigilanz
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Bei einem kleinen Zulassungsinhaber umfasst die Partnersteuerung eine Handvoll Dienstleister und Lizenzpartner. In größeren oder schnell wachsenden Unternehmen liegen hunderte externe Vereinbarungen in Medical Affairs, Vertrieb, Market Access, klinischer Entwicklung und Einkauf: Rahmenverträge, Leistungsbeschreibungen, Förderungen für Investigator-Initiated Research, Patientenunterstützungsprogramme, Marktforschungs- und Digitalagenturen sowie regionale Distributoren. Inspektionen von EU-Behörden und MHRA finden zwei entgegengesetzte Fehler: Unterintegration, bei der Sicherheitsinformationen entstehen, ohne dass die Pharmakovigilanz davon weiß, und Überregulierung, bei der jeder Dienstleister mit geringem Risiko eine vollständige PV-Vereinbarung und einen Annex-B-Eintrag erhält. Sowohl die Durchführungsverordnung (EU) Nr. 520/2012 in der Fassung der Verordnung (EU) 2025/1466 als auch die britischen Human Medicines Regulations 2012 verlangen ein risikoangemessenes, dokumentiertes System. Dieses Whitepaper bietet eine inspektionsfeste Abgrenzung, ein Governance-Modell für IIRs und SOW-Dienstleister, einen EU-MHRA-Vergleich und ein funktionsübergreifendes Betriebsmodell.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 19, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Partner Oversight & PV System Integration at Scale: Where a PVA ends and an MSA, SOW or IIR clause is enough: EU and MHRA expectations in complex organisations", https://doi.org/10.5281/zenodo.25089734; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089734` · relation: *Is variant form of*

---

## White Paper 20: AI Literacy in Pharmacovigilance

### English edition · `en/2026-12_wp20-ai-literacy-pv_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             AI Literacy in Pharmacovigilance: Operationalising EU AI Act Article 4 and GxP training obligations: task-based competency, human oversight safeguards and inspection-ready evidence
Publication date:  2026-12-07
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.4
Keywords:          AI literacy; EU AI Act; Article 4; training; competency assessment; human oversight; inspection readiness; pharmacovigilance
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Machine learning, natural language processing and large language models are now used across pharmacovigilance, from ICSR intake and MedDRA coding assistance to literature screening, narrative drafting and signal triage, which changes what operators need to know. This white paper proposes a risk-based framework for integrating AI literacy into the pharmacovigilance quality system. It distinguishes the EU AI Act duty to support AI literacy (Regulation (EU) 2024/1689, Article 4, as amended by Regulation (EU) 2026/1744) from existing personnel-training obligations under Implementing Regulation (EU) No 520/2012, Article 10, and GVP Module I. Rather than prescribing a single statutory compliance model, the framework shows how marketing authorisation holders can apply task-specific competency assessment, worked qualification exercises, independent source-to-output quality checks and change-controlled vendor oversight wherever probabilistic AI errors could affect safety decisions or expedited reporting, and how to keep inspection-ready evidence of it.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 20, Version 1.4). German edition: "KI-Kompetenz in der Pharmakovigilanz: Artikel 4 der EU-KI-Verordnung und GxP-Schulungspflichten umsetzen: aufgabenbezogene Kompetenzprüfung, Schutzmechanismen der menschlichen Aufsicht und inspektionsfeste Nachweise", https://doi.org/10.5281/zenodo.25089743
```

Related work: `https://doi.org/10.5281/zenodo.25089743` · relation: *Is original form of*

### German edition · `de/2026-12_wp20-ai-literacy-pv_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             KI-Kompetenz in der Pharmakovigilanz: Artikel 4 der EU-KI-Verordnung und GxP-Schulungspflichten umsetzen: aufgabenbezogene Kompetenzprüfung, Schutzmechanismen der menschlichen Aufsicht und inspektionsfeste Nachweise
Publication date:  2026-12-07
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.4
Keywords:          KI-Kompetenz; EU-KI-Verordnung; Artikel 4; Schulung; Kompetenzprüfung; menschliche Aufsicht; Inspektionsbereitschaft; Pharmakovigilanz
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Maschinelles Lernen, Verarbeitung natürlicher Sprache und große Sprachmodelle werden inzwischen in der gesamten Pharmakovigilanz eingesetzt, von der ICSR-Annahme und MedDRA-Kodierhilfe über das Literaturscreening bis zum Entwurf von Narrativen und zur Signal-Triage. Damit ändert sich, was Mitarbeitende wissen müssen. Dieses Whitepaper schlägt ein risikobasiertes Rahmenwerk vor, um KI-Kompetenz in das Pharmakovigilanz-Qualitätssystem einzubinden. Es unterscheidet die Pflicht zur Förderung von KI-Kompetenz nach der EU-KI-Verordnung (Verordnung (EU) 2024/1689, Artikel 4, geändert durch Verordnung (EU) 2026/1744) von den bestehenden Schulungspflichten nach Artikel 10 der Durchführungsverordnung (EU) Nr. 520/2012 und GVP-Modul I. Statt ein einziges gesetzliches Compliance-Modell vorzugeben, zeigt das Rahmenwerk, wie Zulassungsinhaber aufgabenbezogene Kompetenzprüfungen, praktische Qualifizierungsübungen, unabhängige Quelle-Ergebnis-Kontrollen und änderungskontrollierte Dienstleisteraufsicht dort einsetzen, wo probabilistische KI-Fehler Sicherheitsentscheidungen oder Expressmeldungen beeinflussen können, und wie sie dies inspektionsfest belegen.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 20, Version 1.4). Deutsche Fassung der englischen Originalausgabe "AI Literacy in Pharmacovigilance: Operationalising EU AI Act Article 4 and GxP training obligations: task-based competency, human oversight safeguards and inspection-ready evidence", https://doi.org/10.5281/zenodo.25089738; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25089738` · relation: *Is variant form of*

---

## White Paper 21: The EU QPPV in Practice

### English edition · `en/2026-12_wp21-eu-qppv-in-practice_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             The EU QPPV in Practice: Responsibilities, qualifications, deputy arrangements and the authority an inspector expects to see
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          QPPV; qualified person responsible for pharmacovigilance; deputy QPPV; GVP Module I; PSMF; inspection readiness; Implementing Regulation (EU) 2025/1466; pharmacovigilance
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Every marketing authorisation holder in the EU/EEA must have a qualified person responsible for pharmacovigilance (QPPV) permanently and continuously at its disposal. Inspectors test less the QPPV's CV than the system around the person: authority to influence the pharmacovigilance system, access to the PSMF and safety data, a working deputy and 24-hour arrangement, and an evidence trail of oversight. This white paper sets out the legal basis in Directive 2001/83/EC, Regulation (EC) No 726/2004 and Implementing Regulation (EU) No 520/2012 as amended by Implementing Regulation (EU) 2025/1466, pairs each QPPV responsibility in GVP Module I with the evidence inspectors ask for, and covers qualification and medical support, five tests of sufficient authority, the back-up procedure, outsourced QPPVs and national roles such as the German Stufenplanbeauftragter. It closes with a twelve-question self-check and a 90-day plan for a new QPPV or deputy.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 21, Version 1.0). German edition: "Die EU-QPPV in der Praxis: Aufgaben, Qualifikation, Stellvertretung und die Befugnisse, die eine Inspektion sehen will", https://doi.org/10.5281/zenodo.25118168
```

Related work: `https://doi.org/10.5281/zenodo.25118168` · relation: *Is original form of*

### German edition · `de/2026-12_wp21-eu-qppv-in-practice_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Die EU-QPPV in der Praxis: Aufgaben, Qualifikation, Stellvertretung und die Befugnisse, die eine Inspektion sehen will
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          QPPV; für die Pharmakovigilanz verantwortliche Person; stellvertretende QPPV; GVP-Modul I; PSMF; Inspektionsbereitschaft; DVO (EU) 2025/1466; Pharmakovigilanz
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Jeder Zulassungsinhaber in EU/EWR muss ständig und ununterbrochen über eine für die Pharmakovigilanz verantwortliche qualifizierte Person (QPPV) verfügen. Inspektoren prüfen weniger den Lebenslauf der QPPV als das System um die Person: Befugnisse, das Pharmakovigilanz-System zu beeinflussen, Zugriff auf PSMF und Sicherheitsdaten, eine funktionierende Stellvertretung und 24-Stunden-Erreichbarkeit sowie nachweisbare Aufsicht. Dieses Whitepaper erläutert die Rechtsgrundlage in der Richtlinie 2001/83/EG, der Verordnung (EG) Nr. 726/2004 und der Durchführungsverordnung (EU) Nr. 520/2012 in der durch die DVO (EU) 2025/1466 geänderten Fassung, ordnet jeder QPPV-Aufgabe aus GVP-Modul I den Nachweis zu, nach dem Inspektoren fragen, und behandelt Qualifikation und medizinische Unterstützung, fünf Tests für ausreichende Befugnisse, das Vertretungsverfahren, ausgelagerte QPPVs und nationale Rollen wie den Stufenplanbeauftragten. Den Abschluss bilden ein Selbstcheck mit zwölf Fragen und ein 90-Tage-Plan für eine neue QPPV oder Stellvertretung.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 21, Version 1.0). Deutsche Fassung der englischen Originalausgabe "The EU QPPV in Practice: Responsibilities, qualifications, deputy arrangements and the authority an inspector expects to see", https://doi.org/10.5281/zenodo.25118151; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25118151` · relation: *Is variant form of*

---

## White Paper 22: Pharmacovigilance Inspections under GVP Module III Rev. 2

### English edition · `en/2026-12_wp22-gvp-module-iii-rev2-inspections_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pharmacovigilance Inspections under GVP Module III Rev. 2: What changed in September 2026, how inspectors choose and prepare, and what an MAH must be able to show at short notice
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance inspection; GVP Module III; inspection readiness; subcontractors; PSMF; CAPA; remote inspection; Implementing Regulation (EU) 2025/1466
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
GVP Module III Rev. 2 on pharmacovigilance inspections has applied since 10 September 2026. Three changes matter for marketing authorisation holders: subcontracted third parties and their subcontractors can be inspected even without an inspection clause, reflecting Articles 6(3) and 13(1a) of Implementing Regulation (EU) No 520/2012 as amended by Implementing Regulation (EU) 2025/1466; the routine inspection cycle for centrally authorised products is set at four years from the first authorisation, adjusted by risk; and remote inspections and the timing of document provision are clarified. This white paper explains the revision, the inspection types and the risk factors authorities use for planning, translates the MAH's obligations into evidence and owners, summarises the grading of findings, CAPA, follow-up and regulatory action, and proposes a lean, year-round readiness programme with a twelve-question self-check and a 60-day plan.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 22, Version 1.0). German edition: "PV-Inspektionen nach GVP-Modul III Rev. 2: Was sich im September 2026 geändert hat, wie Inspektoren auswählen und vorbereiten und was ein Zulassungsinhaber kurzfristig zeigen können muss", https://doi.org/10.5281/zenodo.25118173
```

Related work: `https://doi.org/10.5281/zenodo.25118173` · relation: *Is original form of*

### German edition · `de/2026-12_wp22-gvp-module-iii-rev2-inspections_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             PV-Inspektionen nach GVP-Modul III Rev. 2: Was sich im September 2026 geändert hat, wie Inspektoren auswählen und vorbereiten und was ein Zulassungsinhaber kurzfristig zeigen können muss
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz-Inspektion; GVP-Modul III; Inspektionsbereitschaft; Unterauftragnehmer; PSMF; CAPA; Ferninspektion; DVO (EU) 2025/1466
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
GVP-Modul III Rev. 2 zu Pharmakovigilanz-Inspektionen gilt seit dem 10. September 2026. Für Zulassungsinhaber zählen drei Änderungen: Unterbeauftragte Dritte und deren Unterauftragnehmer können auch ohne Inspektionsklausel inspiziert werden, entsprechend Art. 6 Abs. 3 und Art. 13 Abs. 1a der Durchführungsverordnung (EU) Nr. 520/2012 in der durch die DVO (EU) 2025/1466 geänderten Fassung; der Routinezyklus für zentral zugelassene Arzneimittel ist auf vier Jahre ab der ersten Zulassung festgelegt, risikobasiert angepasst; und Ferninspektionen sowie der Zeitpunkt der Dokumentenbereitstellung sind präzisiert. Dieses Whitepaper erläutert die Revision, die Inspektionsarten und die Risikofaktoren der behördlichen Planung, übersetzt die Pflichten des Zulassungsinhabers in Nachweise und Zuständigkeiten, fasst Einstufung von Befunden, CAPA, Nachverfolgung und regulatorische Maßnahmen zusammen und schlägt ein schlankes, ganzjähriges Bereitschaftsprogramm mit einem Selbstcheck mit zwölf Fragen und einem 60-Tage-Plan vor.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 22, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Pharmacovigilance Inspections under GVP Module III Rev. 2: What changed in September 2026, how inspectors choose and prepare, and what an MAH must be able to show at short notice", https://doi.org/10.5281/zenodo.25118171; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25118171` · relation: *Is variant form of*

---

## White Paper 23: Monitoring EudraVigilance as a Marketing Authorisation Holder

### English edition · `en/2026-12_wp23-eudravigilance-monitoring-mahs_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Monitoring EudraVigilance as a Marketing Authorisation Holder: Signal management after Implementing Regulation (EU) 2025/1466 and GVP Module IX Rev. 2: risk-based frequency, documented rationale and the routes that replaced the standalone signal notification
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          EudraVigilance; signal management; GVP Module IX; EVDAS; PSUR; emerging safety issue; Implementing Regulation (EU) 2025/1466; pharmacovigilance
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Implementing Regulation (EU) 2025/1466 ended the EudraVigilance signal detection pilot for marketing authorisation holders. Since 12 August 2025, every MAH with a product authorised in the EEA must monitor EudraVigilance data and use it together with its other data sources, and the standalone signal notification has been abolished. GVP Module IX Rev. 2, effective since 26 November 2026, describes how. This white paper sets out the timeline and the amended Articles 18 to 21 of Implementing Regulation (EU) No 520/2012, the access levels to EudraVigilance data, two models for using the data in signal detection, validation and evaluation, a tiered, documented approach to a risk-proportionate monitoring frequency, the communication routes for validated signals (emerging safety issue, variation and PSUR) with their timelines, the documents to update and the questions inspectors are likely to ask. It closes with a twelve-question self-check and a 90-day plan.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 23, Version 1.0). German edition: "EudraVigilance-Monitoring durch Zulassungsinhaber: Signalmanagement nach der DVO (EU) 2025/1466 und GVP-Modul IX Rev. 2: risikobasierte Häufigkeit, dokumentierte Begründung und die Wege, die die eigenständige Signalmeldung ersetzt haben", https://doi.org/10.5281/zenodo.25118179
```

Related work: `https://doi.org/10.5281/zenodo.25118179` · relation: *Is original form of*

### German edition · `de/2026-12_wp23-eudravigilance-monitoring-mahs_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             EudraVigilance-Monitoring durch Zulassungsinhaber: Signalmanagement nach der DVO (EU) 2025/1466 und GVP-Modul IX Rev. 2: risikobasierte Häufigkeit, dokumentierte Begründung und die Wege, die die eigenständige Signalmeldung ersetzt haben
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          EudraVigilance; Signalmanagement; GVP-Modul IX; EVDAS; PSUR; Emerging Safety Issue; DVO (EU) 2025/1466; Pharmakovigilanz
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Die Durchführungsverordnung (EU) 2025/1466 hat das Pilotprojekt zur Signalerkennung in EudraVigilance durch Zulassungsinhaber beendet. Seit dem 12. August 2025 muss jeder Zulassungsinhaber mit einem im EWR zugelassenen Arzneimittel EudraVigilance-Daten überwachen und zusammen mit seinen anderen Datenquellen nutzen, und die eigenständige Signalmeldung ist entfallen. GVP-Modul IX Rev. 2, in Kraft seit dem 26. November 2026, beschreibt das Wie. Dieses Whitepaper erläutert den Zeitablauf und die geänderten Art. 18 bis 21 der Durchführungsverordnung (EU) Nr. 520/2012, die Zugriffsstufen auf EudraVigilance-Daten, zwei Modelle für deren Nutzung bei Signalerkennung, -validierung und -bewertung, ein gestuftes, dokumentiertes Vorgehen für eine risikogerechte Überwachungshäufigkeit, die Kommunikationswege für validierte Signale (Emerging Safety Issue, Änderungsanzeige und PSUR) mit ihren Fristen, die zu ändernden Dokumente und die zu erwartenden Fragen von Inspektoren. Den Abschluss bilden ein Selbstcheck mit zwölf Fragen und ein 90-Tage-Plan.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 23, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Monitoring EudraVigilance as a Marketing Authorisation Holder: Signal management after Implementing Regulation (EU) 2025/1466 and GVP Module IX Rev. 2: risk-based frequency, documented rationale and the routes that replaced the standalone signal notification", https://doi.org/10.5281/zenodo.25118177; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25118177` · relation: *Is variant form of*

---

## White Paper 24: Setting the Risk in Risk-Based Pharmacovigilance Audits

### English edition · `en/2026-12_wp24-risk-based-pv-audit-risk-assessment_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Setting the Risk in Risk-Based Pharmacovigilance Audits: A scoring method that turns the audit universe into frequency, scope, sample size and audit days, documented the way GVP Module IV and Article 13 of Implementing Regulation (EU) No 520/2012 expect
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance audit; risk-based audit; GVP Module IV; audit programme; risk assessment; audit universe; sampling; Implementing Regulation (EU) 2025/1466
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Risk-based pharmacovigilance audit programmes depend on a documented risk assessment that explains why each area is audited when it is. GVP Module IV requires that assessment at strategic, tactical and operational level but leaves the method to the marketing authorisation holder. Since 12 February 2026, Article 13 of Implementing Regulation (EU) No 520/2012, as amended by Implementing Regulation (EU) 2025/1466, requires the audits to cover all pharmacovigilance activities for a defined period and every subcontracted third party to be audited taking into account the risk of the subcontracted activity. This white paper sets out a complete, auditable method: an audit universe built from the PSMF, the contract register and the system inventory; impact scored from 1 to 4 against fixed anchors; likelihood from six factors that follow the risk factors listed in GVP Module IV; a risk score from 1 to 16 with four bands; an adjustment for detectability, which GVP Module IV includes in its definition of risk; six mandatory rules; and the translation of each band into audit frequency, audit type, zero-deviation sample sizes and audit days. A worked example with twelve entries derives an annual programme. Three flowcharts, a twelve-question self-check and a six-week implementation plan complete the paper.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 24, Version 1.0). German edition: "Das Risiko in risikobasierten PV-Audits festlegen: Eine Bewertungsmethode, die das Audit-Universum in Häufigkeit, Umfang, Stichprobe und Audittage übersetzt, dokumentiert so, wie GVP-Modul IV und Art. 13 der Durchführungsverordnung (EU) Nr. 520/2012 es erwarten", https://doi.org/10.5281/zenodo.25119962
```

Related work: `https://doi.org/10.5281/zenodo.25119962` · relation: *Is original form of*

### German edition · `de/2026-12_wp24-risk-based-pv-audit-risk-assessment_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Das Risiko in risikobasierten PV-Audits festlegen: Eine Bewertungsmethode, die das Audit-Universum in Häufigkeit, Umfang, Stichprobe und Audittage übersetzt, dokumentiert so, wie GVP-Modul IV und Art. 13 der Durchführungsverordnung (EU) Nr. 520/2012 es erwarten
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz-Audit; risikobasiertes Audit; GVP-Modul IV; Auditprogramm; Risikobewertung; Audit-Universum; Stichprobe; Durchführungsverordnung (EU) 2025/1466
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Risikobasierte Pharmakovigilanz-Auditprogramme hängen an einer dokumentierten Risikobewertung, die erklärt, warum jeder Bereich dann auditiert wird, wann er auditiert wird. GVP-Modul IV verlangt diese Bewertung auf strategischer, taktischer und operativer Ebene, überlässt die Methode aber dem Zulassungsinhaber. Seit dem 12. Februar 2026 verlangt Art. 13 der Durchführungsverordnung (EU) Nr. 520/2012 in der durch die Durchführungsverordnung (EU) 2025/1466 geänderten Fassung, dass die Audits alle Pharmakovigilanz-Tätigkeiten in einem festgelegten Zeitraum abdecken und jeder beauftragte Dritte unter Berücksichtigung des Risikos der übertragenen Tätigkeit auditiert wird. Dieses Whitepaper beschreibt eine vollständige, prüfbare Methode: ein Audit-Universum aus PSMF, Vertragsregister und Systeminventar, eine Auswirkung von 1 bis 4 nach festen Ankern, eine Wahrscheinlichkeit aus sechs Faktoren nach den Risikofaktoren von GVP-Modul IV, einen Risikowert von 1 bis 16 mit vier Stufen, eine Anpassung um die Entdeckbarkeit, die GVP-Modul IV in seine Risikodefinition aufnimmt, sechs Pflichtregeln und die Übersetzung jeder Stufe in Audithäufigkeit, Auditart, Stichproben ohne zulässige Abweichung und Audittage. Ein Rechenbeispiel mit zwölf Einträgen leitet ein Jahresprogramm ab. Drei Flussdiagramme, ein Selbstcheck mit zwölf Fragen und ein Sechs-Wochen-Plan ergänzen das Whitepaper.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 24, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Setting the Risk in Risk-Based Pharmacovigilance Audits: A scoring method that turns the audit universe into frequency, scope, sample size and audit days, documented the way GVP Module IV and Article 13 of Implementing Regulation (EU) No 520/2012 expect", https://doi.org/10.5281/zenodo.25119957; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25119957` · relation: *Is variant form of*

---

## White Paper 25: Archiving Pharmacovigilance Records

### English edition · `en/2026-12_wp25-archiving-pharmacovigilance-records_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Archiving Pharmacovigilance Records: A practical guide in seven steps: what to keep and for how long, how to prepare, store and retrieve it, and how to destroy it lawfully under the GDPR
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; archiving; record management; retention periods; GVP Module I; PDF/A; GDPR; inspection readiness
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Article 12 of Implementing Regulation (EU) No 520/2012 requires marketing authorisation holders to run a record management system that keeps every pharmacovigilance document retrievable and makes the investigation of safety concerns, its timelines and the decisions taken traceable, for at least ten years after a marketing authorisation has ceased and at least five years after the pharmacovigilance system has been formally terminated. GVP Module I adds protection from destruction during the retention period and a written record management policy, while the GDPR limits how long identifiable personal data may be kept. This white paper is a practical guide in seven steps: deciding what goes into the archive and for how long, with a retention table that separates legal requirements from recommendations; assigning owners and closure criteria; preparing records so that they can be understood without their author, including source documents held by affiliates and partners, the reasons behind decisions and the metadata of AI-assisted cases; choosing durable formats such as validated PDF/A and handling scanning, substitute scanning and electronic signatures; storing, protecting and controlling access to paper and digital archives; managing archive service providers; and destroying records lawfully, including pseudonymisation, DIN 66399 shredding and deletion from backups. It closes with what inspectors look at, an outline for an archiving SOP and a twelve-question self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 25, Version 1.0). German edition: "Archivierung von Pharmakovigilanz-Unterlagen: Eine Praxisanleitung in sieben Schritten: was wie lange aufbewahrt wird, wie man es vorbereitet, lagert und wiederfindet und wie man es DSGVO-konform vernichtet", https://doi.org/10.5281/zenodo.25121956
```

Related work: `https://doi.org/10.5281/zenodo.25121956` · relation: *Is original form of*

### German edition · `de/2026-12_wp25-archiving-pharmacovigilance-records_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Archivierung von Pharmakovigilanz-Unterlagen: Eine Praxisanleitung in sieben Schritten: was wie lange aufbewahrt wird, wie man es vorbereitet, lagert und wiederfindet und wie man es DSGVO-konform vernichtet
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Archivierung; Record Management; Aufbewahrungsfristen; GVP-Modul I; PDF/A; DSGVO; Inspektionsbereitschaft
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Art. 12 der Durchführungsverordnung (EU) Nr. 520/2012 verlangt von Zulassungsinhabern ein System zur Verwaltung der Aufzeichnungen, das jedes Pharmakovigilanz-Dokument abrufbar hält und die Untersuchung von Sicherheitsbedenken, ihre zeitliche Abfolge und die getroffenen Entscheidungen nachvollziehbar macht, mindestens zehn Jahre über das Ende einer Zulassung und mindestens fünf Jahre über die formelle Einstellung des Pharmakovigilanz-Systems hinaus. GVP-Modul I ergänzt den Schutz vor Vernichtung während der Aufbewahrungsfrist und eine schriftliche Record-Management-Policy, während die DSGVO begrenzt, wie lange identifizierbare personenbezogene Daten gespeichert werden dürfen. Dieses Whitepaper ist eine Praxisanleitung in sieben Schritten: festlegen, was wie lange ins Archiv kommt, mit einer Fristentabelle, die gesetzliche Pflichten und Empfehlungen trennt; Verantwortliche und Abschlusskriterien benennen; Unterlagen so vorbereiten, dass sie ohne ihren Verfasser verständlich sind, einschließlich Quelldokumenten bei Niederlassungen und Partnern, der Gründe für Entscheidungen und der Metadaten KI-gestützter Fälle; langlebige Formate wie validiertes PDF/A wählen und Scannen, ersetzendes Scannen und elektronische Signaturen handhaben; Papier- und Digitalarchive lagern, schützen und Zugriffe steuern; Archivdienstleister führen; und rechtmäßig vernichten, einschließlich Pseudonymisierung, Aktenvernichtung nach DIN 66399 und Löschung aus Backups. Am Ende stehen der Blick der Inspektion, eine Gliederung für die Archivierungs-SOP und ein Selbstcheck mit zwölf Fragen.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 25, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Archiving Pharmacovigilance Records: A practical guide in seven steps: what to keep and for how long, how to prepare, store and retrieve it, and how to destroy it lawfully under the GDPR", https://doi.org/10.5281/zenodo.25121954; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25121954` · relation: *Is variant form of*

---

## White Paper 26: ICH E2D(R1) in Practice

### English edition · `en/2026-12_wp26-ich-e2d-r1-in-practice_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             ICH E2D(R1) in Practice: Spontaneous or solicited, patient support programmes, social media, literature and day zero: what the revised ICSR guideline changes for marketing authorisation holders in the EU, applicable since 18 September 2026
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; ICH E2D(R1); ICSR; solicited reports; patient support programmes; digital media; GVP Module VI; day zero
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
For twenty years the 2003 ICH E2D guideline decided how a company classified a post-approval report: spontaneous or solicited, valid or not, and when the clock started. Patient support programmes, social listening, apps and studies on health-record data came later. ICH E2D(R1) closes that gap; in the EU it took effect on 18 March 2026 and has applied in full since 18 September 2026. This paper explains the five changes that matter in daily work: the organised data collection system (ODCS) as the test for solicited reports, with written documentation for ODCS that run without a protocol; patient support programmes defined by two-way communication; digital platforms under or outside the MAH's responsibility; the split between primary data collection and secondary use of data in non-interventional studies; and clearer literature rules. It adds a decision tree, an ODCS documentation template, a PSP classification table, day-zero rules per source, a self-check and a 60-day catch-up plan.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 26, Version 1.0). German edition: "ICH E2D(R1) in der Praxis: Spontan oder solicited, Patientenunterstützungsprogramme, Social Media, Literatur und Day Zero: was die revidierte ICSR-Leitlinie für Zulassungsinhaber in der EU ändert, anwendbar seit 18. September 2026", https://doi.org/10.5281/zenodo.25126799
```

Related work: `https://doi.org/10.5281/zenodo.25126799` · relation: *Is original form of*

### German edition · `de/2026-12_wp26-ich-e2d-r1-in-practice_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             ICH E2D(R1) in der Praxis: Spontan oder solicited, Patientenunterstützungsprogramme, Social Media, Literatur und Day Zero: was die revidierte ICSR-Leitlinie für Zulassungsinhaber in der EU ändert, anwendbar seit 18. September 2026
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; ICH E2D(R1); ICSR; Solicited Reports; Patientenunterstützungsprogramme; digitale Medien; GVP-Modul VI; Day Zero
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Zwanzig Jahre lang entschied die ICH-E2D-Leitlinie von 2003, wie ein Unternehmen eine Meldung nach der Zulassung einordnet: spontan oder solicited, gültig oder nicht, und wann die Uhr läuft. Patientenprogramme, Social Listening, Apps und Studien mit Gesundheitsdaten kamen später. ICH E2D(R1) schließt diese Lücke; in der EU gilt sie seit 18. März 2026 und nach sechs Monaten Übergang seit 18. September 2026 vollständig. Das Whitepaper erklärt die fünf Änderungen, die im Alltag zählen: das organisierte Datenerhebungssystem (ODCS) als Prüfstein für solicited Reports, mit schriftlicher Dokumentation für ODCS ohne Protokoll; Patientenunterstützungsprogramme, definiert durch wechselseitige Kommunikation; digitale Plattformen in oder außerhalb der Verantwortung des ZI; die Trennung von Primärerhebung und Sekundärnutzung in nichtinterventionellen Studien; und klarere Regeln zur Literatur. Dazu kommen ein Entscheidungsbaum, eine ODCS-Vorlage, eine PSP-Einstufung, Day-Zero-Regeln je Quelle, ein Selbstcheck und ein 60-Tage-Plan.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 26, Version 1.0). Deutsche Fassung der englischen Originalausgabe "ICH E2D(R1) in Practice: Spontaneous or solicited, patient support programmes, social media, literature and day zero: what the revised ICSR guideline changes for marketing authorisation holders in the EU, applicable since 18 September 2026", https://doi.org/10.5281/zenodo.25126797; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25126797` · relation: *Is variant form of*

---

## White Paper 27: ICSR Reporting Deadlines in the EU, UK, US and Switzerland

### English edition · `en/2026-12_wp27-icsr-reporting-deadlines_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             ICSR Reporting Deadlines in the EU, UK, US and Switzerland: One comparison for marketed products and clinical-trial SUSARs: what to report, to whom, within how many days, and when day zero starts
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; ICSR; reporting timelines; SUSAR; EU; United Kingdom; United States; Switzerland
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Fifteen days is the deadline every PV team knows, and the source of more compliance gaps than any other, because four regulators use it for different things. The EU counts 15 days for every serious case worldwide and 90 days for non-serious EEA cases. The US counts 15 days only for serious and unexpected cases; the rest goes into quarterly or annual periodic reports. The UK follows the EU pattern for UK cases and adds serious non-UK cases, with the EMA as a second recipient for many products since the Windsor Framework. Switzerland counts 15 days for serious Swiss cases and 60 days for non-serious Swiss cases that are not yet known; foreign cases are summarised as safety signals. Clinical-trial SUSARs follow 7 and 15 days everywhere. The paper gives a master table, one section per jurisdiction, the SUSAR table, day-zero rules, an internal 15-day budget, partner timelines and the eight mistakes that most often cause late reports.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 27, Version 1.0). German edition: "ICSR-Meldefristen in der EU, im Vereinigten Königreich, in den USA und in der Schweiz: Ein Vergleich für zugelassene Arzneimittel und SUSARs aus klinischen Prüfungen: was zu melden ist, an wen, in wie vielen Tagen und wann Day Zero beginnt", https://doi.org/10.5281/zenodo.25126805
```

Related work: `https://doi.org/10.5281/zenodo.25126805` · relation: *Is original form of*

### German edition · `de/2026-12_wp27-icsr-reporting-deadlines_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             ICSR-Meldefristen in der EU, im Vereinigten Königreich, in den USA und in der Schweiz: Ein Vergleich für zugelassene Arzneimittel und SUSARs aus klinischen Prüfungen: was zu melden ist, an wen, in wie vielen Tagen und wann Day Zero beginnt
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; ICSR; Meldefristen; SUSAR; EU; Vereinigtes Königreich; USA; Schweiz
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Fünfzehn Tage kennt jedes PV-Team, und gerade diese Frist erzeugt die meisten Compliance-Lücken, weil vier Behörden sie für Verschiedenes nutzen. Die EU zählt 15 Tage für jeden schwerwiegenden Fall weltweit und 90 Tage für nicht schwerwiegende Fälle aus dem EWR. Die USA zählen 15 Tage nur für schwerwiegende und unerwartete Fälle; der Rest geht in vierteljährliche oder jährliche periodische Berichte. Das Vereinigte Königreich folgt für UK-Fälle dem EU-Muster und ergänzt schwerwiegende Nicht-UK-Fälle, seit dem Windsor-Rahmen für viele Produkte mit der EMA als zweitem Empfänger. Die Schweiz zählt 15 Tage für schwerwiegende Schweizer Fälle und 60 Tage für nicht schwerwiegende, noch nicht bekannte Schweizer Fälle; Auslandsfälle gehen als Sicherheitssignale ein. SUSARs aus klinischen Prüfungen folgen überall 7 und 15 Tagen. Das Whitepaper bietet eine Gesamttabelle, je einen Abschnitt pro Rechtsraum, die SUSAR-Tabelle, Day-Zero-Regeln, ein internes 15-Tage-Budget, Partnerfristen und die acht häufigsten Ursachen verspäteter Meldungen.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 27, Version 1.0). Deutsche Fassung der englischen Originalausgabe "ICSR Reporting Deadlines in the EU, UK, US and Switzerland: One comparison for marketed products and clinical-trial SUSARs: what to report, to whom, within how many days, and when day zero starts", https://doi.org/10.5281/zenodo.25126803; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25126803` · relation: *Is variant form of*

---

## White Paper 28: ICH M14 in Practice: Safety Studies with Real-World Data

### English edition · `en/2026-12_wp28-ich-m14-real-world-data_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             ICH M14 in Practice: Safety Studies with Real-World Data: From research question to fit-for-use data, design, bias control and reporting: what the first harmonised guideline on non-interventional safety studies expects, in effect in the EU since 18 March 2026
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; ICH M14; real-world data; PASS; pharmacoepidemiology; non-interventional studies; bias; GVP Module VIII
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
When a safety concern needs more than spontaneous reports, the answer is often a study in health records, claims or registries. Until 2026 every region had its own guidance, and protocols written for one regulator were questioned by the next. ICH M14 is the first harmonised guideline for such studies; it took effect in the EU on 18 March 2026. It prescribes a way of thinking rather than a design: answer the research question, not fit a data source. Around that sits a ten-step framework, a structured research question such as PICOTS, a feasibility assessment in at least two phases that tests whether data are fit for use, explicit design choices, a written plan against bias and confounding, validation of key variables and inspectable documentation. This paper translates M14 for PV teams: what a PASS protocol must show, what to ask a CRO, which study events become ICSRs and what PRAC will ask, with a protocol checklist and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 28, Version 1.0). German edition: "ICH M14 in der Praxis: Sicherheitsstudien mit Real-World-Daten: Von der Forschungsfrage über geeignete Daten, Design und Bias-Kontrolle bis zur Berichterstattung: was die erste harmonisierte Leitlinie zu nichtinterventionellen Sicherheitsstudien erwartet, in der EU in Kraft seit 18. März 2026", https://doi.org/10.5281/zenodo.25126809
```

Related work: `https://doi.org/10.5281/zenodo.25126809` · relation: *Is original form of*

### German edition · `de/2026-12_wp28-ich-m14-real-world-data_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             ICH M14 in der Praxis: Sicherheitsstudien mit Real-World-Daten: Von der Forschungsfrage über geeignete Daten, Design und Bias-Kontrolle bis zur Berichterstattung: was die erste harmonisierte Leitlinie zu nichtinterventionellen Sicherheitsstudien erwartet, in der EU in Kraft seit 18. März 2026
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; ICH M14; Real-World-Daten; PASS; Pharmakoepidemiologie; nichtinterventionelle Studien; Bias; GVP-Modul VIII
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Braucht ein Sicherheitsbedenken mehr als Spontanmeldungen, lautet die Antwort oft: eine Studie mit Patientenakten, Abrechnungsdaten oder Registern. Bis 2026 hatte jede Region eigene Vorgaben, und Protokolle für eine Behörde wurden von der nächsten infrage gestellt. ICH M14 ist die erste harmonisierte Leitlinie für solche Studien und gilt in der EU seit 18. März 2026. Sie schreibt kein Design vor, sondern eine Denkweise: Die Studie beantwortet die Forschungsfrage, sie passt sich nicht einer Datenquelle an. Darum herum stehen ein Rahmen aus zehn Schritten, eine strukturierte Forschungsfrage etwa nach PICOTS, eine Machbarkeitsprüfung in mindestens zwei Phasen, die prüft, ob die Daten geeignet sind, ausdrückliche Designentscheidungen, ein schriftlicher Plan gegen Bias und Confounding, die Validierung zentraler Variablen und eine prüfbare Dokumentation. Das Whitepaper übersetzt M14 für PV-Teams: was ein PASS-Protokoll zeigen muss, was man eine CRO fragt, welche Ereignisse ICSRs werden und was der PRAC fragt, mit Protokoll-Checkliste und Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 28, Version 1.0). Deutsche Fassung der englischen Originalausgabe "ICH M14 in Practice: Safety Studies with Real-World Data: From research question to fit-for-use data, design, bias control and reporting: what the first harmonised guideline on non-interventional safety studies expects, in effect in the EU since 18 March 2026", https://doi.org/10.5281/zenodo.25126807; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25126807` · relation: *Is variant form of*

---

## White Paper 29: Pregnancy and Breastfeeding in Pharmacovigilance

### English edition · `en/2026-12_wp29-pregnancy-breastfeeding-gvp-p-iii_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pregnancy and Breastfeeding in Pharmacovigilance: GVP P.III in practice (in effect since 9 February 2026) and Module XVI Addendum I on embryo-fetal risks: case handling, ICSR rules, follow-up, PSUR tables, signals, studies and pregnancy prevention programmes
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; pregnancy; breastfeeding; GVP P.III; pregnancy prevention programme; embryo-fetal risk; ICSR; PSUR
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Pregnancy cases often arrive without an adverse reaction, may concern two or more patients and can take a year to resolve. Since 9 February 2026 the EU rules for them sit in one chapter, GVP P.III, and since 29 August 2025 Module XVI Addendum I sets out risk minimisation for products with embryo-fetal risks, up to a pregnancy prevention programme. P.III fixes the terms, confirms that every congenital anomaly is serious and that an exposure with a normal outcome is not an ICSR unless the MA or RMP requires it, and sets coding rules for pregnancy and breastfeeding. It recommends follow-up at birth, at three months and in specific cases at twelve months, a standard questionnaire, a fixed PSUR outcome table and the EudraVigilance pregnancy algorithm for signal detection. This paper turns both documents into working rules with three figures, fifteen tables, a role split and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 29, Version 1.0). German edition: "Schwangerschaft und Stillzeit in der Pharmakovigilanz: GVP P.III in der Praxis (in Kraft seit 9. Februar 2026) und Modul XVI Addendum I zu embryofetalen Risiken: Fallbearbeitung, ICSR-Regeln, Nachverfolgung, PSUR-Tabellen, Signale, Studien und Schwangerschaftsverhütungsprogramme", https://doi.org/10.5281/zenodo.25126813
```

Related work: `https://doi.org/10.5281/zenodo.25126813` · relation: *Is original form of*

### German edition · `de/2026-12_wp29-pregnancy-breastfeeding-gvp-p-iii_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Schwangerschaft und Stillzeit in der Pharmakovigilanz: GVP P.III in der Praxis (in Kraft seit 9. Februar 2026) und Modul XVI Addendum I zu embryofetalen Risiken: Fallbearbeitung, ICSR-Regeln, Nachverfolgung, PSUR-Tabellen, Signale, Studien und Schwangerschaftsverhütungsprogramme
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Schwangerschaft; Stillzeit; GVP P.III; Schwangerschaftsverhütungsprogramm; embryofetales Risiko; ICSR; PSUR
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Schwangerschaftsfälle kommen oft ohne Nebenwirkung, betreffen mitunter zwei oder mehr Patienten und brauchen bis zur Klärung ein Jahr. Seit 9. Februar 2026 stehen die EU-Regeln dafür in einem Kapitel, GVP P.III, und seit 29. August 2025 beschreibt Modul XVI Addendum I die Risikominimierung bei embryofetalen Risiken bis hin zum Schwangerschaftsverhütungsprogramm. P.III legt die Begriffe fest, bestätigt, dass jede angeborene Fehlbildung schwerwiegend ist und eine Exposition mit normalem Ausgang kein ICSR ist, außer Zulassung oder RMP verlangen es, und regelt die Kodierung für Schwangerschaft und Stillzeit. Es empfiehlt Nachverfolgung bei der Geburt, nach drei Monaten und in besonderen Fällen nach zwölf Monaten, einen Standardfragebogen, eine feste PSUR-Tabelle und den Schwangerschafts-Algorithmus in EudraVigilance für die Signalerkennung. Das Whitepaper macht daraus Arbeitsregeln mit drei Abbildungen, fünfzehn Tabellen, einer Rollenverteilung und einem Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 29, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Pregnancy and Breastfeeding in Pharmacovigilance: GVP P.III in practice (in effect since 9 February 2026) and Module XVI Addendum I on embryo-fetal risks: case handling, ICSR rules, follow-up, PSUR tables, signals, studies and pregnancy prevention programmes", https://doi.org/10.5281/zenodo.25126811; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25126811` · relation: *Is variant form of*

---

## White Paper 30: DHPC and Rote-Hand-Brief

### English edition · `en/2026-12_wp30-dhpc-rote-hand-brief_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             DHPC and Rote-Hand-Brief: Direct healthcare professional communications under GVP Module XV: when a letter is needed, who agrees it, how it is translated, sent and measured, and how the German Rote-Hand-Brief, Informationsbrief and Blaue Hand fit in
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; DHPC; Rote-Hand-Brief; safety communication; GVP Module XV; risk minimisation; BfArM; PEI
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
A direct healthcare professional communication (DHPC) is the safety tool that reaches the individual doctor or pharmacist directly; in Germany it carries the red hand. GVP Module XV sets the rules. A DHPC should be sent when immediate action is needed, such as a suspension, a new contraindication, a dose change or a supply problem that harms care, and should be considered for new major warnings, new or changed risks, lower efficacy or risks still under assessment. Content and communication plan are agreed with the EMA, the reference member state or the national authorities before sending. The MAH allows at least two working days for comments, gets translations reviewed within four to five working days, sends on the agreed date and reports how many professionals received it. This paper covers the process, the Annex II templates, several MAHs sharing one letter, the German Rote-Hand-Brief, Informationsbrief and Blaue Hand, metrics, common mistakes and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 30, Version 1.0). German edition: "Rote-Hand-Brief und DHPC: Direkte Information der Fachkreise nach GVP-Modul XV: wann ein Brief nötig ist, wer ihn abstimmt, wie er übersetzt, versandt und bewertet wird, und wo Rote-Hand-Brief, Informationsbrief und Blaue Hand ihren Platz haben", https://doi.org/10.5281/zenodo.25126821
```

Related work: `https://doi.org/10.5281/zenodo.25126821` · relation: *Is original form of*

### German edition · `de/2026-12_wp30-dhpc-rote-hand-brief_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Rote-Hand-Brief und DHPC: Direkte Information der Fachkreise nach GVP-Modul XV: wann ein Brief nötig ist, wer ihn abstimmt, wie er übersetzt, versandt und bewertet wird, und wo Rote-Hand-Brief, Informationsbrief und Blaue Hand ihren Platz haben
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; DHPC; Rote-Hand-Brief; Sicherheitskommunikation; GVP-Modul XV; Risikominimierung; BfArM; PEI
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Der Rote-Hand-Brief, international DHPC, ist das Sicherheitswerkzeug, das die einzelne Ärztin oder den einzelnen Apotheker direkt erreicht. GVP-Modul XV setzt die Regeln. Ein DHPC soll versandt werden, wenn sofortiges Handeln nötig ist, etwa bei Ruhen der Zulassung, neuer Kontraindikation, Dosisänderung oder einem Lieferproblem, das der Versorgung schadet, und er soll erwogen werden bei neuen wichtigen Warnhinweisen, neuen oder veränderten Risiken, geringerer Wirksamkeit oder Risiken in laufender Bewertung. Inhalt und Kommunikationsplan werden vor dem Versand mit EMA, Referenzmitgliedstaat oder nationalen Behörden abgestimmt. Der ZI lässt mindestens zwei Arbeitstage für Kommentare, lässt Übersetzungen in vier bis fünf Arbeitstagen prüfen, versendet zum vereinbarten Termin und meldet die Zahl der Empfänger. Das Whitepaper behandelt Verfahren, Vorlagen aus Annex II, gemeinsame Briefe mehrerer ZI, Rote-Hand-Brief, Informationsbrief und Blaue Hand, Kennzahlen, typische Fehler und einen Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 30, Version 1.0). Deutsche Fassung der englischen Originalausgabe "DHPC and Rote-Hand-Brief: Direct healthcare professional communications under GVP Module XV: when a letter is needed, who agrees it, how it is translated, sent and measured, and how the German Rote-Hand-Brief, Informationsbrief and Blaue Hand fit in", https://doi.org/10.5281/zenodo.25126815; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25126815` · relation: *Is variant form of*

---

## White Paper 31: Pharmacovigilance KPIs

### English edition · `en/2026-12_wp31-pharmacovigilance-kpis_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pharmacovigilance KPIs: A catalogue of 40 performance indicators for the pharmacovigilance system, with formulas, data sources, proposed targets and the escalation logic that EU inspectors expect to see in the PSMF
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; KPI; performance indicators; PSMF; GVP Module I; quality system; compliance; inspection readiness
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Every PSMF must list performance indicators and their results, but inspectors often find indicators that measure activity, percentages without a denominator and red figures without corrective action. Under Implementing Regulation 520/2012, indicators may be used to monitor PV performance continuously, and their list and actual results belong in the PSMF annex, with targets described and explained. As a minimum the PSMF shows 15-day and 90-day ICSR timeliness over the past year, submission quality, PSUR timeliness, tracking of safety variations and adherence to RMP commitments. This paper gives a working catalogue of 40 KPIs in five process groups, each with formula, data source and proposed target, a ten-field KPI passport, an escalation logic for misses, the PSMF content, the eight most common mistakes and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 31, Version 1.0). German edition: "Kennzahlen in der Pharmakovigilanz: Ein Katalog von 40 Leistungsindikatoren für das Pharmakovigilanz-System, mit Formeln, Datenquellen, vorgeschlagenen Zielwerten und der Eskalationslogik, die EU-Inspektoren im PSMF sehen wollen", https://doi.org/10.5281/zenodo.25126825
```

Related work: `https://doi.org/10.5281/zenodo.25126825` · relation: *Is original form of*

### German edition · `de/2026-12_wp31-pharmacovigilance-kpis_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Kennzahlen in der Pharmakovigilanz: Ein Katalog von 40 Leistungsindikatoren für das Pharmakovigilanz-System, mit Formeln, Datenquellen, vorgeschlagenen Zielwerten und der Eskalationslogik, die EU-Inspektoren im PSMF sehen wollen
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Kennzahlen; Leistungsindikatoren; PSMF; GVP-Modul I; Qualitätssystem; Compliance; Inspektionsbereitschaft
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Jedes PSMF muss Leistungsindikatoren und ihre Ergebnisse auflisten, doch Inspektoren finden oft Kennzahlen, die Aktivität messen, Prozentwerte ohne Nenner und rote Zahlen ohne Korrekturmaßnahme. Nach der DVO 520/2012 können Indikatoren die PV-Leistung laufend überwachen, und ihre Liste und tatsächlichen Ergebnisse gehören in den PSMF-Anhang, mit beschriebenen und begründeten Zielwerten. Mindestens zeigt das PSMF die Fristtreue der 15- und 90-Tage-ICSRs im vergangenen Jahr, die Qualität der Einreichungen, die PSUR-Fristtreue, die Nachverfolgung sicherheitsbezogener Änderungen und die Einhaltung der RMP-Verpflichtungen. Das Whitepaper liefert einen Arbeitskatalog mit 40 Kennzahlen in fünf Prozessgruppen, jeweils mit Formel, Datenquelle und vorgeschlagenem Ziel, einen Kennzahlen-Steckbrief mit zehn Feldern, eine Eskalationslogik, den PSMF-Inhalt, die acht häufigsten Fehler und einen Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 31, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Pharmacovigilance KPIs: A catalogue of 40 performance indicators for the pharmacovigilance system, with formulas, data sources, proposed targets and the escalation logic that EU inspectors expect to see in the PSMF", https://doi.org/10.5281/zenodo.25126823; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25126823` · relation: *Is variant form of*

---

## White Paper 32: The Stufenplanbeauftragter in Practice

### English edition · `en/2026-12_wp32-stufenplanbeauftragter_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             The Stufenplanbeauftragter in Practice: Duties under section 63a of the German Medicinal Products Act and section 19 AMWHV, the interface with the EU QPPV, deputies and notification, and a 30-day plan for a new appointee
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; Stufenplanbeauftragter; AMG; Germany; EU QPPV; quality defects; recall; inspection readiness
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Germany adds a second, national role with duties of its own next to the EU QPPV: the Stufenplanbeauftragter under section 63a AMG. This person collects and assesses reports of drug risks, coordinates the necessary measures and is responsible for the notification duties that concern drug risks. The role reaches further than EU pharmacovigilance: it covers quality defects, complaints, falsification and recalls with a risk to patients. This paper sets out the legal basis, the daily tasks, three operating models with the EU QPPV, the interfaces with the qualified person and the Informationsbeauftragter, deputies and notification of the person, the most common inspection findings, a twelve-question self-check and a 30-day plan for a new appointee.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 32, Version 1.0). German edition: "Der Stufenplanbeauftragte in der Praxis: Pflichten nach § 63a AMG und § 19 AMWHV, Zusammenspiel mit der EU-QPPV, Vertretung und Mitteilung sowie ein 30-Tage-Plan für neu Bestellte", https://doi.org/10.5281/zenodo.25133357
```

Related work: `https://doi.org/10.5281/zenodo.25133357` · relation: *Is original form of*

### German edition · `de/2026-12_wp32-stufenplanbeauftragter_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Der Stufenplanbeauftragte in der Praxis: Pflichten nach § 63a AMG und § 19 AMWHV, Zusammenspiel mit der EU-QPPV, Vertretung und Mitteilung sowie ein 30-Tage-Plan für neu Bestellte
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Stufenplanbeauftragter; AMG; Deutschland; EU-QPPV; Qualitätsmängel; Rückruf; Inspektionsbereitschaft
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Deutschland ergänzt die EU-QPPV um eine zweite, nationale Rolle mit eigenen Pflichten: den Stufenplanbeauftragten nach § 63a AMG. Er sammelt und bewertet Meldungen über Arzneimittelrisiken, koordiniert die notwendigen Maßnahmen und ist für die Anzeigepflichten verantwortlich, die Arzneimittelrisiken betreffen. Die Rolle reicht weiter als die EU-Pharmakovigilanz: Sie umfasst Qualitätsmängel, Beanstandungen, Fälschungen und Rückrufe mit Risiko für Patienten. Das Whitepaper beschreibt die Rechtsgrundlage, die täglichen Aufgaben, drei Organisationsmodelle mit der EU-QPPV, die Schnittstellen zur sachkundigen Person und zum Informationsbeauftragten, Vertretung und Mitteilung der Person, die häufigsten Inspektionsfeststellungen, einen Selbstcheck mit zwölf Fragen und einen 30-Tage-Plan für neu Bestellte.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 32, Version 1.0). Deutsche Fassung der englischen Originalausgabe "The Stufenplanbeauftragter in Practice: Duties under section 63a of the German Medicinal Products Act and section 19 AMWHV, the interface with the EU QPPV, deputies and notification, and a 30-day plan for a new appointee", https://doi.org/10.5281/zenodo.25133355; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25133355` · relation: *Is variant form of*

---

## White Paper 33: PSURs and PSUSAs Without Last-Minute Stress

### English edition · `en/2026-12_wp33-psur-psusa-planning_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             PSURs and PSUSAs Without Last-Minute Stress: Planning PBRERs from the EURD list, a 70-day timeline that starts before the data lock point, the PSUSA procedure and its outcomes, and the errors that assessors and inspectors find most often
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; PSUR; PBRER; PSUSA; EURD list; GVP Module VII; PRAC; generics
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Most PSUR problems start with planning. The EURD list fixes the data lock point and the frequency for each active substance, and the MAH has 70 calendar days after the DLP to submit, or 90 days for intervals over 12 months. Teams that start at the DLP are already late. This paper shows how to run PSURs as a planned process: the legal frame and the exemptions for generics and other abridged authorisations, a PSUR calendar driven by the monthly EURD list, an internal timeline that starts 60 days before the DLP, the content that assessors look for, the PSUSA procedure from day 0 to the CHMP opinion or CMDh position, the ten most common errors, a pre-submission checklist for the QPPV sign-off and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 33, Version 1.0). German edition: "PSUR und PSUSA ohne Last-Minute-Stress: PBRER-Planung nach der EURD-Liste, ein 70-Tage-Zeitplan, der vor dem Datenstichtag beginnt, das PSUSA-Verfahren und seine Ergebnisse sowie die Fehler, die Gutachter und Inspektoren am häufigsten finden", https://doi.org/10.5281/zenodo.25133361
```

Related work: `https://doi.org/10.5281/zenodo.25133361` · relation: *Is original form of*

### German edition · `de/2026-12_wp33-psur-psusa-planning_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             PSUR und PSUSA ohne Last-Minute-Stress: PBRER-Planung nach der EURD-Liste, ein 70-Tage-Zeitplan, der vor dem Datenstichtag beginnt, das PSUSA-Verfahren und seine Ergebnisse sowie die Fehler, die Gutachter und Inspektoren am häufigsten finden
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; PSUR; PBRER; PSUSA; EURD-Liste; GVP-Modul VII; PRAC; Generika
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Die meisten PSUR-Probleme beginnen bei der Planung. Die EURD-Liste legt Datenstichtag und Frequenz je Wirkstoff fest, und der Zulassungsinhaber hat 70 Kalendertage nach dem DLP für die Einreichung, bei Intervallen über 12 Monaten 90 Tage. Wer am DLP beginnt, ist schon spät dran. Das Whitepaper zeigt, wie PSURs als geplanter Prozess laufen: der rechtliche Rahmen und die Ausnahmen für Generika und andere verkürzte Zulassungen, ein PSUR-Kalender auf Basis der monatlichen EURD-Liste, ein interner Zeitplan ab 60 Tagen vor dem DLP, die Inhalte, auf die Gutachter achten, das PSUSA-Verfahren von Tag 0 bis zur CHMP-Stellungnahme oder CMDh-Position, die zehn häufigsten Fehler, eine Checkliste für die QPPV-Freigabe und ein Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 33, Version 1.0). Deutsche Fassung der englischen Originalausgabe "PSURs and PSUSAs Without Last-Minute Stress: Planning PBRERs from the EURD list, a 70-day timeline that starts before the data lock point, the PSUSA procedure and its outcomes, and the errors that assessors and inspectors find most often", https://doi.org/10.5281/zenodo.25133359; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25133359` · relation: *Is variant form of*

---

## White Paper 34: RMP Compact: Additional Risk Minimisation and How to Prove It Works

### English edition · `en/2026-12_wp34-rmp-additional-risk-minimisation_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             RMP Compact: Additional Risk Minimisation and How to Prove It Works: When an EU risk management plan needs additional risk minimisation measures, how to choose the tool under GVP Module XVI Rev 3, and how to measure dissemination, knowledge, behaviour and health outcomes
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; risk management plan; additional risk minimisation; GVP Module XVI; GVP Module V; effectiveness evaluation; PASS; educational material
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Additional risk minimisation measures are justified when a specific, important risk can be reduced by a specific action of a healthcare professional or patient, and routine measures alone will not make that action happen. GVP Module XVI Rev 3 separates educational and safety advice tools from risk minimisation control tools and describes how a measure works as a pathway from dissemination to knowledge, behaviour and health outcome. This paper explains the EU RMP in brief, the list of safety concerns, five questions to decide whether an additional measure is needed, the tools and when they fit, what to measure at each level of the pathway, practical rules for an evaluation plan, how to adapt or end a measure, common weaknesses and an RMP review checklist.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 34, Version 1.0). German edition: "RMP kompakt: Zusätzliche Risikominimierung und wie man ihre Wirksamkeit belegt: Wann ein EU-Risikomanagementplan zusätzliche Maßnahmen zur Risikominimierung braucht, wie man das Instrument nach GVP-Modul XVI Rev 3 wählt und wie man Verbreitung, Wissen, Verhalten und gesundheitliche Ergebnisse misst", https://doi.org/10.5281/zenodo.25133365
```

Related work: `https://doi.org/10.5281/zenodo.25133365` · relation: *Is original form of*

### German edition · `de/2026-12_wp34-rmp-additional-risk-minimisation_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             RMP kompakt: Zusätzliche Risikominimierung und wie man ihre Wirksamkeit belegt: Wann ein EU-Risikomanagementplan zusätzliche Maßnahmen zur Risikominimierung braucht, wie man das Instrument nach GVP-Modul XVI Rev 3 wählt und wie man Verbreitung, Wissen, Verhalten und gesundheitliche Ergebnisse misst
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Risikomanagementplan; zusätzliche Risikominimierung; GVP-Modul XVI; GVP-Modul V; Wirksamkeitsbewertung; PASS; Schulungsmaterial
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Zusätzliche Maßnahmen zur Risikominimierung sind gerechtfertigt, wenn sich ein konkretes, wichtiges Risiko durch eine konkrete Handlung von Fachkreisen oder Patienten verringern lässt und Routinemaßnahmen allein diese Handlung nicht auslösen. GVP-Modul XVI Rev 3 unterscheidet Schulungs- und Sicherheitshinweis-Instrumente von Kontrollinstrumenten und beschreibt die Wirkung einer Maßnahme als Pfad von der Verbreitung über Wissen und Verhalten bis zum gesundheitlichen Ergebnis. Das Whitepaper erklärt den EU-RMP in Kürze, die Liste der Sicherheitsbedenken, fünf Fragen zur Entscheidung über eine zusätzliche Maßnahme, die Instrumente und wann sie passen, was auf jeder Stufe zu messen ist, Regeln für einen Evaluierungsplan, wie man eine Maßnahme anpasst oder beendet, häufige Schwächen und eine RMP-Prüfliste.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 34, Version 1.0). Deutsche Fassung der englischen Originalausgabe "RMP Compact: Additional Risk Minimisation and How to Prove It Works: When an EU risk management plan needs additional risk minimisation measures, how to choose the tool under GVP Module XVI Rev 3, and how to measure dissemination, knowledge, behaviour and health outcomes", https://doi.org/10.5281/zenodo.25133363; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25133363` · relation: *Is variant form of*

---

## White Paper 35: From Audit Finding to Effective CAPA in Pharmacovigilance

### English edition · `en/2026-12_wp35-pv-audit-findings-capa_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             From Audit Finding to Effective CAPA in Pharmacovigilance: Grading findings under GVP Module IV, root cause analysis that goes beyond “human error”, CAPA plans that change controls, effectiveness checks with measurable criteria, and what belongs in the PSMF
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; audit; CAPA; root cause analysis; effectiveness check; GVP Module IV; PSMF; quality system
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
An audit is only as good as what changes afterwards. GVP Module IV asks for graded findings, corrective and preventive actions agreed with management and follow-up, and since February 2026 Implementing Regulation 2025/1466 requires major and critical deviations to be recorded in the PSMF. Yet inspectors keep finding CAPAs that blame human error, retrain and close without evidence that the problem stopped. This paper follows a finding from grading to closure: the GVP IV grades with PV examples, containment before analysis, root cause analysis that reaches systemic causes, a CAPA plan that changes controls, effectiveness criteria for typical PV findings, closure and PSMF update, CAPA KPIs for the QPPV and management, common weaknesses and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 35, Version 1.0). German edition: "Vom Auditbefund zur wirksamen CAPA in der Pharmakovigilanz: Befunde nach GVP-Modul IV einstufen, Ursachenanalyse jenseits von „menschlichem Versagen“, CAPA-Pläne, die Kontrollen ändern, Wirksamkeitsprüfungen mit messbaren Kriterien und was ins PSMF gehört", https://doi.org/10.5281/zenodo.25133371
```

Related work: `https://doi.org/10.5281/zenodo.25133371` · relation: *Is original form of*

### German edition · `de/2026-12_wp35-pv-audit-findings-capa_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Vom Auditbefund zur wirksamen CAPA in der Pharmakovigilanz: Befunde nach GVP-Modul IV einstufen, Ursachenanalyse jenseits von „menschlichem Versagen“, CAPA-Pläne, die Kontrollen ändern, Wirksamkeitsprüfungen mit messbaren Kriterien und was ins PSMF gehört
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Audit; CAPA; Ursachenanalyse; Wirksamkeitsprüfung; GVP-Modul IV; PSMF; Qualitätssystem
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Ein Audit ist nur so gut wie das, was sich danach ändert. GVP-Modul IV verlangt eingestufte Befunde, mit dem Management abgestimmte Korrektur- und Vorbeugemaßnahmen und deren Nachverfolgung, und seit Februar 2026 verlangt die Durchführungsverordnung 2025/1466, schwerwiegende und kritische Abweichungen im PSMF festzuhalten. Dennoch finden Inspektoren immer wieder CAPAs, die menschliches Versagen benennen, nachschulen und ohne Beleg schließen, dass das Problem aufgehört hat. Das Whitepaper begleitet einen Befund von der Einstufung bis zum Abschluss: die Einstufungen nach GVP IV mit PV-Beispielen, Eindämmung vor Analyse, eine Ursachenanalyse bis zu systemischen Ursachen, ein CAPA-Plan, der Kontrollen ändert, Wirksamkeitskriterien für typische PV-Befunde, Abschluss und PSMF-Aktualisierung, CAPA-Kennzahlen für QPPV und Management, häufige Schwächen und ein Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 35, Version 1.0). Deutsche Fassung der englischen Originalausgabe "From Audit Finding to Effective CAPA in Pharmacovigilance: Grading findings under GVP Module IV, root cause analysis that goes beyond “human error”, CAPA plans that change controls, effectiveness checks with measurable criteria, and what belongs in the PSMF", https://doi.org/10.5281/zenodo.25133367; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25133367` · relation: *Is variant form of*

---

## White Paper 36: Signal Management under GVP Module IX Rev. 2

### English edition · `en/2026-12_wp36-signal-management-gvp-ix_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Signal Management under GVP Module IX Rev. 2: From detection to validation, prioritisation, assessment and action, with the evaluation criteria, timelines and records that marketing authorisation holders need since November 2026
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; signal management; GVP Module IX; signal validation; emerging safety issue; EudraVigilance; PRAC; signal detection
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
GVP Module IX Rev 2, in effect since 26 November 2026, ends the standalone signal notification of the EudraVigilance pilot: signals from all sources now run through the MAH's own signal management process. The MAH must detect signals with a documented and justified method, validate them against defined criteria, prioritise them throughout, assess validated signals with all available data and act through one of three routes: an emerging safety issue within 3 working days, a variation within 3 months of completing the assessment for important risks (6 months for other risks), or the PSUR. This paper walks through terms, sources, detection, the three groups of validation criteria, prioritisation, assessment and the routes, PRAC-led signals, quality requirements, internal timelines, common weaknesses and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 36, Version 1.0). German edition: "Signalmanagement nach GVP-Modul IX Rev. 2: Von der Erkennung über Validierung, Priorisierung und Bewertung bis zur Maßnahme, mit den Bewertungskriterien, Fristen und Aufzeichnungen, die Zulassungsinhaber seit November 2026 brauchen", https://doi.org/10.5281/zenodo.25133375
```

Related work: `https://doi.org/10.5281/zenodo.25133375` · relation: *Is original form of*

### German edition · `de/2026-12_wp36-signal-management-gvp-ix_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Signalmanagement nach GVP-Modul IX Rev. 2: Von der Erkennung über Validierung, Priorisierung und Bewertung bis zur Maßnahme, mit den Bewertungskriterien, Fristen und Aufzeichnungen, die Zulassungsinhaber seit November 2026 brauchen
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Signalmanagement; GVP-Modul IX; Signalvalidierung; Emerging Safety Issue; EudraVigilance; PRAC; Signaldetektion
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
GVP-Modul IX Rev 2, in Kraft seit 26. November 2026, beendet die eigenständige Signalmeldung des EudraVigilance-Pilotprojekts: Signale aus allen Quellen laufen nun durch den eigenen Signalmanagement-Prozess des Zulassungsinhabers. Er muss Signale mit einer dokumentierten und begründeten Methode erkennen, anhand festgelegter Kriterien validieren, durchgehend priorisieren, validierte Signale mit allen verfügbaren Daten bewerten und über einen von drei Wegen handeln: ein Emerging Safety Issue binnen 3 Arbeitstagen, eine Änderungsanzeige binnen 3 Monaten nach Abschluss der Bewertung bei wichtigen Risiken (6 Monate bei anderen Risiken) oder den PSUR. Das Whitepaper behandelt Begriffe, Quellen, Erkennung, die drei Gruppen von Validierungskriterien, Priorisierung, Bewertung und die drei Wege, Signale unter Federführung des PRAC, Qualitätsanforderungen, interne Fristen, häufige Schwächen und einen Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 36, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Signal Management under GVP Module IX Rev. 2: From detection to validation, prioritisation, assessment and action, with the evaluation criteria, timelines and records that marketing authorisation holders need since November 2026", https://doi.org/10.5281/zenodo.25133373; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25133373` · relation: *Is variant form of*

---

## White Paper 37: Literature Monitoring in Pharmacovigilance

### English edition · `en/2026-12_wp37-literature-monitoring-gvp-vi_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Literature Monitoring in Pharmacovigilance: Search frequency, databases, local literature, search construction, records and quality control under GVP Module VI, and how the EMA's Medical Literature Monitoring service fits in
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; literature monitoring; GVP Module VI; ICSR; Medical Literature Monitoring; Embase; local literature; search strategy
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
The literature is one of the few PV sources an inspector can check from the outside, which is why literature findings are frequent and easy to prove. MAHs search widely used reference databases such as Medline or Embase at least once a week, cover local journals in countries where they hold an authorisation, and do so from the submission of the marketing authorisation application for as long as the authorisation is active, marketed or not. Searches are built for recall: by active substance, without English-language or publication-type limits, with terms for death, pregnancy, overdose and medication error. This paper turns GVP VI into a search plan: frequency, databases, a local literature matrix, search construction, review and QC, day zero and exclusion criteria, the EMA's Medical Literature Monitoring service, records, vendors, common weaknesses and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 37, Version 1.0). German edition: "Literaturrecherche in der Pharmakovigilanz: Suchfrequenz, Datenbanken, lokale Literatur, Suchaufbau, Aufzeichnungen und Qualitätskontrolle nach GVP-Modul VI, und wie das Medical Literature Monitoring der EMA hineinpasst", https://doi.org/10.5281/zenodo.25133379
```

Related work: `https://doi.org/10.5281/zenodo.25133379` · relation: *Is original form of*

### German edition · `de/2026-12_wp37-literature-monitoring-gvp-vi_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Literaturrecherche in der Pharmakovigilanz: Suchfrequenz, Datenbanken, lokale Literatur, Suchaufbau, Aufzeichnungen und Qualitätskontrolle nach GVP-Modul VI, und wie das Medical Literature Monitoring der EMA hineinpasst
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Literaturrecherche; GVP-Modul VI; ICSR; Medical Literature Monitoring; Embase; lokale Literatur; Suchstrategie
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Die Literatur ist eine der wenigen PV-Quellen, die ein Inspektor von außen prüfen kann; deshalb sind Feststellungen zur Literaturrecherche häufig und leicht zu belegen. Zulassungsinhaber durchsuchen gängige Referenzdatenbanken wie Medline oder Embase mindestens einmal pro Woche, erfassen lokale Fachzeitschriften in Ländern mit Zulassung, und zwar ab Einreichung des Zulassungsantrags, solange die Zulassung besteht, vermarktet oder nicht. Suchen werden auf Vollständigkeit angelegt: nach Wirkstoff, ohne Beschränkung auf englische Sprache oder Publikationstyp, mit Begriffen für Tod, Schwangerschaft, Überdosierung und Medikationsfehler. Das Whitepaper übersetzt GVP VI in einen Suchplan: Frequenz, Datenbanken, eine Matrix für lokale Literatur, Suchaufbau, Sichtung und QC, Tag null und Ausschlusskriterien, das Medical Literature Monitoring der EMA, Aufzeichnungen, Dienstleister, häufige Schwächen und ein Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 37, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Literature Monitoring in Pharmacovigilance: Search frequency, databases, local literature, search construction, records and quality control under GVP Module VI, and how the EMA's Medical Literature Monitoring service fits in", https://doi.org/10.5281/zenodo.25133377; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25133377` · relation: *Is variant form of*

---

## White Paper 38: AI in Pharmacovigilance: What Regulators Expect in 2026

### English edition · `en/2026-12_wp38-ai-pv-regulatory-expectations_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             AI in Pharmacovigilance: What Regulators Expect in 2026: A map of the EMA reflection paper, the EMA–FDA guiding principles, the FDA credibility framework, CIOMS Working Group XIV and the amended EU AI Act, with what is binding, what is not, and what an inspector will ask for
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; artificial intelligence; EU AI Act; CIOMS Working Group XIV; EMA reflection paper; FDA; validation; human oversight
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
At the end of 2026 there is still no EU guideline written specifically for AI in pharmacovigilance, but the expectations are dense and consistent: the EMA reflection paper of 2024, the ten EMA–FDA guiding principles of January 2026, the FDA's draft credibility framework, the CIOMS Working Group XIV report of December 2025 and the EU AI Act as amended by Regulation (EU) 2026/1744. Most of these texts are not binding. What is binding is the PV legislation that applies to every computerised PV process: quality system, records, training and vendor oversight. This paper maps the documents, separates binding from non-binding, distils nine common expectations, rates typical PV use cases by risk, lists the evidence an inspector will ask for and closes with a watch list for 2027 and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 38, Version 1.0). German edition: "KI in der Pharmakovigilanz: Was Behörden 2026 erwarten: Eine Landkarte aus EMA-Reflexionspapier, EMA-FDA-Leitprinzipien, FDA-Glaubwürdigkeitsrahmen, CIOMS-Arbeitsgruppe XIV und geändertem EU AI Act, mit dem, was verbindlich ist, was nicht, und wonach ein Inspektor fragt", https://doi.org/10.5281/zenodo.25133384
```

Related work: `https://doi.org/10.5281/zenodo.25133384` · relation: *Is original form of*

### German edition · `de/2026-12_wp38-ai-pv-regulatory-expectations_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             KI in der Pharmakovigilanz: Was Behörden 2026 erwarten: Eine Landkarte aus EMA-Reflexionspapier, EMA-FDA-Leitprinzipien, FDA-Glaubwürdigkeitsrahmen, CIOMS-Arbeitsgruppe XIV und geändertem EU AI Act, mit dem, was verbindlich ist, was nicht, und wonach ein Inspektor fragt
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; künstliche Intelligenz; EU AI Act; CIOMS-Arbeitsgruppe XIV; EMA-Reflexionspapier; FDA; Validierung; menschliche Aufsicht
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Ende 2026 gibt es noch keine EU-Leitlinie, die eigens für KI in der Pharmakovigilanz geschrieben ist, aber die Erwartungen sind dicht und stimmig: das EMA-Reflexionspapier von 2024, die zehn EMA-FDA-Leitprinzipien vom Januar 2026, der Entwurf des FDA-Glaubwürdigkeitsrahmens, der Bericht der CIOMS-Arbeitsgruppe XIV vom Dezember 2025 und der EU AI Act in der Fassung der Verordnung (EU) 2026/1744. Die meisten dieser Texte sind nicht verbindlich. Verbindlich ist das PV-Recht, das für jeden computergestützten PV-Prozess gilt: Qualitätssystem, Aufzeichnungen, Schulung und Dienstleisterüberwachung. Das Whitepaper ordnet die Dokumente, trennt Verbindliches von Unverbindlichem, fasst neun gemeinsame Erwartungen zusammen, stuft typische PV-Anwendungsfälle nach Risiko ein, listet die Nachweise, nach denen ein Inspektor fragt, und schließt mit einer Beobachtungsliste für 2027 und einem Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 38, Version 1.0). Deutsche Fassung der englischen Originalausgabe "AI in Pharmacovigilance: What Regulators Expect in 2026: A map of the EMA reflection paper, the EMA–FDA guiding principles, the FDA credibility framework, CIOMS Working Group XIV and the amended EU AI Act, with what is binding, what is not, and what an inspector will ask for", https://doi.org/10.5281/zenodo.25133381; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25133381` · relation: *Is variant form of*

---

## White Paper 39: Causality Assessment in Pharmacovigilance

### English edition · `en/2026-12_wp39-causality-assessment_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Causality Assessment in Pharmacovigilance: Reasonable possibility, WHO-UMC and Naranjo in daily case work, who may disagree with whom, and how to record it from spontaneous reports to SUSARs
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; causality assessment; WHO-UMC; Naranjo; ICSR; SUSAR; GVP Module VI; ICH E2A
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Causality assessment decides whether a report is a valid ICSR, whether a trial case is a SUSAR and whether a follow-up is due. Spontaneous reports are suspected adverse reactions unless the reporter explicitly excludes causality; solicited reports and clinical trial cases need an assessment against the threshold of a reasonable possibility. Three rules do most of the work: no downgrade of the primary source's or investigator's assessment, both opinions recorded, and a later downgrade submitted as a follow-up. The paper compares WHO-UMC, Naranjo and the binary CIOMS VI method, proposes a mapping table, shows the EU causality fields in E2B(R3) and lists common weaknesses and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 39, Version 1.0). German edition: "Kausalitätsbewertung in der Pharmakovigilanz: Begründete Möglichkeit, WHO-UMC und Naranjo in der täglichen Fallarbeit, wer wem widersprechen darf und wie man es dokumentiert, von der Spontanmeldung bis zur SUSAR", https://doi.org/10.5281/zenodo.25135393
```

Related work: `https://doi.org/10.5281/zenodo.25135393` · relation: *Is original form of*

### German edition · `de/2026-12_wp39-causality-assessment_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Kausalitätsbewertung in der Pharmakovigilanz: Begründete Möglichkeit, WHO-UMC und Naranjo in der täglichen Fallarbeit, wer wem widersprechen darf und wie man es dokumentiert, von der Spontanmeldung bis zur SUSAR
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Kausalitätsbewertung; WHO-UMC; Naranjo; ICSR; SUSAR; GVP-Modul VI; ICH E2A
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Die Kausalitätsbewertung entscheidet, ob eine Meldung ein gültiger ICSR ist, ob ein Fall aus einer klinischen Prüfung eine SUSAR ist und ob ein Follow-up fällig wird. Spontanmeldungen gelten als Verdachtsfälle, sofern der Melder die Kausalität nicht ausdrücklich ausschließt; gezielt erhobene Meldungen und Fälle aus klinischen Prüfungen brauchen eine Bewertung an der Schwelle der begründeten Möglichkeit. Drei Regeln erledigen den Großteil: keine Herabstufung der Bewertung von Primärquelle oder Prüfarzt, beide Meinungen festhalten, und eine spätere Herabstufung als Follow-up melden. Das Whitepaper vergleicht WHO-UMC, Naranjo und die binäre CIOMS-VI-Methode, schlägt eine Zuordnungstabelle vor, zeigt die EU-Kausalitätsfelder in E2B(R3) und listet häufige Schwächen und einen Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 39, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Causality Assessment in Pharmacovigilance: Reasonable possibility, WHO-UMC and Naranjo in daily case work, who may disagree with whom, and how to record it from spontaneous reports to SUSARs", https://doi.org/10.5281/zenodo.25135391; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25135391` · relation: *Is variant form of*

---

## White Paper 40: Reference Safety Information and the Annual Safety Report under the EU Clinical Trials Regulation

### English edition · `en/2026-12_wp40-reference-safety-information-dsur_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Reference Safety Information and the Annual Safety Report under the EU Clinical Trials Regulation: How to write an RSI that holds, which version decides whether a case is a SUSAR, how changes are approved, and how the DSUR uses it
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; reference safety information; DSUR; annual safety report; Clinical Trials Regulation; SUSAR; expectedness; ICH E2F
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
The reference safety information (RSI) decides which serious adverse reactions in a clinical trial are SUSARs. Annex III of Regulation (EU) No 536/2014 sets the rules: expectedness rests on reactions previously observed with the substance, the RSI sits in the investigator's brochure or one SmPC, SUSARs are judged against the RSI in force at onset, and the annual safety report uses the RSI in force at the start of the period for the whole year. A new RSI is a substantial modification and applies only once authorised. The paper gives an RSI layout, a change workflow across trials, the ICH E2F essentials of the DSUR, common weaknesses and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 40, Version 1.0). German edition: "Referenz-Sicherheitsinformation und jährlicher Sicherheitsbericht nach der EU-Verordnung über klinische Prüfungen: Wie man eine belastbare RSI schreibt, welche Version entscheidet, ob ein Fall eine SUSAR ist, wie Änderungen genehmigt werden und wie der DSUR sie nutzt", https://doi.org/10.5281/zenodo.25135397
```

Related work: `https://doi.org/10.5281/zenodo.25135397` · relation: *Is original form of*

### German edition · `de/2026-12_wp40-reference-safety-information-dsur_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Referenz-Sicherheitsinformation und jährlicher Sicherheitsbericht nach der EU-Verordnung über klinische Prüfungen: Wie man eine belastbare RSI schreibt, welche Version entscheidet, ob ein Fall eine SUSAR ist, wie Änderungen genehmigt werden und wie der DSUR sie nutzt
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Referenz-Sicherheitsinformation; DSUR; jährlicher Sicherheitsbericht; Verordnung über klinische Prüfungen; SUSAR; Erwartetheit; ICH E2F
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Die Referenz-Sicherheitsinformation (RSI) entscheidet, welche schwerwiegenden Nebenwirkungen in einer klinischen Prüfung SUSARs sind. Anhang III der Verordnung (EU) Nr. 536/2014 setzt die Regeln: Die Erwartetheit beruht auf bereits beobachteten Reaktionen, die RSI steht in der Prüferinformation oder einer Fachinformation, SUSARs werden gegen die RSI bewertet, die beim Auftreten galt, und der jährliche Sicherheitsbericht nutzt für das ganze Jahr die RSI, die zu Beginn des Zeitraums galt. Eine neue RSI ist eine wesentliche Änderung und gilt erst nach Genehmigung. Das Whitepaper liefert einen RSI-Aufbau, einen Änderungsablauf über mehrere Prüfungen, das Wichtigste zum DSUR nach ICH E2F, häufige Schwächen und einen Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 40, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Reference Safety Information and the Annual Safety Report under the EU Clinical Trials Regulation: How to write an RSI that holds, which version decides whether a case is a SUSAR, how changes are approved, and how the DSUR uses it", https://doi.org/10.5281/zenodo.25135395; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25135395` · relation: *Is variant form of*

---

## White Paper 41: MedDRA Coding in Pharmacovigilance

### English edition · `en/2026-12_wp41-meddra-coding_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             MedDRA Coding in Pharmacovigilance: Term selection, version changes, quality control and SMQs, and how to keep coding consistent across case processors, vendors and partners
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; MedDRA; coding; MTS:PTC; SMQ; ICSR; EudraVigilance; data quality
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
MAHs must use MedDRA to classify, retrieve, assess and exchange pharmacovigilance information. MedDRA has two releases a year; a new version becomes the EU reporting version on the first Monday of the second month after release, and EudraVigilance accepts only current lowest level terms of the current and previous version. This paper summarises the five-level hierarchy and primary SOCs, the main rules of the MedDRA Term Selection Points to Consider, a company coding convention, a version upgrade plan, quality checks with measurable error rates, the use of SMQs and custom queries, controls for vendors, partners and auto-coding, and the weaknesses found most often in audits.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 41, Version 1.0). German edition: "MedDRA-Kodierung in der Pharmakovigilanz: Begriffsauswahl, Versionswechsel, Qualitätskontrolle und SMQs, und wie die Kodierung über Fallbearbeitung, Dienstleister und Partner hinweg einheitlich bleibt", https://doi.org/10.5281/zenodo.25135401
```

Related work: `https://doi.org/10.5281/zenodo.25135401` · relation: *Is original form of*

### German edition · `de/2026-12_wp41-meddra-coding_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             MedDRA-Kodierung in der Pharmakovigilanz: Begriffsauswahl, Versionswechsel, Qualitätskontrolle und SMQs, und wie die Kodierung über Fallbearbeitung, Dienstleister und Partner hinweg einheitlich bleibt
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; MedDRA; Kodierung; MTS:PTC; SMQ; ICSR; EudraVigilance; Datenqualität
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Zulassungsinhaber müssen MedDRA verwenden, um PV-Informationen zu klassifizieren, abzurufen, zu bewerten und auszutauschen. MedDRA erscheint zweimal im Jahr; eine neue Version wird am ersten Montag des zweiten Monats nach Erscheinen zur EU-Meldeversion, und EudraVigilance akzeptiert nur gültige Lowest Level Terms der aktuellen und der vorherigen Version. Das Whitepaper fasst die fünfstufige Hierarchie und die primären SOCs zusammen, die wichtigsten Regeln der MedDRA Term Selection Points to Consider, eine unternehmenseigene Kodierkonvention, einen Plan für den Versionswechsel, Qualitätsprüfungen mit messbaren Fehlerquoten, den Einsatz von SMQs und eigenen Abfragen, Kontrollen für Dienstleister, Partner und Autokodierung sowie die in Audits häufigsten Schwächen.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 41, Version 1.0). Deutsche Fassung der englischen Originalausgabe "MedDRA Coding in Pharmacovigilance: Term selection, version changes, quality control and SMQs, and how to keep coding consistent across case processors, vendors and partners", https://doi.org/10.5281/zenodo.25135399; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25135399` · relation: *Is variant form of*

---

## White Paper 42: Data Protection in Pharmacovigilance

### English edition · `en/2026-12_wp42-gdpr-data-protection-pv_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Data Protection in Pharmacovigilance: Legal basis, information duties, data subject requests, vendors, international transfers and retention under the GDPR, and what GVP allows when identifiers cannot be shared
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; GDPR; data protection; health data; pseudonymisation; ICSR; data processing agreement; retention
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
A pharmacovigilance system is one of the largest processors of health data in a pharmaceutical company. Its legal basis is the MAH's legal obligation (GDPR Article 6(1)(c)) and, for health data, the public interest in the safety of medicinal products (Article 9(2)(i)). Erasure requests can therefore be refused under Article 17(3) and the right to object does not apply, while information duties, access, processor contracts, records, a DPIA for the safety database, transfer safeguards and breach notification apply in full. GVP VI allows pseudonymisation and the E2B(R3) nullFlavor MSK. Retention follows the PV law. The paper turns this into tables, a request decision tree and a self-check. It is not legal advice.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 42, Version 1.0). German edition: "Datenschutz in der Pharmakovigilanz: Rechtsgrundlage, Informationspflichten, Betroffenenanfragen, Dienstleister, Drittlandtransfers und Aufbewahrung nach der DSGVO, und was GVP erlaubt, wenn Identifikatoren nicht weitergegeben werden dürfen", https://doi.org/10.5281/zenodo.25135405
```

Related work: `https://doi.org/10.5281/zenodo.25135405` · relation: *Is original form of*

### German edition · `de/2026-12_wp42-gdpr-data-protection-pv_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Datenschutz in der Pharmakovigilanz: Rechtsgrundlage, Informationspflichten, Betroffenenanfragen, Dienstleister, Drittlandtransfers und Aufbewahrung nach der DSGVO, und was GVP erlaubt, wenn Identifikatoren nicht weitergegeben werden dürfen
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; DSGVO; Datenschutz; Gesundheitsdaten; Pseudonymisierung; ICSR; Auftragsverarbeitung; Aufbewahrung
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Ein Pharmakovigilanz-System gehört zu den größten Verarbeitern von Gesundheitsdaten in einem Pharmaunternehmen. Rechtsgrundlage ist die rechtliche Verpflichtung des Zulassungsinhabers (Art. 6 Abs. 1 lit. c DSGVO) und für Gesundheitsdaten das öffentliche Interesse an der Arzneimittelsicherheit (Art. 9 Abs. 2 lit. i). Löschanträge können daher nach Art. 17 Abs. 3 abgelehnt werden, und das Widerspruchsrecht gilt nicht; Informationspflichten, Auskunft, Auftragsverarbeitung, Verzeichnis, Folgenabschätzung für die Safety-Datenbank, Garantien für Drittlandtransfers und Meldung von Datenpannen gelten dagegen voll. GVP VI erlaubt Pseudonymisierung und den nullFlavor MSK. Die Aufbewahrung folgt dem PV-Recht. Das Whitepaper übersetzt das in Tabellen, einen Entscheidungsbaum für Anfragen und einen Selbstcheck. Es ist keine Rechtsberatung.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 42, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Data Protection in Pharmacovigilance: Legal basis, information duties, data subject requests, vendors, international transfers and retention under the GDPR, and what GVP allows when identifiers cannot be shared", https://doi.org/10.5281/zenodo.25135403; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25135403` · relation: *Is variant form of*

---

## White Paper 43: Pharmacovigilance in Product Acquisitions and Marketing Authorisation Transfers

### English edition · `en/2026-12_wp43-pv-due-diligence-ma-transfer_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pharmacovigilance in Product Acquisitions and Marketing Authorisation Transfers: Due diligence questions, the transfer timeline from submission to implementation date, the transitional safety data exchange agreement and a handover checklist that leaves no case behind
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; due diligence; marketing authorisation transfer; PSMF; QPPV; safety data exchange; EMA; licensing
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
When a product changes hands, pharmacovigilance is often added late, and cases, PSURs or post-authorisation commitments fall between the two companies. For centrally authorised products the EMA gives its opinion within 30 days, the transfer takes effect on notification of the Commission decision, and an implementation date at most six months later ends the transition. The transferee needs an EEA QPPV, the means to fulfil its obligations and a PSMF from day one, and inherits remaining post-authorisation measures. The paper gives a PV due diligence list with red flags, the clauses of a transitional SDEA, a handover plan for cases, aggregate reports, signals and risk management, and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 43, Version 1.0). German edition: "Pharmakovigilanz bei Produktübernahmen und Übertragung der Zulassung: Fragen für die Due Diligence, der Zeitplan vom Antrag bis zum Umsetzungsdatum, die Übergangs-Sicherheitsdatenvereinbarung und eine Übergabe-Checkliste, die keinen Fall verliert", https://doi.org/10.5281/zenodo.25135409
```

Related work: `https://doi.org/10.5281/zenodo.25135409` · relation: *Is original form of*

### German edition · `de/2026-12_wp43-pv-due-diligence-ma-transfer_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pharmakovigilanz bei Produktübernahmen und Übertragung der Zulassung: Fragen für die Due Diligence, der Zeitplan vom Antrag bis zum Umsetzungsdatum, die Übergangs-Sicherheitsdatenvereinbarung und eine Übergabe-Checkliste, die keinen Fall verliert
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Due Diligence; Zulassungsübertragung; PSMF; QPPV; Austausch von Sicherheitsdaten; EMA; Lizenzierung
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Wechselt ein Produkt den Inhaber, kommt die Pharmakovigilanz oft spät dazu, und Fälle, PSURs oder Auflagen nach der Zulassung fallen zwischen die beiden Unternehmen. Bei zentral zugelassenen Arzneimitteln gibt die EMA ihr Gutachten binnen 30 Tagen ab, die Übertragung wird mit Bekanntgabe der Kommissionsentscheidung wirksam, und ein Umsetzungsdatum höchstens sechs Monate später beendet die Übergangszeit. Der Übernehmer braucht vom ersten Tag an eine QPPV im EWR, die Mittel zur Erfüllung seiner Pflichten und eine PSMF und übernimmt offene Auflagen. Das Whitepaper liefert eine PV-Due-Diligence-Liste mit Warnsignalen, die Klauseln einer Übergangs-SDEA, einen Übergabeplan für Fälle, Aggregatberichte, Signale und Risikomanagement sowie einen Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 43, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Pharmacovigilance in Product Acquisitions and Marketing Authorisation Transfers: Due diligence questions, the transfer timeline from submission to implementation date, the transitional safety data exchange agreement and a handover checklist that leaves no case behind", https://doi.org/10.5281/zenodo.25135407; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25135407` · relation: *Is variant form of*

---

## White Paper 44: Migrating a Pharmacovigilance Safety Database

### English edition · `en/2026-12_wp44-safety-database-migration_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Migrating a Pharmacovigilance Safety Database: Planning, data mapping, validation, verification of migrated cases, EudraVigilance testing and cut-over, from the first impact assessment to retiring the old system
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; safety database; data migration; computerised system validation; EudraVigilance; EU GMP Annex 11; data integrity; ICSR
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Replacing the safety database is one of the riskiest projects a PV department runs: reporting clocks keep ticking during cut-over, and a migration error can surface years later as a missing case. PV data must stay complete, retrievable and traceable for the authorisation period plus at least 10 years; computerised systems must be validated and migrated data checked for unchanged value and meaning; a new E2B sending system must pass EudraVigilance testing before production; and the PSMF must describe the new system. The paper gives a ten-phase plan, a data mapping checklist, a risk-based verification approach, the EudraVigilance steps, a cut-over plan with a contingency for expedited reports, the questions inspectors ask afterwards and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 44, Version 1.0). German edition: "Migration einer Pharmakovigilanz-Safety-Datenbank: Planung, Datenmapping, Validierung, Verifizierung migrierter Fälle, EudraVigilance-Tests und Umstellung, von der ersten Auswirkungsanalyse bis zur Stilllegung des Altsystems", https://doi.org/10.5281/zenodo.25135413
```

Related work: `https://doi.org/10.5281/zenodo.25135413` · relation: *Is original form of*

### German edition · `de/2026-12_wp44-safety-database-migration_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Migration einer Pharmakovigilanz-Safety-Datenbank: Planung, Datenmapping, Validierung, Verifizierung migrierter Fälle, EudraVigilance-Tests und Umstellung, von der ersten Auswirkungsanalyse bis zur Stilllegung des Altsystems
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Safety-Datenbank; Datenmigration; Validierung computergestützter Systeme; EudraVigilance; EU-GMP-Anhang 11; Datenintegrität; ICSR
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Die Safety-Datenbank zu ersetzen ist eines der riskantesten Projekte einer PV-Abteilung: Die Meldefristen laufen während der Umstellung weiter, und ein Migrationsfehler kann Jahre später als fehlender Fall auftauchen. PV-Daten müssen für die Zulassungsdauer plus mindestens 10 Jahre vollständig, abrufbar und rückverfolgbar bleiben; computergestützte Systeme müssen validiert und migrierte Daten auf unveränderten Wert und Bedeutung geprüft sein; ein neues E2B-Sendesystem muss vor der Produktion die EudraVigilance-Tests bestehen; und die PSMF muss das neue System beschreiben. Das Whitepaper liefert einen Plan in zehn Phasen, eine Mapping-Checkliste, einen risikobasierten Verifizierungsansatz, die EudraVigilance-Schritte, einen Umstellungsplan mit Notfallweg für Expressmeldungen, die Fragen der Inspektoren und einen Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 44, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Migrating a Pharmacovigilance Safety Database: Planning, data mapping, validation, verification of migrated cases, EudraVigilance testing and cut-over, from the first impact assessment to retiring the old system", https://doi.org/10.5281/zenodo.25135411; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25135411` · relation: *Is variant form of*

---

## White Paper 45: Special Situations in Pharmacovigilance

### English edition · `en/2026-12_wp45-special-situations_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Special Situations in Pharmacovigilance: Medication errors, overdose, misuse, abuse, off-label use, occupational exposure and lack of efficacy: what becomes an ICSR, what goes into the PSUR, and how to code and follow up
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; special situations; medication error; overdose; off-label use; lack of efficacy; GVP Module VI; ICSR
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Overdose, abuse, misuse, medication error and occupational exposure without a suspected adverse reaction are recorded and considered in the PSUR, but not submitted as ICSRs. With a suspected reaction, the case is a normal ICSR and the special situation is coded on top, as a MedDRA term and in E2B(R3) field G.k.10.r. Lack of efficacy follows the same pattern, except for products used in critical conditions or life-threatening diseases, vaccines and contraceptives, where the report is due within 15 days even without a reaction. The paper sets out the definitions, the ICSR-or-record decision, the four classes of medication error, coding, the PSUR and RMP side, intake questions for medical information and call centres, common weaknesses and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 45, Version 1.0). German edition: "Sondersituationen in der Pharmakovigilanz: Medikationsfehler, Überdosis, Fehlgebrauch, Missbrauch, Off-Label-Gebrauch, berufliche Exposition und fehlende Wirksamkeit: was ein ICSR wird, was in den PSUR gehört und wie man kodiert und nachfragt", https://doi.org/10.5281/zenodo.25135808
```

Related work: `https://doi.org/10.5281/zenodo.25135808` · relation: *Is original form of*

### German edition · `de/2026-12_wp45-special-situations_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Sondersituationen in der Pharmakovigilanz: Medikationsfehler, Überdosis, Fehlgebrauch, Missbrauch, Off-Label-Gebrauch, berufliche Exposition und fehlende Wirksamkeit: was ein ICSR wird, was in den PSUR gehört und wie man kodiert und nachfragt
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Sondersituationen; Medikationsfehler; Überdosis; Off-Label-Gebrauch; fehlende Wirksamkeit; GVP-Modul VI; ICSR
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Überdosis, Missbrauch, Fehlgebrauch, Medikationsfehler und berufliche Exposition ohne vermutete Nebenwirkung werden aufgezeichnet und im PSUR berücksichtigt, aber nicht als ICSR übermittelt. Mit vermuteter Nebenwirkung ist der Fall ein normaler ICSR, und die Sondersituation wird zusätzlich kodiert, als MedDRA-Begriff und im E2B(R3)-Feld G.k.10.r. Für fehlende Wirksamkeit gilt dasselbe, außer bei Arzneimitteln für kritische Zustände oder lebensbedrohliche Erkrankungen, Impfstoffen und Kontrazeptiva: Dort ist die Meldung auch ohne Nebenwirkung innerhalb von 15 Tagen fällig. Das Whitepaper stellt Definitionen, die Entscheidung zwischen ICSR und Aufzeichnung, die vier Klassen von Medikationsfehlern, die Kodierung, die Seite von PSUR und RMP, Aufnahmefragen für medizinische Information und Callcenter, häufige Schwächen und einen Selbstcheck dar.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 45, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Special Situations in Pharmacovigilance: Medication errors, overdose, misuse, abuse, off-label use, occupational exposure and lack of efficacy: what becomes an ICSR, what goes into the PSUR, and how to code and follow up", https://doi.org/10.5281/zenodo.25135806; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25135806` · relation: *Is variant form of*

---

## White Paper 46: Pharmacovigilance for Generic Medicines

### English edition · `en/2026-12_wp46-pv-generic-medicines_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pharmacovigilance for Generic Medicines: What a generic, hybrid or well-established use MAH must do in full, where GVP allows less, and where small companies get caught in inspections
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; generic medicines; PSUR waiver; EURD list; risk management plan; PSMF; QPPV; outsourcing
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
A generic MAH needs no clinical safety programme of its own, but it needs a complete pharmacovigilance system. The exceptions are narrow: routine PSURs are waived unless the authorisation, a competent authority or the EURD list requires them, and the RMP is reduced when the reference product has one or its safety concerns are published by the CMDh. QPPV, PSMF, quality system, ICSRs, literature monitoring, signal management, safety variations and audits apply in full. The paper lists what applies in full and in reduced form, explains the PSUR and RMP rules, proposes a monthly and annual calendar and an outsourcing split, and closes with typical inspection findings and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 46, Version 1.0). German edition: "Pharmakovigilanz für Generika: Was ein Zulassungsinhaber von Generika, Hybridarzneimitteln oder Well-established-Use-Präparaten vollständig erfüllen muss, wo GVP weniger verlangt und woran kleine Unternehmen in Inspektionen scheitern", https://doi.org/10.5281/zenodo.25135812
```

Related work: `https://doi.org/10.5281/zenodo.25135812` · relation: *Is original form of*

### German edition · `de/2026-12_wp46-pv-generic-medicines_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pharmakovigilanz für Generika: Was ein Zulassungsinhaber von Generika, Hybridarzneimitteln oder Well-established-Use-Präparaten vollständig erfüllen muss, wo GVP weniger verlangt und woran kleine Unternehmen in Inspektionen scheitern
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Generika; PSUR-Befreiung; EURD-Liste; Risikomanagement-Plan; PSMF; QPPV; Auslagerung
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Ein Generika-Zulassungsinhaber braucht kein eigenes klinisches Sicherheitsprogramm, wohl aber ein vollständiges Pharmakovigilanz-System. Die Ausnahmen sind eng: Routinemäßige PSURs entfallen, sofern weder Zulassung noch Behörde noch EURD-Liste sie verlangen, und der RMP ist verkürzt, wenn das Referenzarzneimittel einen RMP hat oder seine Sicherheitsbedenken von der CMDh veröffentlicht sind. QPPV, PSMF, Qualitätssystem, ICSRs, Literaturüberwachung, Signalmanagement, Sicherheitsänderungen und Audits gelten vollständig. Das Whitepaper listet, was vollständig und was verkürzt gilt, erklärt die Regeln für PSUR und RMP, schlägt einen Monats- und Jahreskalender und eine Aufteilung der Auslagerung vor und schließt mit typischen Inspektionsbefunden und einem Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 46, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Pharmacovigilance for Generic Medicines: What a generic, hybrid or well-established use MAH must do in full, where GVP allows less, and where small companies get caught in inspections", https://doi.org/10.5281/zenodo.25135810; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25135810` · relation: *Is variant form of*

---

## White Paper 47: Writing ICSR Case Narratives

### English edition · `en/2026-12_wp47-icsr-case-narratives_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Writing ICSR Case Narratives: What GVP Module VI and E2B(R3) require, a structure that works for every case type, and wording that a medical reviewer and an inspector can follow
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; case narrative; ICSR; E2B(R3); GVP Module VI; case processing; medical review; data quality
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
The narrative is the part of an ICSR that a medical reviewer, a signal assessor and an inspector read first. Implementing Regulation 520/2012 requires one, where possible, for all cases except non-serious adverse reactions. GVP Module VI asks for a logical time sequence that follows the patient's experience, a stand-alone medical report consistent with the structured data, no identifying information and English language; E2B(R3) element H.1 holds up to 100,000 characters. The paper shows where the narrative ends and other elements begin, proposes a seven-part structure, explains how to mark follow-up information, covers special case types, gives examples of weak and better wording and closes with a quality checklist and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 47, Version 1.0). German edition: "ICSR-Narrative schreiben: Was GVP-Modul VI und E2B(R3) verlangen, eine Gliederung, die für jeden Falltyp trägt, und Formulierungen, denen medizinische Prüfer und Inspektoren folgen können", https://doi.org/10.5281/zenodo.25135818
```

Related work: `https://doi.org/10.5281/zenodo.25135818` · relation: *Is original form of*

### German edition · `de/2026-12_wp47-icsr-case-narratives_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             ICSR-Narrative schreiben: Was GVP-Modul VI und E2B(R3) verlangen, eine Gliederung, die für jeden Falltyp trägt, und Formulierungen, denen medizinische Prüfer und Inspektoren folgen können
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Fallnarrativ; ICSR; E2B(R3); GVP-Modul VI; Fallbearbeitung; medizinische Prüfung; Datenqualität
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Das Narrativ ist der Teil eines ICSR, den medizinische Gutachter, Signalbewerter und Inspektoren zuerst lesen. Die Durchführungsverordnung 520/2012 verlangt es, soweit möglich, für alle Fälle außer nicht schwerwiegenden Nebenwirkungen. GVP-Modul VI verlangt eine logische zeitliche Abfolge entlang dem Erleben des Patienten, einen eigenständigen medizinischen Bericht, stimmig mit den strukturierten Daten, ohne identifizierende Angaben und auf Englisch; das E2B(R3)-Element H.1 fasst bis zu 100.000 Zeichen. Das Whitepaper zeigt, wo das Narrativ endet und andere Elemente beginnen, schlägt eine Gliederung in sieben Teilen vor, erklärt die Kennzeichnung von Follow-up-Informationen, behandelt besondere Falltypen, gibt Beispiele für schwache und bessere Formulierungen und schließt mit einer Qualitätscheckliste und einem Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 47, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Writing ICSR Case Narratives: What GVP Module VI and E2B(R3) require, a structure that works for every case type, and wording that a medical reviewer and an inspector can follow", https://doi.org/10.5281/zenodo.25135816; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25135816` · relation: *Is variant form of*

---

## White Paper 48: Pharmacovigilance for Biologicals and Biosimilars

### English edition · `en/2026-12_wp48-biologicals-biosimilars_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pharmacovigilance for Biologicals and Biosimilars: Product name and batch traceability, immunogenicity, manufacturing changes and product-specific signal detection under GVP P.II
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; biologicals; biosimilars; traceability; batch number; immunogenicity; GVP P.II; signal detection
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Two biologicals with the same INN are different products, and a signal from one product or one batch is lost if cases are recorded by INN only. EU law requires that biologicals in suspected adverse reaction reports are identified by name and batch number, GVP Module VI makes follow-up for missing name and batch mandatory, and GVP P.II asks for signal detection at product name level as well as substance level and for a risk analysis of manufacturing changes. The paper explains how to capture name and batch, how to attribute INN-only cases, what a biosimilar RMP contains, how manufacturing changes reach RMP and PSUR, and how to set up product-specific signal detection, with common weaknesses and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 48, Version 1.0). German edition: "Pharmakovigilanz für Biologika und Biosimilars: Rückverfolgbarkeit über Produktname und Charge, Immunogenität, Herstellungsänderungen und produktspezifische Signaldetektion nach GVP P.II", https://doi.org/10.5281/zenodo.25135828
```

Related work: `https://doi.org/10.5281/zenodo.25135828` · relation: *Is original form of*

### German edition · `de/2026-12_wp48-biologicals-biosimilars_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pharmakovigilanz für Biologika und Biosimilars: Rückverfolgbarkeit über Produktname und Charge, Immunogenität, Herstellungsänderungen und produktspezifische Signaldetektion nach GVP P.II
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Biologika; Biosimilars; Rückverfolgbarkeit; Chargennummer; Immunogenität; GVP P.II; Signaldetektion
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Zwei Biologika mit demselben INN sind verschiedene Produkte, und ein Signal von einem Produkt oder einer Charge geht verloren, wenn Fälle nur nach INN erfasst werden. Das EU-Recht verlangt, dass Biologika in Verdachtsmeldungen über Name und Chargennummer identifiziert werden, GVP-Modul VI macht das Follow-up bei fehlendem Namen oder fehlender Charge verpflichtend, und GVP P.II verlangt Signaldetektion auf Ebene des Produktnamens und des Wirkstoffs sowie eine Risikoanalyse bei Herstellungsänderungen. Das Whitepaper erklärt, wie Name und Charge erfasst werden, wie Fälle mit nur INN zugeordnet werden, was ein Biosimilar-RMP enthält, wie Herstellungsänderungen in RMP und PSUR ankommen und wie eine produktspezifische Signaldetektion aufgebaut wird, mit häufigen Schwächen und einem Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 48, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Pharmacovigilance for Biologicals and Biosimilars: Product name and batch traceability, immunogenicity, manufacturing changes and product-specific signal detection under GVP P.II", https://doi.org/10.5281/zenodo.25135826; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25135826` · relation: *Is variant form of*

---

## White Paper 49: Additional Monitoring and the Black Triangle

### English edition · `en/2026-12_wp49-additional-monitoring_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Additional Monitoring and the Black Triangle: Which medicines carry the black triangle, for how long, what the MAH must do with SmPC, package leaflet and materials, and what it means for signal management
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; additional monitoring; black triangle; GVP Module X; SmPC; PRAC; conditional marketing authorisation; post-authorisation safety study
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
The black inverted triangle tells healthcare professionals and patients that a medicine is monitored more closely, usually because it is new or long-term data are limited, and asks them to report suspected adverse reactions. A medicine is always on the EU list if it contains a new active substance or is a biological authorised after 1 January 2011, has a conditional or exceptional circumstances authorisation, has an imposed PASS or specific obligations on recording suspected reactions; others can be added after PRAC consultation. New active substances and biologicals stay on the list for five years after the Union reference date. The paper covers scope, duration, the MAH's labelling and communication duties and their timing, effects on PV operations, common weaknesses and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 49, Version 1.0). German edition: "Zusätzliche Überwachung und das schwarze Dreieck: Welche Arzneimittel das schwarze Dreieck tragen, wie lange, was der Zulassungsinhaber mit Fachinformation, Gebrauchsinformation und Materialien tun muss und was es für das Signalmanagement bedeutet", https://doi.org/10.5281/zenodo.25135832
```

Related work: `https://doi.org/10.5281/zenodo.25135832` · relation: *Is original form of*

### German edition · `de/2026-12_wp49-additional-monitoring_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Zusätzliche Überwachung und das schwarze Dreieck: Welche Arzneimittel das schwarze Dreieck tragen, wie lange, was der Zulassungsinhaber mit Fachinformation, Gebrauchsinformation und Materialien tun muss und was es für das Signalmanagement bedeutet
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; zusätzliche Überwachung; schwarzes Dreieck; GVP-Modul X; Fachinformation; PRAC; bedingte Zulassung; Unbedenklichkeitsstudie
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Das auf der Spitze stehende schwarze Dreieck zeigt Fachkreisen und Patienten, dass ein Arzneimittel genauer überwacht wird, meist weil es neu ist oder Langzeitdaten fehlen, und bittet sie, Verdachtsfälle zu melden. Ein Arzneimittel steht immer auf der EU-Liste, wenn es einen neuen Wirkstoff enthält oder ein nach dem 1. Januar 2011 zugelassenes Biologikum ist, eine bedingte Zulassung oder eine Zulassung unter außergewöhnlichen Umständen hat oder wenn eine PASS oder besondere Pflichten zur Erfassung von Verdachtsfällen auferlegt sind; andere können nach Anhörung des PRAC aufgenommen werden. Neue Wirkstoffe und Biologika bleiben fünf Jahre nach dem EU-Stichtag auf der Liste. Das Whitepaper behandelt Umfang, Dauer, die Pflichten des Zulassungsinhabers zu Kennzeichnung und Kommunikation und ihren Zeitpunkt, Auswirkungen auf den PV-Betrieb, häufige Schwächen und einen Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 49, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Additional Monitoring and the Black Triangle: Which medicines carry the black triangle, for how long, what the MAH must do with SmPC, package leaflet and materials, and what it means for signal management", https://doi.org/10.5281/zenodo.25135830; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25135830` · relation: *Is variant form of*

---

## White Paper 50: Pharmacovigilance Training

### English edition · `en/2026-12_wp50-pv-training_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pharmacovigilance Training: What the law requires, a role-based training matrix, awareness training for staff outside PV, and how to show an inspector that training works
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; training; training matrix; GVP Module I; inspection; awareness training; AI literacy; quality system
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Training records are among the first documents an inspector asks for. Article 10 of Implementing Regulation 520/2012 requires initial and continued training for all personnel involved in PV activities, in line with their role, training plans and records available for audit and inspection, and instructions for urgent situations including business continuity. GVP Module I adds a training needs assessment, a process to check that training works and training for staff outside PV whose work can affect the PV system. The paper turns this into a training cycle, a role-based matrix, an onboarding plan, awareness training for non-PV staff, measures of effectiveness, inspection evidence and rules for vendors and AI users, with common weaknesses and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 50, Version 1.0). German edition: "Pharmakovigilanz-Schulungen: Was das Recht verlangt, eine rollenbasierte Schulungsmatrix, Awareness-Schulung für Beschäftigte außerhalb der PV und wie man einem Inspektor zeigt, dass Schulung wirkt", https://doi.org/10.5281/zenodo.25135838
```

Related work: `https://doi.org/10.5281/zenodo.25135838` · relation: *Is original form of*

### German edition · `de/2026-12_wp50-pv-training_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pharmakovigilanz-Schulungen: Was das Recht verlangt, eine rollenbasierte Schulungsmatrix, Awareness-Schulung für Beschäftigte außerhalb der PV und wie man einem Inspektor zeigt, dass Schulung wirkt
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Schulung; Schulungsmatrix; GVP-Modul I; Inspektion; Awareness-Schulung; KI-Kompetenz; Qualitätssystem
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Schulungsnachweise gehören zu den ersten Unterlagen, die ein Inspektor anfordert. Artikel 10 der Durchführungsverordnung 520/2012 verlangt Erst- und Weiterschulung für alle an PV-Tätigkeiten beteiligten Personen entsprechend ihrer Rolle, Schulungspläne und -nachweise für Audits und Inspektionen sowie Anweisungen für dringliche Situationen einschließlich Geschäftskontinuität. GVP-Modul I ergänzt eine Bedarfsanalyse, einen Prozess, der prüft, ob Schulung wirkt, und Schulung für Beschäftigte außerhalb der PV, deren Arbeit das PV-System beeinflussen kann. Das Whitepaper übersetzt das in einen Schulungszyklus, eine rollenbasierte Matrix, einen Einarbeitungsplan, Awareness-Schulung, Maße der Wirksamkeit, Nachweise für die Inspektion und Regeln für Dienstleister und KI-Nutzer, mit häufigen Schwächen und einem Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 50, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Pharmacovigilance Training: What the law requires, a role-based training matrix, awareness training for staff outside PV, and how to show an inspector that training works", https://doi.org/10.5281/zenodo.25135834; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25135834` · relation: *Is variant form of*

---

## White Paper 51: PRR and ROR in Signal Detection

### English edition · `en/2026-12_wp51-prr-ror-signal-detection_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             PRR and ROR in Signal Detection: How EudraVigilance flags signals of disproportionate reporting, from the 2008 EMA guideline to today's ROR rules, with worked examples, thresholds and the limits of the numbers
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; signal detection; proportional reporting ratio; reporting odds ratio; disproportionality analysis; EudraVigilance; GVP Module IX; signal of disproportionate reporting
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
A signal of disproportionate reporting (SDR) is a statistical finding, not a signal and not proof of causality. This paper explains the two disproportionality measures used in EudraVigilance: the proportional reporting ratio (PRR) of the EMA Guideline on the use of statistical signal detection methods in the EudraVigilance data analysis system (EMEA/106464/2006 rev. 1, 2008) and the reporting odds ratio (ROR) used since 2016 (EMA/849944/2016, GVP Module IX Addendum I). It shows the 2x2 table, the formulas and a calculation by hand, the thresholds then and now (lower bound of the 95% confidence interval of the ROR above 1, at least 3 or 5 cases depending on additional monitoring, event on the IME list, separate rules for children and older people), five scenarios, the sensitivity and positive predictive value measured by EMA, common causes of false or missed SDRs and the review steps from SDR to validated signal under GVP Module IX Rev 2, with common weaknesses and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 51, Version 1.0). German edition: "PRR und ROR in der Signaldetektion: Wie EudraVigilance Signale disproportionaler Meldungen erkennt, von der EMA-Leitlinie 2008 bis zu den heutigen ROR-Regeln, mit Rechenbeispielen, Schwellenwerten und den Grenzen der Zahlen", https://doi.org/10.5281/zenodo.25138384
```

Related work: `https://doi.org/10.5281/zenodo.25138384` · relation: *Is original form of*

### German edition · `de/2026-12_wp51-prr-ror-signal-detection_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             PRR und ROR in der Signaldetektion: Wie EudraVigilance Signale disproportionaler Meldungen erkennt, von der EMA-Leitlinie 2008 bis zu den heutigen ROR-Regeln, mit Rechenbeispielen, Schwellenwerten und den Grenzen der Zahlen
Publication date:  2026-12-12
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Signaldetektion; Proportional Reporting Ratio; Reporting Odds Ratio; Disproportionalitätsanalyse; EudraVigilance; GVP-Modul IX; Signal disproportionaler Meldungen
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Ein Signal disproportionaler Meldungen (SDR) ist ein statistischer Befund, kein Signal und kein Beleg für Kausalität. Das Whitepaper erklärt die beiden Disproportionalitätsmaße in EudraVigilance: die Proportional Reporting Ratio (PRR) der EMA-Leitlinie zu statistischen Methoden der Signaldetektion im EudraVigilance-Datenanalysesystem (EMEA/106464/2006 rev. 1, 2008) und die seit 2016 genutzte Reporting Odds Ratio (ROR) (EMA/849944/2016, GVP-Modul IX Addendum I). Es zeigt die Vierfeldertafel, die Formeln und eine Rechnung von Hand, die Schwellen damals und heute (Untergrenze des 95%-Konfidenzintervalls der ROR über 1, mindestens 3 oder 5 Fälle je nach zusätzlicher Überwachung, Ereignis auf der IME-Liste, eigene Regeln für Kinder und Ältere), fünf Szenarien, die von der EMA gemessene Sensitivität und den positiven Vorhersagewert, häufige Ursachen falscher oder übersehener SDRs und die Prüfschritte vom SDR zum validierten Signal nach GVP-Modul IX Rev 2, mit häufigen Schwächen und einem Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 51, Version 1.0). Deutsche Fassung der englischen Originalausgabe "PRR and ROR in Signal Detection: How EudraVigilance flags signals of disproportionate reporting, from the 2008 EMA guideline to today's ROR rules, with worked examples, thresholds and the limits of the numbers", https://doi.org/10.5281/zenodo.25138381; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.25138381` · relation: *Is variant form of*

---

## White Paper 52: Pharmacovigilance for OTC and Borderline Products

### English edition · `en/2026-12_wp52-pv-otc-borderline-products_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pharmacovigilance for OTC and Borderline Products: Medicine, food supplement, medical device or cosmetic: which safety rules apply, who reports what, and where consumer health companies get caught
Publication date:  2026-12-21
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; OTC medicines; borderline products; medical devices; cosmetovigilance; food supplements; drug-device combination; consumer health
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
An OTC medicine carries the same pharmacovigilance obligations as a prescription medicine under Title IX of Directive 2001/83/EC; only the sources of reports change. The harder problems sit at the border, where one company sells medicines, food supplements, medical devices and cosmetics side by side. This paper explains how classification decides which safety system applies, compares the duties of the four regimes (ICSRs to EudraVigilance under GVP Module VI, serious incident reports under Regulation (EU) 2017/745, serious undesirable effects under Regulation (EC) No 1223/2009, withdrawal and notification of unsafe food under Regulation (EC) No 178/2002), covers drug-device combinations under Article 117 MDR, proposes a routing for a shared consumer hotline, and lists the weaknesses audits and inspections find in mixed portfolios, with a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 52, Version 1.0). German edition: "Pharmakovigilanz für OTC- und Grenzprodukte: Arzneimittel, Nahrungsergänzungsmittel, Medizinprodukt oder Kosmetikum: welche Sicherheitsregeln gelten, wer was meldet und woran Consumer-Health-Unternehmen scheitern", https://doi.org/10.5281/zenodo.PENDING_ID_2026-12_wp52-pv-otc-borderline-products_de
```

Related work: `https://doi.org/10.5281/zenodo.PENDING_ID_2026-12_wp52-pv-otc-borderline-products_de` · relation: *Is original form of*

### German edition · `de/2026-12_wp52-pv-otc-borderline-products_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Pharmakovigilanz für OTC- und Grenzprodukte: Arzneimittel, Nahrungsergänzungsmittel, Medizinprodukt oder Kosmetikum: welche Sicherheitsregeln gelten, wer was meldet und woran Consumer-Health-Unternehmen scheitern
Publication date:  2026-12-21
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; OTC-Arzneimittel; Grenzprodukte; Medizinprodukte; Kosmetovigilanz; Nahrungsergänzungsmittel; Kombinationsprodukt; Consumer Health
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Ein OTC-Arzneimittel hat nach Titel IX der Richtlinie 2001/83/EG dieselben Pharmakovigilanzpflichten wie ein verschreibungspflichtiges; anders sind nur die Quellen der Meldungen. Schwieriger wird es an den Grenzen, wo ein Unternehmen Arzneimittel, Nahrungsergänzungsmittel, Medizinprodukte und Kosmetika nebeneinander verkauft. Das Whitepaper erklärt, wie die Einstufung bestimmt, welches Sicherheitssystem gilt, vergleicht die Pflichten der vier Regelwerke (ICSRs an EudraVigilance nach GVP-Modul VI, Meldungen schwerwiegender Vorkommnisse nach Verordnung (EU) 2017/745, ernste unerwünschte Wirkungen nach Verordnung (EG) Nr. 1223/2009, Rücknahme und Information bei nicht sicheren Lebensmitteln nach Verordnung (EG) Nr. 178/2002), behandelt Kombinationen aus Arzneimittel und Medizinprodukt nach Artikel 117 MDR, schlägt ein Routing für eine gemeinsame Verbraucherhotline vor und nennt die Schwächen, die Audits und Inspektionen in gemischten Portfolios finden, mit einem Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 52, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Pharmacovigilance for OTC and Borderline Products: Medicine, food supplement, medical device or cosmetic: which safety rules apply, who reports what, and where consumer health companies get caught", https://doi.org/10.5281/zenodo.PENDING_ID_2026-12_wp52-pv-otc-borderline-products_en; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.PENDING_ID_2026-12_wp52-pv-otc-borderline-products_en` · relation: *Is variant form of*

---

## White Paper 53: Business Continuity in Pharmacovigilance

### English edition · `en/2026-12_wp53-pv-business-continuity_en.pdf`

```text
Resource type:     Publication > Working paper
Title:             Business Continuity in Pharmacovigilance: What happens when the safety database, a service provider or the QPPV fails: critical processes, minimum service, fall-back procedures and how to test them
Publication date:  2026-12-21
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          eng
Version:           Version 1.0
Keywords:          pharmacovigilance; business continuity; GVP Module I; safety database; EudraVigilance; QPPV; service providers; PSMF
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Reporting deadlines continue when systems fail. GVP Module I asks marketing authorisation holders to identify critical pharmacovigilance processes and to keep risk-based business continuity plans with back-up systems for the urgent exchange of information. This paper lists the critical processes and how long each can stop, describes six scenarios (safety database outage, EudraVigilance gateway failure, cyberattack, QPPV and deputy unavailable, service provider exit or insolvency, loss of a site) with the first 24 hours and the way back, sets out the exit clauses a PV service contract needs under Implementing Regulation (EU) 2025/1466, places the plan in the quality system next to NIS2 (Directive (EU) 2022/2555), and proposes a yearly test programme, with typical weaknesses and a self-check.

Originally published by Schilling Vigilance at https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper No. 53, Version 1.0). German edition: "Business Continuity in der Pharmakovigilanz: Was passiert, wenn Safety-Datenbank, Dienstleister oder QPPV ausfallen: kritische Prozesse, Mindestbetrieb, Notfallverfahren und wie man sie testet", https://doi.org/10.5281/zenodo.PENDING_ID_2026-12_wp53-pv-business-continuity_de
```

Related work: `https://doi.org/10.5281/zenodo.PENDING_ID_2026-12_wp53-pv-business-continuity_de` · relation: *Is original form of*

### German edition · `de/2026-12_wp53-pv-business-continuity_de.pdf`

```text
Resource type:     Publication > Working paper
Title:             Business Continuity in der Pharmakovigilanz: Was passiert, wenn Safety-Datenbank, Dienstleister oder QPPV ausfallen: kritische Prozesse, Mindestbetrieb, Notfallverfahren und wie man sie testet
Publication date:  2026-12-21
Creators:          Family name: Schilling | Given names: Reinhold J. | ORCID: 0009-0007-7827-3286 | Affiliation: Schilling Vigilance
Language:          deu
Version:           Version 1.0
Keywords:          Pharmakovigilanz; Business Continuity; GVP-Modul I; Safety-Datenbank; EudraVigilance; QPPV; Dienstleister; PSMF
License:           Creative Commons Attribution 4.0 International
```

Description:

```text
Meldefristen laufen weiter, wenn Systeme ausfallen. GVP-Modul I verlangt, dass Zulassungsinhaber kritische Pharmakovigilanzprozesse bestimmen und risikobasierte Business-Continuity-Pläne mit Ausweichsystemen für den dringenden Informationsaustausch vorhalten. Das Whitepaper nennt die kritischen Prozesse und wie lange jeder stillstehen darf, beschreibt sechs Szenarien (Ausfall der Safety-Datenbank, Störung des EudraVigilance-Gateways, Cyberangriff, QPPV und Stellvertretung nicht erreichbar, Ausstieg oder Insolvenz des Dienstleisters, Verlust eines Standorts) mit den ersten 24 Stunden und dem Weg zurück, beschreibt die Ausstiegsklauseln eines PV-Dienstleistungsvertrags nach Durchführungsverordnung (EU) 2025/1466, ordnet den Plan neben NIS2 (Richtlinie (EU) 2022/2555) ins Qualitätssystem ein und schlägt ein jährliches Testprogramm vor, mit typischen Schwächen und einem Selbstcheck.

Erstveröffentlichung durch Schilling Vigilance unter https://schilling-vigilance.com/publications/white-papers (Schilling Vigilance White Paper Nr. 53, Version 1.0). Deutsche Fassung der englischen Originalausgabe "Business Continuity in Pharmacovigilance: What happens when the safety database, a service provider or the QPPV fails: critical processes, minimum service, fall-back procedures and how to test them", https://doi.org/10.5281/zenodo.PENDING_ID_2026-12_wp53-pv-business-continuity_en; bei Abweichungen ist die englische Fassung maßgeblich.
```

Related work: `https://doi.org/10.5281/zenodo.PENDING_ID_2026-12_wp53-pv-business-continuity_en` · relation: *Is variant form of*

---

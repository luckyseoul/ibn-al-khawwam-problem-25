# Ibn al-Khawwām, Problem 25: changes from the uploaded draft (pp. 1–4)

Split out of the combined "Three historical problems" draft on 16 Dec 2026 as a standalone note.

## Split
- New title "Two rational splits in Ibn al-Khawwām's Problem 25", an abstract, and numbered sections 1–4 (the old page titles).
- Per-page grey notes merged into one Notes section and a numbered reference list.
- Cross-references to the other notes removed ("The next two independent notes begin on pages 5 and 8", "The next page completes the count"). "Page 1/2" references now point to Sections 1/2.

## Fixes from the review (also in the combined draft)
- Minimality of 17081/2310 scoped to reduced denominator at most 10^7; "no integer target is attainable" added.
- Rashed cited only as discussing the problem; Derouiche, arXiv:2511.08400 (2025) cited.
- Group computation credited to Blanc–Canci–Elkies, Remark 4.9; LMFDB regulator equals the height of P, so P generates.
- ĥ(P) = 0.26013 noted as half the LMFDB/PARI value.
- New paragraph on the slow D(B) asymptotic: main term ~0.6 at 10^7 against D = 1, below one until past 10^13.

## For you to confirm
- Fazlıoğlu and Rashed page numbers (not reachable here).
- Reference titles for Blanc–Canci–Elkies and the TDV entry were filled in from the citations; worth a glance.
- verify_splits.py is cited from your bundle, which was not uploaded. scripts/ holds independent checks.

## scripts/
splits.py (example, formula (1), counts to 10^7), curve.py (curve, maps, rank, height in PARI/GP), doubles.py, muU.py, with outputs.

## Layout and author block (16 Dec 2026, after first Zenodo release)
- Author line added under the title: Nicholas Perry, ORCID 0009-0006-4412-4445 (linked), Independent researcher, Council Bluffs, Iowa. PDF metadata now names the author and title.
- Layout changed from the uploaded draft's style to the style of the earlier published notes: navy sans-serif title and numbered sections, theorem statements in shaded boxes, "Research draft" running header, author name in the footer.
- The footer "Independent draft · Historical priority unverified" and the closing "not been peer reviewed" sentence are replaced by the standard line "Prepared with AI assistance in the research, writing and code. Independent review is pending."
- No mathematical content changed.

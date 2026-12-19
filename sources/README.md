# Source library - APGCL Assistant Manager (Electrical), APSC Advt. 09/2026

Organised copy of the raw `dump/` folder (the dump itself is kept as it is).
This folder is git-ignored: it holds exam papers and personal documents and never goes to GitHub.

## Folders

| Folder | What is in it |
|---|---|
| 01_syllabus | Official APSC syllabus for this post: Paper-I Electrical (9 sections), Paper-II General Studies |
| 02_notification | APSC advertisement 09/2026 |
| 03_apsc_papers | The three 2023 APSC Assistant Manager electrical papers (APDCL, APGCL, AEGCL). These are the closest source: APSC repeats its own questions. |
| 04_gate_ee | GATE EE papers 2007-2026, copied from `dump/EE`. 2013 file has booklet codes A-D (use code A). 2014 file has Sets 1-3. 2015 and 2016 files have Sets 1-2. 2017 has two files. 2007-2011, 2015, 2017, 2019-2021 are scans (read with OCR). 2015 PDF shows the official answers. |
| 05_ese_prelims_ee | UPSC Engineering Services Prelims, Paper-II (Electrical), 2017-2026, complete. All are scans: read with OCR and checked by eye. |
| 06_analysis_notes | Earlier analysis of the 2023 papers, the 2026 "source of truth" plan, book guide |
| 07_extracted | Questions pulled out of the papers, chapter by chapter, checked against page images. `circuits_ch1/` = Electric Circuits Chapter 1 (APSC 5, ESE 25, GATE EE 34) with question crops. These feed the database. |
| 90_not_for_am | Files for other posts (Junior Manager syllabus, Advt. 10/2026). Not used for this exam. |
| 99_personal_do_not_share | Application form, Form A, tax receipt. Never upload or share. |

## How the ESE years were identified
The files had generic names. Year from the booklet header (OCR) and confirmed by the scan date in the PDF,
which is always one or two days after that year's ESE Prelims:
2017 (scanned 9 Jan 2017), 2018 (11 Jan 2018), 2019 (8 Jan 2019), 2020 (6 Jan 2020), 2021 (19 Jul 2021),
2022 (21 Feb 2022), 2023 (20 Feb 2023), 2024 (19 Feb 2024), 2025 (9 Jun 2025), 2026 (9 Feb 2026).

Original names: 2017 electrical-engineering-4, 2018 electrical-engineering-paper-1, 2019 electrical-engineering-paper,
2020 electrical-engineering-3, 2021 electrical-engineering-2-1, 2022 electrical-engineering-1-1, 2023 electrical-engineering-5,
2024 paper-ii-electrical-engineering-2-1, 2025 paper-ii-electrical-engineering-1-1, 2026 AKAPN9720A_2026.

## Known issues in the files
- GATE EE 2010 PDF: cover page says 2014, the questions are 2010.
- GATE EE 2020 PDF: scanned images only (no text layer).
- GATE EE 2022, 2023, 2024, 2026: the last questions were not readable by the Drive text reader; read from the PDF directly.
- APDCL 2023 second copy: images only; same paper as the Series B copy.

## To add (still missing)
- GATE EE before 2007 (1991-2006): not in the dump; collected question by question from the web, with the page linked per question.
- ESE objective papers before 2017 (old Paper-I/II objective): not in the dump; collected from the web where fully readable.
- Official answer keys: GATE (IIT keys) and ESE (UPSC keys) - add the key PDFs here if you have them.

## Processing status (Electric Circuits)
| Source | Status |
|---|---|
| APSC 2023 (3 papers) | Tagged by topic. Chapter 1 done. |
| GATE EE 2007-2026 | Tagged by topic. All papers OCR'd/split. Chapter 1 done (checked against page images). |
| ESE Prelims 2017-2026 | Identified, column-OCR'd, split (about 95% of question numbers found). Chapter 1 done. |
| GATE EE 1991-2006 | Web (examside), checked by screenshot. Chapter 1 done. |
| ESE before 2017, GATE EC 1-mark | Not started (optional extra pools). |

## Where the finished content lives
The question lists in `07_extracted/` are working files. The final, checked notes and questions are in the repo under
`content/electric-circuits/` (they are loaded into the database from there).

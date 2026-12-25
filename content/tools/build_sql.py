"""Turn the content files of one subject into a repeatable Flyway migration.

    python3 content/tools/build_sql.py electric-circuits

reads   content/<subject>/chapters.yml, the chapter folders (notes/*.md, questions-*.yml, figures/*.svg)
writes  src/main/resources/db/migration/R__content_<subject_with_underscores>.sql

The migration is idempotent (upserts by natural keys), so Flyway re-runs it whenever the content changes.
Never hand-edit the generated SQL: edit the content files and run this script again.
"""
import math
import glob
import os
import re
import sys

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TAG = "$ppimport$"


def q(s):
    """SQL string literal (standard_conforming_strings = on: only quotes need doubling)."""
    if s is None:
        return "NULL"
    if isinstance(s, bool):
        return "TRUE" if s else "FALSE"
    if isinstance(s, (int, float)):
        return repr(s)
    s = str(s)
    if TAG in s:
        raise ValueError("content contains the reserved tag " + TAG)
    return "'" + s.replace("'", "''") + "'"


def figure_keys(md):
    return re.findall(r"\(fig:([a-z0-9-]+)\)", md or "")


SOLUTIONS = os.path.join(ROOT, "content", "solutions")


def solution_of(key, short):
    """The full solution content/solutions/<key>.md when it is written, else the short one of the question file."""
    f = os.path.join(SOLUTIONS, key + ".md")
    if not os.path.exists(f):
        return short.strip() + "\n"
    md = open(f, encoding="utf-8").read().strip() + "\n"
    assert "$" + "{" not in md, "Flyway placeholder in " + f
    return md


def figure_svg(fk, figures_dir):
    """A figure of a question; those of the full solutions (sol-...) lie beside them, in content/solutions/figures."""
    d = os.path.join(SOLUTIONS, "figures") if fk.startswith("sol-") else figures_dir
    return open(os.path.join(d, fk + ".svg"), encoding="utf-8").read()


def summary_of(stem):
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", stem)
    s = re.sub(r"[*_`#>]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= 160 else s[:157].rsplit(" ", 1)[0] + "..."


def source_meta(code):
    m = re.match(r"([A-Z]+)-(\d{4})", code)
    exam, year = m.group(1), int(m.group(2))
    kind = {"GATE": "GATE", "ESE": "ESE"}.get(exam, "STATE")
    title = {"ESE": f"UPSC ESE Prelims {year}, Paper II (Electrical)", "GATE": f"GATE EE {year}",
             "APGCL": f"APSC APGCL Assistant Manager (Electrical) {year}", "APDCL": f"APSC APDCL Assistant Manager (Electrical) {year}",
             "AEGCL": f"APSC AEGCL Assistant Manager (Electrical) {year}", "UTO": f"APSC Urban Tech Officer (Electrical) {year}",
             "FOREST": f"APSC Forest Ranger (Electrical) {year}", "JEPHE": f"APSC Junior Engineer PHE (Electrical) {year}",
             "AEPHE": f"APSC Assistant Engineer PHE (Electrical) {year}", "EIPED": f"APSC Electrical Inspector, PED {year}",
             "JMAPGCL": f"APSC APGCL Junior Manager (Electrical) {year}", "JMAEGCL": f"APSC AEGCL Junior Manager (Electrical) {year}",
             "APGCLGS": f"APSC APGCL Assistant Manager {year}, Paper II (General Studies)", "APDCLGS": f"APSC APDCL Assistant Manager {year}, Paper II (General Studies)",
             "AEGCLGS": f"APSC AEGCL Assistant Manager {year}, Paper II (General Studies)", "APDCLHRGS": f"APSC APDCL Assistant Manager (HR) {year}, Paper II (General Studies)",
             "EIPEDGS": f"APSC Electrical Inspector, PED {year}, General Studies part"}.get(exam)
    return kind, exam, year, title


def one_block(out):
    """The whole file as ONE plpgsql block, so Flyway sends it to the database in one round trip.

    Statement by statement, a content file took over 100 s from AWS Lambda (one network round trip each) and broke the
    130 s start-up limit. Every DO block's body and every plain statement go, in order, into a single DO block.
    """
    head, body = [], []
    for s in out:
        t = s.strip()
        if not t:
            continue
        if t.startswith("--") and not body:
            head.append(t)
            continue
        if t.startswith(f"DO {TAG}"):
            lines = t.split("\n")
            assert lines[1].startswith("DECLARE") and lines[2] == "BEGIN" and lines[-1] == f"END {TAG};", lines[:3]
            body.append("\n".join(lines[3:-1]))
        else:
            body.append(t)
    return head + ["", f"DO {TAG}", "DECLARE qid int; subj int; tid int;", "BEGIN"] + body + [f"END {TAG};"]


# ---- time of a chapter mock ----
# Each question gets its own time, by kind (see content/analysis/README.md, "Test timing"):
#   L  one-liner: a theory question (GATE 1-mark theory included), not a GATE 2-mark one
#   G1 GATE 1-mark numerical, or any other numerical of difficulty 1-2
#   G2 GATE 2-mark, or any other numerical of difficulty 3
# GATE pace: 180 min for 100 marks = 1.8 min a mark, so G1 = 1.8, G2 = 3.6.
# APSC pace: fitted to the real APGCL 2023 paper (37 L, 29 G1, 34 G2 in 120 min) with L = 0.5 min:
#   37 x 0.5 + 29 x t1 + 34 x 2 t1 = 120  ->  t1 = 101.5 / 97 = 1.046, t2 = 2.093.
# PYQ mocks use the GATE pace (learn to solve them properly), MIX mocks the APSC pace (speed practice),
# FRESH mocks the middle of the two.
PACE = {
    "GATE": {"L": 0.5, "G1": 1.8, "G2": 3.6},
    "APSC": {"L": 0.5, "G1": 101.5 / 97, "G2": 203 / 97},
}
PACE["MID"] = {k: (PACE["GATE"][k] + PACE["APSC"][k]) / 2 for k in PACE["GATE"]}
PACE_OF_VARIANT = {"PYQ": "GATE", "FRESH": "MID", "MIX": "APSC"}


def question_kind(it):
    gate = [int(s["marks"]) for s in it.get("sources", []) if str(s.get("code", "")).startswith("GATE") and s.get("marks")]
    if gate:
        return "G2" if max(gate) >= 2 else ("L" if it["nature"] == "THEORY" else "G1")
    if it["nature"] == "THEORY":
        return "L"
    return "G2" if it.get("difficulty") == 3 else "G1"


def mock_minutes(variant, items):
    pace = PACE[PACE_OF_VARIANT[variant]]
    return max(1, math.ceil(sum(pace[question_kind(it)] for it in items) - 1e-9))


def main(subject):
    base = os.path.join(ROOT, "content", subject)
    plan = yaml.safe_load(open(os.path.join(base, "chapters.yml")))
    S = f"(SELECT id FROM subject WHERE slug = {q(subject)})"
    out = [
        f"-- GENERATED by content/tools/build_sql.py from content/{subject}/ . Do not edit by hand.",
        "-- Repeatable migration: upserts chapters, topics, notes, figures and questions by natural keys.",
        "",
    ]

    questions, notes_by_topic, chapter_of_topic, mocks = [], {}, {}, []
    for ch in plan["chapters"]:
        for t in ch.get("topics", []):
            chapter_of_topic[t["slug"]] = ch["slug"]
        if ch.get("dir"):
            # a chapter not written yet (crash course) keeps its old topics; its questions are tagged to them
            for t in ch.get("legacy_topics", []):
                chapter_of_topic.setdefault(t, ch["slug"])
            d = os.path.join(base, ch["dir"])
            for t in ch.get("topics", []):
                notes_by_topic[t["slug"]] = open(os.path.join(d, "notes", t["note"]), encoding="utf-8").read().strip() + "\n"
            files = sorted(glob.glob(os.path.join(d, "questions-*.yml"))) + sorted(glob.glob(os.path.join(d, "practice-*.yml")))
            for f in files:
                practice = os.path.basename(f).startswith("practice-")
                for item in yaml.safe_load(open(f, encoding="utf-8")) or []:
                    item["_dir"] = d
                    item["_origin"] = "PRACTICE" if practice else "PYQ"
                    item.setdefault("sources", [])
                    assert bool(item["sources"]) != practice, "practice questions have no sources, exam questions need one: " + item["key"]
                    questions.append(item)
            mf = os.path.join(d, "mocks.yml")
            if os.path.exists(mf):
                for m in yaml.safe_load(open(mf, encoding="utf-8")) or []:
                    m["_chapter"] = ch["slug"]
                    mocks.append(m)

    # ---- sources ----
    codes = sorted({s["code"] for it in questions for s in it["sources"]})
    out.append("-- sources")
    for code in codes:
        kind, exam, year, title = source_meta(code)
        out.append(f"INSERT INTO source(code, kind, exam, year, title) VALUES ({q(code)}, {q(kind)}, {q(exam)}, {year}, {q(title)}) "
                   f"ON CONFLICT (code) DO NOTHING;")

    # ---- chapters and topics ----
    out.append("\n-- chapters")
    for ch in plan["chapters"]:
        if ch.get("part"):  # a named part of the paper (Paper II GS); other subjects leave it out and keep part NULL
            out.append(
                f"INSERT INTO chapter(subject_id, name, slug, sort_order, description, part) VALUES ({S}, {q(ch['name'])}, {q(ch['slug'])}, "
                f"{ch['sort']}, {q(ch.get('description'))}, {q(ch['part'])}) ON CONFLICT (subject_id, slug) DO UPDATE SET name = EXCLUDED.name, "
                f"sort_order = EXCLUDED.sort_order, description = EXCLUDED.description, part = EXCLUDED.part, updated_at = now();")
            continue
        out.append(
            f"INSERT INTO chapter(subject_id, name, slug, sort_order, description) VALUES ({S}, {q(ch['name'])}, {q(ch['slug'])}, "
            f"{ch['sort']}, {q(ch.get('description'))}) ON CONFLICT (subject_id, slug) DO UPDATE SET name = EXCLUDED.name, "
            f"sort_order = EXCLUDED.sort_order, description = EXCLUDED.description, updated_at = now();")
    out.append("\n-- topics")
    for ch in plan["chapters"]:
        C = f"(SELECT id FROM chapter WHERE subject_id = {S} AND slug = {q(ch['slug'])})"
        for k, t in enumerate(ch.get("topics", []), 1):
            out.append(
                f"INSERT INTO topic(subject_id, chapter_id, name, slug, sort_order) VALUES ({S}, {C}, {q(t['name'])}, {q(t['slug'])}, {k}) "
                f"ON CONFLICT (subject_id, slug) DO UPDATE SET chapter_id = EXCLUDED.chapter_id, name = EXCLUDED.name, "
                f"sort_order = EXCLUDED.sort_order, updated_at = now();")
        if ch.get("legacy_topics"):
            lst = ", ".join(q(s) for s in ch["legacy_topics"])
            # once a chapter has its own (noted) topics, its old topics list after them
            extra = ", sort_order = 100 + sort_order % 100" if ch.get("topics") else ""
            out.append(f"UPDATE topic SET chapter_id = {C}{extra}, updated_at = now() WHERE subject_id = {S} AND slug IN ({lst});")

    # ---- notes (one concept section per topic) and their figures ----
    out.append("\n-- notes")
    for k, (slug, body) in enumerate(notes_by_topic.items(), 1):
        T = f"(SELECT id FROM topic WHERE subject_id = {S} AND slug = {q(slug)})"
        name = next(t["name"] for ch in plan["chapters"] for t in ch.get("topics", []) if t["slug"] == slug)
        out.append(
            f"INSERT INTO concept_section(topic_id, sort_order, title, body_md, status, slug) VALUES ({T}, 1, {q(name)}, {q(body)}, 'PUBLISHED', 'main') "
            f"ON CONFLICT (topic_id, slug) DO UPDATE SET title = EXCLUDED.title, body_md = EXCLUDED.body_md, status = EXCLUDED.status, "
            f"version = concept_section.version + 1, updated_at = now() WHERE concept_section.body_md IS DISTINCT FROM EXCLUDED.body_md "
            f"OR concept_section.title IS DISTINCT FROM EXCLUDED.title;")
        CS = f"(SELECT cs.id FROM concept_section cs WHERE cs.topic_id = {T} AND cs.slug = 'main')"
        ch_dir = next(os.path.join(base, c["dir"]) for c in plan["chapters"] if c["slug"] == chapter_of_topic[slug])
        for n, fk in enumerate(figure_keys(body), 1):
            svg = open(os.path.join(ch_dir, "figures", fk + ".svg"), encoding="utf-8").read()
            out.append(
                f"INSERT INTO figure(concept_section_id, storage_key, svg, sort_order) VALUES ({CS}, {q(fk)}, {q(svg)}, {n}) "
                f"ON CONFLICT (storage_key) DO UPDATE SET concept_section_id = EXCLUDED.concept_section_id, question_id = NULL, "
                f"svg = EXCLUDED.svg, sort_order = EXCLUDED.sort_order;")

    # ---- questions ----
    out.append("\n-- questions")
    seen = set()
    for it in questions:
        key = it["key"]
        assert key not in seen, "duplicate key " + key
        seen.add(key)
        assert it["topic"] in chapter_of_topic, "unknown topic " + it["topic"]
        typ = it["type"]
        opts = it.get("options") or []
        if typ in ("MCQ", "MSQ"):
            assert len(opts) >= 2 and any(o.get("correct") for o in opts), "no correct option in " + key
        if typ == "NAT":
            assert it.get("nat"), "NAT without range in " + key
        nat = it.get("nat") or {}
        if it["_origin"] == "PRACTICE":
            assert typ == "MCQ" and len(opts) == 4, "practice questions are 4-option MCQs (APSC format): " + key
        if typ == "NAT" and opts:
            assert len(opts) == 4 and sum(bool(o.get("correct")) for o in opts) == 1, "NAT test options need 4 with one correct: " + key
        # MSQ in APSC style: a single-answer MCQ version with combination options ("1 and 3 only"), table question_mcq_option
        mcq_opts = it.get("mcq_options") or []
        if mcq_opts:
            assert typ == "MSQ", "mcq_options are only for MSQ questions: " + key
            assert len(mcq_opts) == 4 and sum(bool(o.get("correct")) for o in mcq_opts) == 1, "MSQ mcq_options need 4 with one correct: " + key
            assert [o["label"] for o in mcq_opts] == ["A", "B", "C", "D"], "MSQ mcq_options are labelled A-D: " + key
        stem, sol = it["stem"].strip() + "\n", solution_of(key, it["solution"])
        # the one-line summary keeps its stored text; a `summary` written on the question replaces it
        summary = q(it["summary"]) if it.get("summary") else f"COALESCE(NULLIF(summary, ''), {q(summary_of(stem))})"
        pairs = ", ".join(f"({q(s['code'])}, {q(str(s['q']))})" for s in it["sources"]) or "(NULL, NULL)"
        blk = [f"DO {TAG}", "DECLARE qid int; subj int; tid int;", "BEGIN",
               f"  SELECT id INTO subj FROM subject WHERE slug = {q(subject)};",
               f"  SELECT id INTO tid FROM topic WHERE subject_id = subj AND slug = {q(it['topic'])};",
               f"  SELECT id INTO qid FROM question WHERE content_key = {q(key)};",
               "  IF qid IS NULL THEN",
               "    SELECT qs.question_id INTO qid FROM question_source qs JOIN source s ON s.id = qs.source_id",
               "      JOIN question x ON x.id = qs.question_id",
               f"      WHERE (s.code, qs.q_no) IN ({pairs}) AND x.content_key IS NULL",
               "      ORDER BY qs.question_id LIMIT 1;",
               "  END IF;",
               "  IF qid IS NULL THEN",
               "    INSERT INTO question(subject_id, topic_id, nature, summary, stem_md, solution_md, status, answer_type, nat_min, nat_max,",
               "                         difficulty, answer_status, content_key, origin)",
               f"    VALUES (subj, tid, {q(it['nature'])}, {q(it.get('summary') or summary_of(stem))}, {q(stem)}, {q(sol)}, 'READY', {q(typ)}, "
               f"{q(nat.get('min'))}, {q(nat.get('max'))}, {it.get('difficulty', 2)}, {q(it['status'])}, {q(key)}, {q(it['_origin'])}) RETURNING id INTO qid;",
               "  ELSE",
               f"    UPDATE question SET subject_id = subj, topic_id = tid, nature = {q(it['nature'])}, "
               f"summary = {summary}, stem_md = {q(stem)}, solution_md = {q(sol)}, status = 'READY', "
               f"answer_type = {q(typ)}, nat_min = {q(nat.get('min'))}, nat_max = {q(nat.get('max'))}, difficulty = {it.get('difficulty', 2)}, "
               f"answer_status = {q(it['status'])}, content_key = {q(key)}, origin = {q(it['_origin'])}, updated_at = now() WHERE id = qid;",
               "  END IF;"]
        for s in it["sources"]:
            primary = s.get("primary", len(it["sources"]) == 1)
            blk.append(
                f"  INSERT INTO question_source(source_id, q_no, question_id, marks, is_primary, source_url) VALUES "
                f"((SELECT id FROM source WHERE code = {q(s['code'])}), {q(str(s['q']))}, qid, {q(s.get('marks'))}, {q(bool(primary))}, {q(s.get('url'))}) "
                f"ON CONFLICT (source_id, q_no) DO UPDATE SET question_id = EXCLUDED.question_id, marks = EXCLUDED.marks, "
                f"is_primary = EXCLUDED.is_primary, source_url = EXCLUDED.source_url;")
        # a practice question has no exam source: drop any paper link it kept from when it was filed as a PYQ
        # (uto-2025-73 moved to a practice file on 24 Dec 2026 and still showed as UTO 2025 Q73)
        if it["_origin"] == "PRACTICE":
            blk.append("  DELETE FROM question_source WHERE question_id = qid;")
        # placeholder numbers ("~slug", used before a paper was in the dump) are dropped once the item gives the real number
        kept = ", ".join(q(str(s["q"])) for s in it["sources"]) or "NULL"
        blk.append(f"  DELETE FROM question_source WHERE question_id = qid AND q_no LIKE '~%' AND q_no NOT IN ({kept});")
        labels = [o["label"] for o in opts]
        blk.append(f"  DELETE FROM question_option WHERE question_id = qid"
                   + (f" AND label NOT IN ({', '.join(q(l) for l in labels)});" if labels else ";"))
        for o in opts:
            blk.append(f"  INSERT INTO question_option(question_id, label, body_md, is_correct) VALUES (qid, {q(o['label'])}, {q(str(o['md']))}, "
                       f"{q(bool(o.get('correct')))}) ON CONFLICT (question_id, label) DO UPDATE SET body_md = EXCLUDED.body_md, is_correct = EXCLUDED.is_correct;")
        blk.append("  DELETE FROM question_mcq_option WHERE question_id = qid;")
        for o in mcq_opts:
            blk.append(f"  INSERT INTO question_mcq_option(question_id, label, body_md, is_correct) VALUES (qid, {q(o['label'])}, "
                       f"{q(str(o['md']))}, {q(bool(o.get('correct')))});")
        fkeys = []
        for md in [stem, sol] + [str(o["md"]) for o in opts] + [str(o["md"]) for o in mcq_opts]:
            for fk in figure_keys(md):
                if fk not in fkeys:
                    fkeys.append(fk)
        for n, fk in enumerate(fkeys, 1):
            svg = figure_svg(fk, os.path.join(it["_dir"], "figures"))
            blk.append(f"  INSERT INTO figure(question_id, storage_key, svg, sort_order) VALUES (qid, {q(fk)}, {q(svg)}, {n}) "
                       f"ON CONFLICT (storage_key) DO UPDATE SET question_id = EXCLUDED.question_id, concept_section_id = NULL, "
                       f"svg = EXCLUDED.svg, sort_order = EXCLUDED.sort_order;")
        concepts = it.get("concepts") or [it["topic"]]
        blk.append("  DELETE FROM question_concept WHERE question_id = qid;")
        blk.append(f"  INSERT INTO question_concept(question_id, concept_section_id) SELECT qid, cs.id FROM concept_section cs "
                   f"JOIN topic t ON t.id = cs.topic_id WHERE t.subject_id = subj AND cs.slug = 'main' "
                   f"AND t.slug IN ({', '.join(q(c) for c in concepts)});")
        blk.append(f"END {TAG};")
        out.append("\n".join(blk))

    # ---- old current affairs (news: {year, over} on a past question; see CLAUDE.md, "Old current affairs") ----
    news = {it["key"]: it["news"] for it in questions if it.get("news")}
    if news:
        out.append("\n-- old current affairs")
        for k, n in news.items():
            assert set(n) == {"year", "over"} and isinstance(n["over"], bool) and 2000 <= n["year"] <= 2100, f"news of {k} needs year and over"
        rows = ", ".join(f"({q(k)}, {n['year']}, {q(n['over'])})" for k, n in news.items())
        out.append(f"UPDATE question SET news_year = NULL, news_over = FALSE WHERE subject_id = {S} AND news_year IS NOT NULL;")
        out.append(f"UPDATE question x SET news_year = v.y, news_over = v.o FROM (VALUES {rows}) AS v(k, y, o) WHERE x.content_key = v.k;")

    # ---- mock tests (content/<subject>/<chapter>/mocks.yml) ----
    out.append("\n-- mock tests")
    by_key = {it["key"]: it for it in questions}
    for n, m in enumerate(mocks, 1):
        keys = m["questions"]
        assert len(keys) == len(set(keys)), "repeated question in mock " + m["code"]
        for k in keys:
            it = by_key.get(k)
            assert it, f"mock {m['code']}: unknown question {k}"
            assert it["type"] == "MCQ" or (it["type"] == "NAT" and it.get("options")) or (it["type"] == "MSQ" and it.get("mcq_options")), f"mock {m['code']}: {k} has no MCQ form"
            if m["variant"] == "PYQ":
                assert it["_origin"] == "PYQ", f"PYQ mock {m['code']} has our question {k}"
            if m["variant"] == "FRESH":
                assert it["_origin"] == "PRACTICE", f"FRESH mock {m['code']} has exam question {k}"
        minutes = mock_minutes(m["variant"], [by_key[k] for k in keys])
        C = f"(SELECT id FROM chapter WHERE subject_id = {S} AND slug = {q(m['_chapter'])})"
        out.append(
            f"INSERT INTO test(code, title, kind, duration_min, marks_correct, marks_wrong, status, subject_id, chapter_id, variant, description, sort_order) "
            f"VALUES ({q(m['code'])}, {q(m['title'])}, 'CHAPTER', {minutes}, 1, 0.25, 'PUBLISHED', {S}, {C}, {q(m['variant'])}, "
            f"{q(m.get('description'))}, {n}) ON CONFLICT (code) DO UPDATE SET title = EXCLUDED.title, kind = EXCLUDED.kind, "
            f"duration_min = EXCLUDED.duration_min, marks_correct = EXCLUDED.marks_correct, marks_wrong = EXCLUDED.marks_wrong, "
            f"status = EXCLUDED.status, subject_id = EXCLUDED.subject_id, chapter_id = EXCLUDED.chapter_id, variant = EXCLUDED.variant, "
            f"description = EXCLUDED.description, sort_order = EXCLUDED.sort_order, updated_at = now();")
        T = f"(SELECT id FROM test WHERE code = {q(m['code'])})"
        out.append(f"DELETE FROM test_question WHERE test_id = {T};")
        rows = ", ".join(f"({pos}, {q(k)})" for pos, k in enumerate(keys, 1))
        out.append(f"INSERT INTO test_question(test_id, position, question_id, section) SELECT {T}, v.pos, qq.id, NULL "
                   f"FROM (VALUES {rows}) AS v(pos, k) JOIN question qq ON qq.content_key = v.k;")

    # ---- whole past papers as tests (content/<subject>/papers.yml; Paper II GS) ----
    pf = os.path.join(base, "papers.yml")
    papers = (yaml.safe_load(open(pf, encoding="utf-8")) or {}).get("papers", []) if os.path.exists(pf) else []
    if papers:
        out.append("\n-- whole past papers")
    part_of = {ch["slug"]: ch.get("part") for ch in plan["chapters"]}
    for n, p in enumerate(papers, 1):
        by_no = {}
        for it in questions:
            for s in it["sources"]:
                if s["code"] == p["source"]:
                    no = int(s["q"])
                    assert no not in by_no, f"paper {p['code']}: Q{no} written twice ({by_no.get(no, {}).get('key')}, {it['key']})"
                    by_no[no] = it
        assert by_no, f"paper {p['code']}: no question has source {p['source']}"
        for it in by_no.values():
            assert it["type"] == "MCQ", f"paper {p['code']}: {it['key']} is not an MCQ"
        total = p.get("total", 100)
        missing = [k for k in range(1, total + 1) if k not in by_no]
        minutes = max(1, math.ceil(len(by_no) * 1.2 - 1e-9))  # APSC: 100 questions in 2 hours
        desc = f"The whole paper in its own order: {len(by_no)} questions in {minutes} minutes, +1 / -0.25."
        if missing:
            desc += (f" {len(missing)} of its {total} questions are not in the portal yet: "
                     + ", ".join(f"Q{k}" for k in missing) + ".")
        out.append(
            f"INSERT INTO test(code, title, kind, duration_min, marks_correct, marks_wrong, status, subject_id, chapter_id, variant, description, sort_order) "
            f"VALUES ({q(p['code'])}, {q(p['title'])}, 'PYQ_PAPER', {minutes}, 1, 0.25, 'PUBLISHED', {S}, NULL, 'PYQ', {q(desc)}, {1000 + n}) "
            f"ON CONFLICT (code) DO UPDATE SET title = EXCLUDED.title, kind = EXCLUDED.kind, duration_min = EXCLUDED.duration_min, "
            f"marks_correct = EXCLUDED.marks_correct, marks_wrong = EXCLUDED.marks_wrong, status = EXCLUDED.status, "
            f"subject_id = EXCLUDED.subject_id, chapter_id = NULL, variant = EXCLUDED.variant, description = EXCLUDED.description, "
            f"sort_order = EXCLUDED.sort_order, updated_at = now();")
        T = f"(SELECT id FROM test WHERE code = {q(p['code'])})"
        out.append(f"DELETE FROM test_question WHERE test_id = {T};")
        rows = ", ".join(f"({pos}, {q(by_no[k]['key'])}, {q(part_of.get(chapter_of_topic.get(by_no[k]['topic'])))})"
                         for pos, k in enumerate(sorted(by_no), 1))
        out.append(f"INSERT INTO test_question(test_id, position, question_id, section) SELECT {T}, v.pos, qq.id, v.sec "
                   f"FROM (VALUES {rows}) AS v(pos, k, sec) JOIN question qq ON qq.content_key = v.k;")
        print(f"paper {p['code']}: {len(by_no)} questions, {minutes} min, missing {missing}")

    # ---- full Paper II mocks, one per exam (content/<subject>/papers.yml "models") ----
    models = (yaml.safe_load(open(pf, encoding="utf-8")) or {}).get("models", []) if os.path.exists(pf) else []
    if models:
        out.append("\n-- full mocks in an exam's own pattern")
    parts = {ch.get("part") for ch in plan["chapters"]}
    seen = set()
    for n, m in enumerate(models, 1):
        rows_l = []
        for sec in m["sections"]:
            assert sec["part"] in parts, f"model {m['code']}: unknown part {sec['part']}"
            for k in sec["questions"]:
                it = by_key.get(k)
                assert it, f"model {m['code']}: unknown question {k}"
                assert it["type"] == "MCQ", f"model {m['code']}: {k} is not an MCQ"
                assert part_of.get(chapter_of_topic.get(it["topic"])) == sec["part"], f"model {m['code']}: {k} is not a {sec['part']} question"
                assert k not in seen, f"model {m['code']}: {k} is already in another full mock"
                seen.add(k)
                rows_l.append((k, sec["part"]))
        minutes = max(1, math.ceil(len(rows_l) * 1.2 - 1e-9))  # APSC: 100 questions in 2 hours
        out.append(
            f"INSERT INTO test(code, title, kind, duration_min, marks_correct, marks_wrong, status, subject_id, chapter_id, variant, description, sort_order) "
            f"VALUES ({q(m['code'])}, {q(m['title'])}, 'MOCK', {minutes}, 1, 0.25, 'PUBLISHED', {S}, NULL, 'MIX', {q(m.get('description'))}, {2000 + n}) "
            f"ON CONFLICT (code) DO UPDATE SET title = EXCLUDED.title, kind = EXCLUDED.kind, duration_min = EXCLUDED.duration_min, "
            f"marks_correct = EXCLUDED.marks_correct, marks_wrong = EXCLUDED.marks_wrong, status = EXCLUDED.status, "
            f"subject_id = EXCLUDED.subject_id, chapter_id = NULL, variant = EXCLUDED.variant, description = EXCLUDED.description, "
            f"sort_order = EXCLUDED.sort_order, updated_at = now();")
        T = f"(SELECT id FROM test WHERE code = {q(m['code'])})"
        out.append(f"DELETE FROM test_question WHERE test_id = {T};")
        rows = ", ".join(f"({pos}, {q(k)}, {q(sec)})" for pos, (k, sec) in enumerate(rows_l, 1))
        out.append(f"INSERT INTO test_question(test_id, position, question_id, section) SELECT {T}, v.pos, qq.id, v.sec "
                   f"FROM (VALUES {rows}) AS v(pos, k, sec) JOIN question qq ON qq.content_key = v.k;")
        print(f"full mock {m['code']}: {len(rows_l)} questions, {minutes} min")

    # ---- one-off fixes of earlier tagging ----
    out.append("\n-- fixes")
    for fx in plan.get("fixes", []):
        subj = f"(SELECT id FROM subject WHERE slug = {q(fx.get('subject', subject))})"
        target = f"(SELECT id FROM topic WHERE subject_id = {subj} AND slug = {q(fx['topic'])})"
        sets = [f"subject_id = {subj}", f"topic_id = {target}", "updated_at = now()"]
        if fx.get("summary"):
            sets.append(f"summary = {q(fx['summary'])}")
        out.append(f"UPDATE question SET {', '.join(sets)} WHERE id IN (SELECT qs.question_id FROM question_source qs JOIN source s "
                   f"ON s.id = qs.source_id WHERE s.code = {q(fx['source'])} AND qs.q_no = {q(str(fx['q']))}) AND content_key IS NULL "
                   f"AND EXISTS {target};")  # one-off: does nothing once a later chapter has retired that topic

    # ---- clean-up: merged duplicates and retired topics ----
    out.append("\n-- clean-up")
    out.append("DELETE FROM question_link l WHERE NOT EXISTS (SELECT 1 FROM question_source qs WHERE qs.question_id = l.gate_question_id) "
               "OR NOT EXISTS (SELECT 1 FROM question_source qs WHERE qs.question_id = l.state_question_id);")
    out.append("DELETE FROM question q WHERE q.origin = 'PYQ' AND NOT EXISTS (SELECT 1 FROM question_source qs WHERE qs.question_id = q.id) "
               "AND NOT EXISTS (SELECT 1 FROM attempt a WHERE a.question_id = q.id) "
               "AND NOT EXISTS (SELECT 1 FROM user_question_state u WHERE u.question_id = q.id) "
               "AND NOT EXISTS (SELECT 1 FROM test_question tq WHERE tq.question_id = q.id);")
    retire = [s for ch in plan["chapters"] for s in ch.get("retire_legacy_topics", [])]
    empty_any = plan.get("delete_empty_topics", [])  # leftover topics of any subject, removed once they hold nothing
    if empty_any:
        out.append(f"DELETE FROM topic t WHERE t.slug IN ({', '.join(q(s) for s in empty_any)}) "
                   "AND NOT EXISTS (SELECT 1 FROM question x WHERE x.topic_id = t.id) "
                   "AND NOT EXISTS (SELECT 1 FROM concept_section c WHERE c.topic_id = t.id) "
                   "AND NOT EXISTS (SELECT 1 FROM syllabus_item_topic st WHERE st.topic_id = t.id);")
    if retire:
        lst = ", ".join(q(s) for s in retire)
        # R__syllabus runs after this file, so drop the old syllabus links here; the syllabus file names the new topics
        out.append(f"DELETE FROM syllabus_item_topic st USING topic t WHERE st.topic_id = t.id AND t.subject_id = {S} "
                   f"AND t.slug IN ({lst});")
        out.append(f"DELETE FROM topic t WHERE t.subject_id = {S} AND t.slug IN ({lst}) "
                   "AND NOT EXISTS (SELECT 1 FROM question x WHERE x.topic_id = t.id) "
                   "AND NOT EXISTS (SELECT 1 FROM concept_section c WHERE c.topic_id = t.id) "
                   "AND NOT EXISTS (SELECT 1 FROM syllabus_item_topic st WHERE st.topic_id = t.id);")
    # topics we wrote ourselves and later replaced (e.g. the crash quick-note topics): drop their notes, then the topic
    drop = [s for ch in plan["chapters"] for s in ch.get("drop_topics", [])]
    if drop:
        lst = ", ".join(q(s) for s in drop)
        sel = f"SELECT id FROM topic WHERE subject_id = {S} AND slug IN ({lst})"
        out.append(f"DELETE FROM question_concept qc USING concept_section c WHERE qc.concept_section_id = c.id AND c.topic_id IN ({sel});")
        out.append(f"DELETE FROM concept_section c WHERE c.topic_id IN ({sel});")
        out.append(f"DELETE FROM syllabus_item_topic st WHERE st.topic_id IN ({sel});")
        out.append(f"DELETE FROM topic t WHERE t.subject_id = {S} AND t.slug IN ({lst}) "
                   "AND NOT EXISTS (SELECT 1 FROM question x WHERE x.topic_id = t.id) "
                   "AND NOT EXISTS (SELECT 1 FROM todo_item td WHERE td.topic_id = t.id);")
    # a topic with no questions and no notes is not shown in a chapter: a retired topic that cannot be deleted yet
    # (an attempt or a test still points at its questions, or it is named elsewhere) must not sit in the chapter's list
    out.append(f"UPDATE topic t SET chapter_id = NULL, updated_at = now() WHERE t.subject_id = {S} AND t.chapter_id IS NOT NULL "
               "AND NOT EXISTS (SELECT 1 FROM question x WHERE x.topic_id = t.id) "
               "AND NOT EXISTS (SELECT 1 FROM concept_section c WHERE c.topic_id = t.id);")

    dst = os.path.join(ROOT, "src", "main", "resources", "db", "migration", f"R__content_{subject.replace('-', '_')}.sql")
    with open(dst, "w", encoding="utf-8") as f:
        f.write("\n".join(one_block(out)) + "\n")
    print(f"wrote {os.path.relpath(dst, ROOT)}: {len(questions)} questions, {len(notes_by_topic)} notes, {len(codes)} sources, {len(mocks)} mocks")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "electric-circuits")

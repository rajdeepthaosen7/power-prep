# What's new log

The site's **What's new** page (bell at the top right, `/updates`) lists every update, newest first.
Each deployment adds **one file** here. The bell counts the entries a user has not seen yet.

## Adding an entry (every PR that changes the live site)
1. Add `content/updates/YYYY-MM-DD-short-name.yml` (the date you open the PR, in IST; lower-case words with dashes).
2. Run `python3 content/tools/build_updates.py` (writes `src/main/resources/db/migration/R__site_updates.sql`).
3. Commit both. The PR check "What's new entry" fails if a PR changes `src/main/` or `content/` without an entry
   (label `no-update-entry` skips it) or if the SQL was not rebuilt.

Several PRs that belong together (for example one PR per chapter of a rewrite) can share one entry: list them all in `prs`.
A change in **power-prep-web** only goes live on its own, so its entry goes into the next power-prep PR (or a small one),
with the web PR number in `web_prs`.

```yaml
title: Electric Circuits notes rewritten, all 11 chapters   # one line, plain English
deployed: 2026-12-14 11:00     # optional, IST. Leave it out for a new entry: the deploy time is used and kept.
lines:                         # 1 to 3 short lines: what the reader will see, not how it was built
  - Every result is now worked out step by step, with 211 new pictures.
links:                         # where to look; names come from chapters.yml automatically
  - chapter: electric-circuits/node-mesh                  # subject/chapter
  - lesson: electric-circuits/node-mesh/ec3-mesh          # subject/chapter/lesson (topic slug)
    label: "New lesson: Mesh analysis"                    # optional, overrides the name
  - page: /crash                                          # any site path, label required
    label: Crash course
prs: [50, 51]                  # power-prep PR numbers (links to GitHub)
web_prs: [3]                   # power-prep-web PR numbers
```

Rules: no `${` anywhere (Flyway placeholder). The build fails on an unknown subject, chapter or lesson, so a renamed
chapter must also be renamed in old entries. Removing a file removes the entry from the site.

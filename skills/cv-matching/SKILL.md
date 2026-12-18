---
name: cv-matching
description: Tailors a master CV to one JD: requirement-evidence matrix, change map with a budget, tailoring score and gaps. Use when the user asks to prepare an application for a specific vacancy, before rendering.
---

Requires `jd-analysis` first. Only evidence-bank content is used; nothing is invented. Full model: `docs/cv-pipeline.md`; worked example: `examples/cv-pipeline/04-jd-mapping.md`.

1. **Matrix**: one row per key requirement with weight, evidence and status (covered / partial / gap). Cite evidence by the bank story's title or the master KPI; do not depend on ids the bank may not have. Keep it; interview prep reuses it.
2. **Change map**: promote (covered but buried), swap (bank evidence not in the master), reword (same fact, JD vocabulary), gap (write nothing, report), hedge (use the narrower true claim).
3. **Budget**: 1 subtitle, max 3 profile changes, max 5 bullet changes, KPI reorder within the pool. Never change layout, chronology, employers, dates, experience titles or any number not in the bank.
4. **Tailoring score**: 100 x (weight of must-haves evidenced in the first two thirds of the document) / (weight of all must-haves). Must-have 2, nice-to-have 1. Partial evidence counts at 50% of its weight, a gap at 0%. Always list gaps and partials next to the score, plus the value the score would have if partials did not count.
5. **Gate**: show matrix, diff, draft profile, score and gaps; wait for explicit confirmation; then generate design CV, ATS CV and letter together, render to images and verify exactly two pages.

---
name: scoring
description: Single source of truth for the vacancy scoring model: hard filters, vetoes, desirability and fit scores, classification bands, ceilings and the fit gate. Load before scoring or classifying any vacancy.
---

Full reference: `docs/scoring.md`. Summary of the reference configuration:

**Hard filters (before scoring)**: configured sector vetoes; functional veto (service delivery to external clients, if you want in-house only); seniority floor; geography tiers and work authorisation; exact duplicates (removed); multi-city postings consolidated into one record; posting older than 45 days is `closed`. Never discard on a label alone; read the JD.

**Score A, desirability**: role and scope 30% · conditions and location 20% · culture 20% (scores, never blocks) · sector 15% · company stability 15%.
**Score B, fit**: direct experience 35% · skills match 25% · quantified evidence 20% · domain 20%.
`score_avg` = mean of A and B.

**Bands**: 8.5+ `priority` · 7.0-8.49 `apply` · 5.0-6.99 `review` · 3.0-4.99 `discard` (warm path lifts to `review`) · below 3 `discard`.

**Gates and ceilings, after the average**: fit < 4.5 means `discard` (unless low fit is only missing data, then low-priority `review`); no real team caps at `review`; unproven early-stage company caps at `review`. A manual override always wins.

**JD verification**: fetch the posting, fall back to search, otherwise score with the alert text and flag `jd_verified: no`. Never invent posting details or default missing dimensions to a midpoint. Score a dimension with no data as a **range** (plausible minimum and maximum), compute `score_avg` for both ends, and classify using the **cautious (lower) end**; say which dimensions are missing and that the class may rise once the JD is verified.

**Output**: scores, classification, recommended master (priority/apply only), `jd_verified`, and a short reason naming any gate or ceiling applied.

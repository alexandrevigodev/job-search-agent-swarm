---
name: jd-analysis
description: Analyses a job description: extracts and weights requirements, normalises skills, detects the dominant function and recommends a master CV. Use before scoring, before recommending a master, or before building the requirement-evidence matrix.
---

1. Obtain the full JD (fetch, then search). If it is unavailable, do not invent; flag `jd_verified: no`.
2. Extract requirements into a table: responsibilities (first three weigh x3), must-haves (x2), nice-to-haves (x1), and conditions (location, mode, pay, team, work authorisation, languages).
3. Normalise skills to a shared vocabulary but keep the JD's exact wording for later rewording.
4. Flag warning signs (individual contributor, unproven company, agency model, no sponsorship, below seniority floor) and pass them to `scoring`.
5. Detect the dominant function with weighted signals and recommend a master (for example `CX`, `PMM`, `DP`). Report near ties instead of forcing a choice.

Output: weighted requirements table, normalised skills, recommended master with reasons, alerts, and missing data.

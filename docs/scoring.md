# Scoring model

Every vacancy that survives the hard filters receives two independent scores from 0 to 10, plus a classification. The weights and thresholds below are a **reference configuration**: tune them to your own search and recalibrate against real outcomes.

## 1. Hard filters (run before any scoring)

A vacancy is classified directly, with no scores, when:

| Filter | Result |
|---|---|
| Sector on your veto list (configurable, keep it short) | `vetoed` |
| Functional veto: the role delivers the function *as a service to external clients* of an agency or consultancy, when you only want in-house roles | `vetoed` |
| Seniority below your floor (for example a plain "Manager" title with no executive scope) | `discard` |
| Geography outside your configured tiers, or on-site in a market where you lack work authorisation and the posting does not offer sponsorship | `discard` |
| Exact duplicate of a tracker row (same job id or URL, or same company + role + city within the window) | removed from inbox, not re-registered |
| Posting older than 45 days | `closed` |

Rules for the filters:

- **Do not discard on a label alone.** A hidden client name or a fixed-term contract is not a reason by itself; read the actual job description.
- **One role, many cities, one record.** If the same company posts the same title in several locations, score once and consolidate locations into one tracker row. A different city is never evidence of a different process.
- A manual override from the user always wins over the automatic result.

## 2. Two scores

### Score A: desirability ("how much do I want it")

| Dimension | Weight |
|---|---|
| Role and scope (title level, P&L or budget ownership, team) | 30% |
| Conditions and location (comp signals, mode, relocation, geography tier) | 20% |
| Culture and values (scores; never blocks on its own) | 20% |
| Sector | 15% |
| Company stability and scale | 15% |

### Score B: fit ("how likely am I to succeed")

| Dimension | Weight |
|---|---|
| Direct experience in the function | 35% |
| Skills match | 25% |
| Quantified achievements relevant to the role | 20% |
| Domain or sector familiarity | 20% |

Score B is judged against the real JD and the master profile, not against an idealised candidate.

`score_avg` = mean of A and B, rounded to one decimal.

## 3. Classification

| `score_avg` | Class |
|---|---|
| 8.5 - 10 | `priority` (apply immediately) |
| 7.0 - 8.49 | `apply` |
| 5.0 - 6.99 | `review` |
| 3.0 - 4.99 | `discard`, unless there is a warm path (referral, recruiter, direct contact) which lifts it to `review` |
| below 3.0 | `discard` |

## 4. Gates and ceilings (applied after the average)

- **Fit gate**: if Score B is below 4.5, the result is `discard` even when the average would say `apply` or `review`. Desirability does not compensate for a low chance of success.
  - Exception: a low B caused by *missing data* (JD not readable, confidential client) is not a real low fit. Mark it `review` with low priority until it can be scored properly.
- **No-team ceiling**: if the JD says "individual contributor" or conditions the team on a future promotion, the maximum class is `review`.
- **Unproven-company ceiling**: an early-stage company without verifiable scale or funding is capped at `review` until evidence of scale is found.
- **Operational-role penalty**: purely operational support or success roles lower Score A (no hard ceiling).

## 5. JD verification

Before scoring a vacancy for real:

1. Fetch the posting URL.
2. If blocked, search for the title and company for secondary sources.
3. If nothing better than the alert email is available, score with what you have and flag `jd_verified: no`. Never invent details of a posting you could not read, and do not default missing dimensions to a neutral midpoint. Score a dimension with no data as a range, compute the average for both ends, classify with the lower end, and say what is missing.

Do not spend web calls on vacancies that a hard filter already discards.

## 6. Master CV recommendation

For `priority` and `apply` classes the screener recommends which master CV fits (see [CV pipeline](cv-pipeline.md)). This is a triage hint; `cv-tailor` makes the final call when a human asks to apply. If the JD sits between two masters, say so instead of forcing one.

## 7. Output fields

```
score_desirability: 0-10
score_fit:          0-10
score_avg:          0-10
classification:     priority | apply | review | discard | vetoed | closed
cv_master_recommended: <code> (priority/apply only)
jd_verified:        yes | no
why:                one or two sentences, including any ceiling or gate that applied
```

## 8. Recalibration

Because `initial_decision` is never overwritten, you can periodically compare initial classes with real outcomes (applied, interviewed, rejected) and adjust weights, gates and the seniority floor. Rejections should carry a one-line lesson in `notes`.

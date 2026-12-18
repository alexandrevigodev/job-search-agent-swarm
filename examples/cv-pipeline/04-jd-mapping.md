# Worked example: matching a master to a job description (fictional)

## The job description (invented)

**Director of Customer Lifecycle, Zephyr Airlines** (fictional)

*Responsibilities*: own the lifecycle programme across email, app and call centre; grow revenue per member; lead a team of 8-12; partner with data science on propensity models; reduce avoidable contact volume.

*Must-have*: 8+ years in CRM or loyalty; proven team leadership; experience with propensity or personalisation models; quantified revenue impact; contact-centre or service automation experience; P&L or budget ownership of EUR 5M+.

*Nice-to-have*: experimentation culture; experience in aviation or travel; international markets.

---

## Step 0: master selection

Weighted signals: lifecycle, loyalty, CRM, contact centre dominate the title and first responsibilities (x3) and must-haves (x2). **Selected master: `CX`**. PMM and DP score well below, so there is no tie to report.

## Step 1: Requirement x Evidence matrix

| # | Requirement | Weight | Evidence | Status |
|---|---|---|---|---|
| 1 | 8+ years in CRM or loyalty | 2 | Aerolux 2021-2023 and earlier roles (master) | Covered |
| 2 | Team leadership (8-12) | 2 | EB-001: team of 9 | Covered |
| 3 | Propensity or personalisation models | 2 | EB-001: next-trip propensity model | Covered |
| 4 | Quantified revenue impact | 2 | EB-002: +11% revenue per active member | Covered |
| 5 | Contact-centre or service automation | 2 | EB-003: 23% contacts automated, EUR 1.8M saving | Covered |
| 6 | P&L or budget ownership of EUR 5M+ | 2 | None in the bank | **Gap** |
| 7 | Experimentation culture | 1 | EB-002 (weekly test calendar), EB-006 | Covered |
| 8 | Aviation or travel experience | 1 | Aerolux (airline) | Covered |
| 9 | International markets | 1 | None verified | **Gap** |

## Step 2: change map (diff shown to the user before generating)

| # | Change | Type | Old | New | Source |
|---|---|---|---|---|---|
| C1 | Subtitle | Reword | "Lifecycle, loyalty and service experience that grows revenue per customer." | "Lifecycle and loyalty programmes across email, app and service channels that grow revenue per member." | Same claim, JD vocabulary |
| C2 | Profile, sentence 2 | Promote | Lists EB-004 (telecom NPS) first | Leads with EB-003 (automation) and EB-001, moves EB-004 to the end | EB-001, EB-003 |
| C3 | KPI strip | Swap | "-1.7pp early-life churn" in slot 6 | "46 tests/year" in slot 6 | EB-006 |
| C4 | Aerolux bullets | Reorder | EB-004-style telecom bullet above the loyalty bullets | EB-001 and EB-003 promoted to top of the Aerolux role | EB-001, EB-003 |
| C5 | Brightline bullets | Swap | Pricing bullet | EB-006 experimentation bullet | EB-006 |

Budget check: profile changes 2 of 3 · bullet changes 3 of 5 · title unchanged · layout untouched.

## Step 3: tailoring score

Total must-have weight: 6 x 2 = 12. Must-haves with evidence on the page: requirements 1 to 5 = 10.

```
tailoring_score = 100 x 10 / 12 = 83
```

(Nice-to-haves are reported separately: 2 of 3 covered.)

## Reported gaps (never filled)

1. **P&L ownership of EUR 5M+**: no verified bullet. Options for the human: add a confirmed story through `experience-bank`, or address it honestly in the cover letter without claiming it.
2. **International markets**: no verified evidence; omitted.

## Cover letter angle

- Block 1: identity plus the differentiator for this role (lifecycle model that cut dormancy without extra discounting).
- Block 2: EB-001 first, EB-003 second, figures exactly as in the master.
- Block 3: one researched fact about the fictional airline, with an interpretation, then the fixed closing line.

## Verification gate

The agent stops here and shows the matrix, the change map, the draft profile and the score. It generates the PDFs only after an explicit confirmation, then renders both versions to images and checks the page count.

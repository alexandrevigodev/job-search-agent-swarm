# profile/resume-master.md (template — fictional data)

> Copy to `profile/resume-master.md`. Read by `screener` (fit score) and `cv-tailor` (tailoring).
> The full worked example for the fictional candidate used across `examples/` is
> [`examples/cv-pipeline/03-masters.md`](../../cv-pipeline/03-masters.md); the evidence it may draw
> on is [`examples/cv-pipeline/02-evidence-bank.md`](../../cv-pipeline/02-evidence-bank.md).

## Candidate

- Name, headline, contact block (one line, no photo, no date of birth, no full postal address).
- Location and work authorisation: [city, country] · [authorisations].

## Masters (one per role family; layout and chronology frozen)

| Code | Positioning | Layout source | Use when the JD asks for |
|---|---|---|---|
| `CX` | Customer Experience Executive | `masters/cx.{design,ats}.*` | CRM, loyalty, retention, omnichannel, contact centre |
| `PMM` | Product Marketing Executive | `masters/pmm.{design,ats}.*` | positioning, pricing, launches, B2B SaaS |
| `DP` | Digital Product Executive | `masters/dp.{design,ats}.*` | web/app product, experimentation, conversion |

- Each master exists in two renderings: **design** (two-page human layout) and **ATS** (single
  column, standard font, reading-order text). Both are rendered by the deterministic script from
  one content module, so they can never drift apart.
- **Frozen**: layout, section order, chronology, employers, dates, experience job titles.
- **Tailorable per vacancy** (budget in `skills/cv-matching`): subtitle, up to 3 executive-profile
  changes, up to 5 bullet swaps/reorders, KPI strip reorder within the pool.
- Open points the candidate has not confirmed are listed here as open points and are never
  asserted in a CV or letter until confirmed.

## Where the content comes from

1. `profile/soar/*.md` — the candidate's own SOAR stories (read-only for agents).
2. Evidence bank (owned by `experience-bank`) — every bullet in a master traces to a bank entry.
3. This file — the index of masters, and nothing else: no claim lives only here.

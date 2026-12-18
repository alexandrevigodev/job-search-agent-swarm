# CV pipeline: from SOAR stories to a tailored application

The pipeline has four layers. Each layer only consumes the one before it, which is what guarantees that nothing in a final CV is invented.

```
SOAR stories  ->  Evidence bank  ->  Master CVs  ->  Tailored CV + cover letter
(you write)       (verified)         (frozen)         (per vacancy, surgical)
```

All examples in `examples/` are fictional.

## Layer 1: SOAR stories (source of truth, human-owned)

A SOAR story is written by the candidate, in their own words, in four parts:

- **S**ituation: context and constraints.
- **O**bjective: what had to be achieved.
- **A**ction: what *the candidate* did (not the team), including decisions.
- **R**esult: the outcome with a number, and the period.

Agents may read the SOAR document but never edit it. See [`examples/cv-pipeline/01-soar-stories.md`](../examples/cv-pipeline/01-soar-stories.md).

## Layer 2: Evidence bank (`experience-bank`)

The bank turns SOAR stories into reusable, tagged bullets. Each entry carries:

`company/project · period · skills demonstrated · bullet · source ("SOAR literal" or "confirmed in chat, date")`

Rules enforced by the `experience-bank` agent:

- Only two admissible sources: literal SOAR text, or a fact the user explicitly confirmed in conversation.
- Every proposed bullet is read back to the user for confirmation before it is saved.
- Contradictions (same project, different numbers) are surfaced to the user; the agent never picks a winner.
- A request like "invent something that sounds good for this job" is refused.
- "I have no verified bullet for this" is a valid and common answer.

See [`examples/cv-pipeline/02-evidence-bank.md`](../examples/cv-pipeline/02-evidence-bank.md).

## Layer 3: Master CVs (frozen, versioned)

Rather than one CV edited ad hoc for every job, the candidate maintains a small set of **masters**, each positioned for a family of roles. Each master exists in two renderings:

- **Design** version: a polished two-page layout for humans.
- **ATS** version: single-column, standard fonts, no decorative elements, for web forms and parsers.

The layout, colours, section order and chronology are frozen. Only a short list of fields may change per vacancy (see layer 4).

Three fictional masters are described in [`examples/cv-pipeline/03-masters.md`](../examples/cv-pipeline/03-masters.md):

| Code | Positioning | Use when the JD asks for |
|---|---|---|
| `CX` | Customer experience and lifecycle | CRM, loyalty, retention, omnichannel, contact centre |
| `PMM` | Product marketing and go-to-market | Positioning, pricing, launches, B2B SaaS |
| `DP` | Digital product and growth | Web/app product, experimentation, conversion |

An optional umbrella master (for example AI-led transformation) can serve recruiter outreach, where one document must work across several searches.

### Master selection

`cv-tailor` detects the dominant function in the JD by counting weighted signals in the title, the first responsibilities and the must-have list:

1. Title and first three responsibilities weigh 3x.
2. Must-have requirements weigh 2x.
3. Nice-to-haves weigh 1x.

The master with the highest weighted signal count wins; a near tie is reported to the user instead of being forced.

## Layer 4: Tailoring (per vacancy, surgical)

### What may change

| Element | Allowed change | Budget |
|---|---|---|
| Title line | One of the canonical master titles only | 1 |
| Subtitle | Reworded to the JD's vocabulary | 1 |
| Executive profile | Rewrite sentences within the 3-part structure | max 3 changes |
| KPI strip | Reorder or swap KPIs from the master's KPI pool | up to 6 slots |
| Bullets | Swap or reorder bullets using bank entries | max 5 changes |

What may **never** change: layout, section order, chronology, employer names and dates, job titles in the experience section, any number not present in the bank.

### The mapping of changes

Tailoring is driven by an explicit mapping from JD signals to edits. It is built in three steps and shown to the human *before* the PDF is generated.

**Step 1: Requirement x Evidence matrix.** Every key JD requirement becomes a row, matched to the bank entry that proves it, or flagged as a gap.

**Step 2: Change map.** Each matrix row that is not already covered prominently in the master becomes a planned edit:

| JD signal | Edit type | Where | Source |
|---|---|---|---|
| Requirement strongly covered but buried in the master | Promote | Move bullet up, or lift its KPI into the KPI strip | Master / bank |
| Requirement covered by a bank entry not in the master | Swap | Replace the weakest bullet in the same role | Bank |
| JD uses different vocabulary for the same skill | Reword | Subtitle and profile sentence | Existing evidence, new wording only |
| Requirement with no evidence | Gap | Nothing is written; reported to the user | n/a |
| Requirement only partially evidenced | Hedge | Use the true, narrower claim | Bank |

**Step 3: Verification gate.** The agent shows the user: the matrix, the change map as a diff (old text vs new text), the draft executive profile, and the **tailoring score**, then waits for an explicit yes.

### Tailoring score

A simple, auditable measure of how well the tailored CV answers the posting:

```
tailoring_score = 100 x (sum of weights of must-haves with evidence on the page)
                        / (sum of weights of all must-haves)
```

Weights: must-have = 2, nice-to-have = 1. Evidence "on the page" means the supporting bullet or KPI is in the top two-thirds of the document. Partial evidence counts at 50% of its weight and a gap at 0%; the report also shows the score without partial credit. The report lists the uncovered requirements as gaps, so the score never hides them.

A worked example is in [`examples/cv-pipeline/04-jd-mapping.md`](../examples/cv-pipeline/04-jd-mapping.md).

## Writing rules enforced by `cv-tailor`

- CV text uses implicit first person: start with the verb, no "I", "my", "me". The cover letter uses explicit first person.
- No negative or comparative statements in the profile ("unlike other leaders", "but not").
- No filler that reads as machine-written ("results-driven", "passionate", "proven track record").
- Every claim of differentiation has a number or a verifiable fact beside it.
- Leadership achievements use verbs of direction ("led", "directed"), not verbs of personal construction ("built"), unless the person really built it with their own hands (for example a personal project).
- Claims the candidate has not confirmed are never stated in a letter, however plausible.
- Typography is a standard font for both CV and letter so the package looks coherent and parses cleanly.

## Rendering and checks

- PDFs are produced by a deterministic script (a templating library with fixed layout parameters), never by free-form generation.
- After rendering, always inspect the pages as images. A script that exits without error is not a verification.
- The page count must be exactly two. If it is not, adjust the spacing parameters the script exposes; never delete content or change the design to make it fit.

## Cover letter: three blocks, one page

1. **Identity and differentiator** for this specific role. No company facts here.
2. **Proof, result first**: context, action, result, with the number as a consequence. At most two employers, with figures taken exactly from the master.
3. **One researched fact about the company**, with an interpretation of what it means, then a short motivation and a fixed closing line.

Maximum one A4 page, four to six paragraphs.

## Final self-check (before handing over)

- Is every bullet traceable to the evidence bank or master?
- Is the profile free of first-person pronouns, negatives and comparisons, sentence by sentence?
- Were the design CV, the ATS CV and the letter all generated in the same run?
- Does the letter avoid reusing an identical company fact from another recent application?
- Is the page count two, verified on the rendered image?

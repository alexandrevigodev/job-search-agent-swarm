<div align="center">

# Job Search Agent Swarm

**A multi-agent job search workflow for [Claude Code](https://claude.com/claude-code):**
job-alert triage, vacancy scoring, SOAR-based tailored CVs and cover letters, application tracking and interview prep, with a **human in the loop** for every external action.

<img src="assets/swarm-flow.svg" alt="Animated diagram of the job search agent swarm: alert emails, discovery agents, screener, tracker, human triage, CV tailor with a SOAR evidence bank, human review, apply" width="100%">

`1 orchestrator` · `9 subagents` · `7 skills` · `files as the message bus` · `MIT`

[Architecture](docs/architecture.md) · [Agents](docs/agents.md) · [Skills](docs/skills.md) · [Scoring](docs/scoring.md) · [CV pipeline](docs/cv-pipeline.md) · [LinkedIn alerts](docs/linkedin-alerts.md) · [Human in the loop](docs/human-in-the-loop.md) · [FAQ](docs/faq.md)

</div>

> A reference architecture, not a turnkey product. It contains no personal data: every name, company, number and CV in the examples is fictional.

## What it does

Senior job searching is a pipeline problem: hundreds of noisy alerts, a few good matches, and a high cost when a tailored application is wrong. This swarm splits the work across specialised AI agents with explicit contracts, so each does one thing well:

| Stage | What happens | Who |
|---|---|---|
| **Discover** | Reads job-alert emails (LinkedIn, Indeed, others) and searches boards, extracting *every* vacancy | `inbox-scout`, `job-scout` |
| **Screen** | Hard filters, then two scores (desirability and fit), then a class: priority / apply / review / discard / vetoed | `screener` |
| **Record** | Every evaluated vacancy is stored once, deduplicated, with a status history | `application-tracker` |
| **Triage** | You see two tables and pick what to pursue (**human gate**) | orchestrator + you |
| **Tailor** | A master CV is adapted to one vacancy using only verified SOAR evidence; cover letter in three blocks | `cv-tailor`, `experience-bank` |
| **Review & apply** | You inspect the change map, tailoring score and gaps, then apply yourself (**human gates**) | you |
| **Follow up** | Status tracking, interview dossiers, recruiter outreach | `application-tracker`, `interview-prep`, `headhunter-scout` |

## Highlights

- **Evidence-first CVs.** Your SOAR stories (Situation, Objective, Action, Result) become a verified evidence bank, the only source of CV content. A requirement with no evidence is reported as a *gap*, never invented. [How the pipeline works →](docs/cv-pipeline.md)
- **JD-to-CV mapping with a budget.** A requirement × evidence matrix produces a change map (promote, swap, reword, hedge, gap) capped at a surgical number of edits, plus a tailoring score. [Worked example →](examples/cv-pipeline/04-jd-mapping.md)
- **No LinkedIn scraping.** Vacancies arrive through the boards' own **email alerts**, read from your mailbox with a read-only connector. No bot on your LinkedIn account, no blocked sessions. [Details →](docs/linkedin-alerts.md)
- **Human in the loop by design.** Six explicit gates; reversible internal work is automatic, anything external waits for a yes. [Details →](docs/human-in-the-loop.md)
- **Explainable scoring.** Hard filters and ceilings run before and after the weighted score, so a high number cannot override a deal-breaker; a separate fit gate stops attractive-but-unwinnable roles crowding the shortlist. [Scoring model →](docs/scoring.md)
- **Everything is a file.** Markdown and CSV under git: inspectable, diffable, revertible.
- **Skills as single source of truth.** Shared rules live in seven skills; agents are forced to read them (declared, mandatory step 0, orchestrator reminder, tested). [Details →](docs/skills.md)

## How it operates

```mermaid
flowchart TD
    U([You]) -->|/job-hunt| O[Orchestrator<br/>main session]
    MAIL[(Job-alert emails<br/>LinkedIn · Indeed · boards)] --> IS
    O -->|level 1| IS[inbox-scout]
    O -->|level 1| JS[job-scout]
    IS --> INBOX[(jobs-inbox.md)]
    JS --> INBOX
    O -->|level 1| SC[screener]
    INBOX --> SC --> INBOX
    O -->|level 1| AT[application-tracker]
    INBOX --> AT --> TRK[(tracker.csv)]
    AT --> BOARD[Task board]
    O --> G1{{"✋ You: triage"}}
    G1 -->|"pursue this one"| CT[cv-tailor]
    SOAR[(SOAR stories)] --> EB[experience-bank] --> CT
    CT --> G2{{"✋ You: review"}}
    G2 --> G3{{"✋ You: apply"}}
    G3 --> AT
    O -.->|status = interview| IP[interview-prep]
    O --> HS[headhunter-scout]
    SK[skills-curator] -.->|proposes only| O
```

Animated version for sharing: [`assets/swarm-flow.mp4`](assets/swarm-flow.mp4) (video) and [`assets/swarm-flow.gif`](assets/swarm-flow.gif). Social card: [`assets/social-preview.png`](assets/social-preview.png).

## The agents

| Agent | Responsibility | Writes to |
|---|---|---|
| `inbox-scout` | Extracts every vacancy from job-alert emails; detects status updates on existing applications | `jobs-inbox.md`, `tracker-updates.md` |
| `job-scout` | Searches job boards and career pages against the search criteria | `jobs-inbox.md` |
| `screener` | Hard filters, two scores, classification | `jobs-inbox.md` (scores only) |
| `application-tracker` | Sole writer of the permanent record; keeps statuses and the task board in sync | `tracker.csv`, task board |
| `cv-tailor` | Tailored CV (design + ATS versions) and cover letter for one vacancy | CV/letter files |
| `experience-bank` | Guardian of the verified achievements bank; refuses to invent | evidence bank |
| `interview-prep` | Company research and interview dossier | prep documents |
| `headhunter-scout` | Outreach and follow-up with executive-search firms | task board |
| `skills-curator` | Audits tool access; proposes changes, never applies them | proposals only |

Full table with inputs, tools and principles: [docs/agents.md](docs/agents.md).

## The skills

`job-hunt` (orchestration) · `scoring` · `jd-analysis` · `cv-matching` · `executive-profile` · `cover-letter` · `agent-governance`. What each contains and who uses it: [docs/skills.md](docs/skills.md).

## Design principles

1. **One writer per artefact.** Only `application-tracker` writes the tracker; only `experience-bank` writes the evidence bank.
2. **The orchestrator delegates, subagents do not.** The platform allows one level of delegation, so every handoff is launched by the main session, also in unattended runs.
3. **Evidence before prose.** CV content comes only from a verified bank. A gap is reported as a gap.
4. **Scores explain, rules decide.** Hard filters and ceilings bound the weighted score.
5. **Human confirmation for anything external.** Applications, emails, invitations and scheduled automations always need an explicit yes.
6. **Everything is a file.** Behaviour is auditable and mistakes are revertible.
7. **Rules live in one place.** Agents have tools; skills have the rules.

## Repository layout

```
agents/            Subagent definitions (copy to .claude/agents/)
skills/            job-hunt + six reusable skills (copy to .claude/skills/)
scripts/           validate.py — checks the invariants this repo documents (run it in CI)
docs/              Architecture, agents, skills, scoring, CV pipeline,
                   LinkedIn alerts, human in the loop, FAQ, publishing kit
examples/          Fictional SOAR stories, evidence bank, masters, JD mapping,
                   and profile/ templates (criteria, email-sources, resume-master)
data/              Sample tracker with fictional rows
assets/            Animated diagram (SVG, MP4, GIF), social card, build scripts
```

## Getting started

1. Copy `agents/*.md` to `.claude/agents/` and every folder in `skills/` to `.claude/skills/` in your own **private** repository.
2. Create `profile/criteria.md`, `profile/resume-master.md` and `profile/email-sources.md` (target roles, geography tiers, vetoes, seniority floor, masters index, exact alert senders), following the fictional templates in [`examples/profile/`](examples/profile/) and [`examples/`](examples/).
3. Write your SOAR stories and build the evidence bank from them. See [CV pipeline](docs/cv-pipeline.md).
4. Set up saved searches with email alerts on your boards ([guide](docs/linkedin-alerts.md)).
5. Connect only the tools you need: email (read-only), optionally calendar and a task board. Each agent lists what it expects in its frontmatter.
6. Validate the copy before running anything: `python3 scripts/validate.py` (the same check this repository runs in CI).
7. Run `/job-hunt`.

## Lessons learned

- A subagent cannot launch another subagent. Early designs that nested discovery, screening and tracking in one background agent failed every time; the fix was moving every delegation to the orchestrator.
- Agents without a shell edit files by string replacement. A global replace on a CSV once corrupted dozens of rows; the orchestrator now re-validates column counts, line endings and duplicates after every write.
- Mixed line endings silently break CSV row counts. Never read a file you are still writing.
- Consolidate the same role posted in several cities into one record.
- Gate on fit (probability of success) separately from desirability.
- Agents skip a separate reference file next to a skill; put the full text in the skill itself.

## Privacy

Run this in a private repository. A working instance holds a CV, an application history and contact details. Never publish `profile/`, `data/` or `generated/` from a real instance. The included `.gitignore` excludes them.

## Related terms

AI job search automation · agentic workflow · multi-agent system · Claude Code subagents and skills · orchestrator-worker pattern · ATS-friendly CV tailoring · cover letter generation · SOAR / STAR achievement stories · applicant tracking · human-in-the-loop AI · job alert email parsing.

## License

MIT. See [LICENSE](LICENSE). If you use or adapt this architecture, a link back is appreciated (see [CITATION.cff](CITATION.cff)).

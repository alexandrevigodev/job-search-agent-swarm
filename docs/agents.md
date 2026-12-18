# Agents

Each agent has one role, an explicit tool allow-list and a written input/output contract. Definitions live in [`agents/`](../agents/) and are meant to be copied to `.claude/agents/`.

| Agent | Role | Reads | Writes | Tools |
|---|---|---|---|---|
| [`inbox-scout`](../agents/inbox-scout.md) | Extracts every vacancy from job-alert emails; detects application updates | mailbox (read-only), `profile/email-sources.md` | `jobs-inbox.md`, `tracker-updates.md` | files + mail read/search |
| [`job-scout`](../agents/job-scout.md) | Searches boards and career pages against your criteria; deduplicates | `profile/criteria.md`, tracker | `jobs-inbox.md` | files + web fetch |
| [`screener`](../agents/screener.md) | Hard filters, two scores, classification, master CV recommendation | inbox, criteria, master CV, skills `scoring` + `jd-analysis` | `jobs-inbox.md` (scores only) | files + web |
| [`application-tracker`](../agents/application-tracker.md) | **Sole writer** of the permanent record; keeps statuses and the task board in sync | inbox, updates | `tracker.csv`, task board | files + board API |
| [`cv-tailor`](../agents/cv-tailor.md) | Tailors a master CV (design + ATS) and writes the cover letter for **one** vacancy | evidence bank, masters, skills `jd-analysis`, `cv-matching`, `executive-profile`, `cover-letter` | `generated/<id>/` | files + shell (render, verify) |
| [`experience-bank`](../agents/experience-bank.md) | Guardian of verified achievements; refuses to invent | your SOAR stories | evidence bank | files |
| [`interview-prep`](../agents/interview-prep.md) | Interview dossier, reusing the requirement-evidence matrix | tracker, matrix | prep documents | files + web search |
| [`headhunter-scout`](../agents/headhunter-scout.md) | Outreach and follow-up with executive-search firms | firm list | task board | files + board API |
| [`skills-curator`](../agents/skills-curator.md) | Audits tool allow-lists; **proposes** diffs, never applies them | agent definitions, skill `agent-governance` | proposals only | read-only |

## Principles

- **Least privilege.** The scouts cannot write the tracker; the tracker cannot browse; the curator cannot edit. A mistake stays inside one agent's blast radius.
- **One writer per artefact.** Two agents never write the same file.
- **Contracts through files.** Agents do not call each other. They leave a file; the orchestrator launches the next stage.
- **One level of delegation.** The platform only allows the orchestrator to launch subagents, so every handoff is launched by the main session, including in unattended scheduled runs.
- **Every report is verified.** The orchestrator re-validates shared files (column counts, line endings, duplicates) after every write instead of trusting a "done".

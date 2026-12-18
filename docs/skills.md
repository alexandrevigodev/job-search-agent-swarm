# Skills

Agents own **tools and isolation**. Skills own **the how**: the rules and procedures several agents share. Each rule lives in exactly one skill; agents and the main `CLAUDE.md` only point to it. Skills live in [`skills/`](../skills/) and are meant to be copied to `.claude/skills/`.

| Skill | What it contains | Used by |
|---|---|---|
| [`job-hunt`](../skills/job-hunt/SKILL.md) | The orchestration procedure: triggers, stage order, verification, triage format, human gates, closing balance | Orchestrator (`/job-hunt`) |
| [`scoring`](../skills/scoring/SKILL.md) | Hard filters, vetoes, geography tiers, Score A (desirability) and Score B (fit), bands, ceilings, fit gate | `screener` |
| [`jd-analysis`](../skills/jd-analysis/SKILL.md) | Weighted requirements, normalised skills, dominant function, master CV recommendation | `screener`, `cv-tailor` |
| [`cv-matching`](../skills/cv-matching/SKILL.md) | Requirement × evidence matrix, change map with a budget, tailoring score, verification gate | `cv-tailor` |
| [`executive-profile`](../skills/executive-profile/SKILL.md) | Three-part profile, positive voice, implicit first person, verbs of direction | `cv-tailor` |
| [`cover-letter`](../skills/cover-letter/SKILL.md) | Three-block, one-page letter and the closing principle | `cv-tailor` |
| [`agent-governance`](../skills/agent-governance/SKILL.md) | Least privilege, one writer, one delegation level, review of new agents | `skills-curator`, orchestrator |

## Making sure agents actually use them

A skill nobody reads is decoration. The swarm enforces it in four layers:

1. The agent declares its skills at the end of its own definition, in the `## Skills` section
   (Claude Code exposes every skill in `.claude/skills/` to every subagent; the section is what
   makes the declaration explicit and checkable by `scripts/validate.py`).
2. The agent's prompt starts with a mandatory **step 0**: read each skill completely, including its annex, before doing anything.
3. The orchestrator repeats that instruction in every delegation prompt and requires the agent's report to confirm it applied them.
4. The governance skill states the principle, and live read-only tests verify it: ask an agent about a rule that exists only in the annex and check it answers correctly.

Lesson learned: agents skipped a separate `reference.md` next to `SKILL.md` even when told to read it. Putting the full text in an **Annex at the end of `SKILL.md`** fixed it.

## Skill vs agent: when to use which

| You need | Use |
|---|---|
| A different tool set, isolation or a separate context | an agent |
| A rule or procedure shared by more than one agent | a skill |
| A rule used by exactly one agent and nothing else | the agent's own prompt |

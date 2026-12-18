# FAQ

### What is this?
A reference architecture for running a job search with a team of AI agents in Claude Code: one orchestrator, nine specialised subagents and seven shared skills. It finds vacancies, scores them, tailors CVs and cover letters from verified achievements, tracks applications and prepares interviews.

### Does it apply to jobs for me?
No. It never submits an application, sends an email or creates a calendar invite on its own. You decide what to pursue, review the materials and apply yourself. See [human in the loop](human-in-the-loop.md).

### How does it find vacancies without scraping LinkedIn?
Through the boards' own job-alert emails. A read-only email connector lets `inbox-scout` extract every vacancy from those emails. See [LinkedIn alerts](linkedin-alerts.md).

### How can an AI write my CV without making things up?
It cannot write anything that is not in your **evidence bank**, which is built from your own SOAR stories. If the job requires something the bank does not support, the tailoring report lists it as a gap. See [CV pipeline](cv-pipeline.md).

### What is a SOAR story?
Situation, Objective, Action, Result: a short, quantified account of one achievement written by you. SOAR is close to STAR; the "Objective" makes the goal explicit. The stories are the human-owned source of truth for the whole CV pipeline.

### How is a vacancy scored?
Hard filters first (geography, vetoed sectors, seniority), then two 0-10 scores, desirability and fit, then ceilings and a fit gate. The model in this repo is deliberately generic; change the criteria to yours. See [scoring](scoring.md).

### Why separate agents instead of one big prompt?
Isolation and least privilege. The discovery agents cannot write your tracker; the tracker cannot browse; the CV agent cannot invent evidence. Each has a short, testable contract, and a failure stays contained.

### Why skills as well as agents?
Agents give tools and isolation; skills hold the rules several agents share, so each rule has a single source of truth. See [skills](skills.md).

### Can a subagent call another subagent?
Not in the environment this was built in: one level of delegation only. The orchestrator launches every stage itself. See [architecture](architecture.md).

### Does it work with tools other than Claude Code?
The ideas (orchestrator-worker, one writer per artefact, evidence bank, human gates) are portable. The files in `agents/` and `skills/` use Claude Code's formats, so adapting them to another framework means rewriting the wrappers, not the rules.

### What does it cost to run?
Mostly model tokens. Keep discovery incremental (only new vacancies), filter large lists with scripts instead of loading them into context, and cap subagent reports to a few lines.

### Is any of this personal data?
No. All content here is fictional. A real instance should live in a private repository.

### Can I reuse it?
Yes, under the MIT license. Credit is appreciated.

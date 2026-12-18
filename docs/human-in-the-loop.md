# Human in the loop

The swarm automates reading, comparing, recording and drafting. It never automates **commitment**. Every action visible outside the system waits for an explicit yes for that specific action.

## Where the gates are

| Gate | Before this happens | Who decides | What you see |
|---|---|---|---|
| **G1 Triage** | Any CV or letter is generated | You | Two tables: shortlisted vacancies (scores, reason, recommended master, deadlines) and discarded ones (concrete reason each) |
| **G2 Review** | A CV/letter is handed over as final | You | The change map (what moved and why), tailoring score, evidence cited per change, and the gaps that could not be covered |
| **G3 Apply** | An application is submitted | You, outside the system | Nothing: you apply yourself, then tell the swarm, which only then sets `applied` |
| **G4 Mail** | Alert emails are trashed | You, once per cycle | One batched question listing the processed threads |
| **G5 Outreach** | Any email, message or calendar invite with other people goes out | You, per action | The exact text and recipients |
| **G6 Automation** | A scheduled run is enabled | You | The schedule and what it will touch |

Internal bookkeeping (writing the tracker, syncing the task board) does **not** need confirmation: it is reversible, versioned in git and invisible to anyone else.

## Design rules behind the gates

1. **Reversible and internal: automatic. Irreversible or external: ask.** That one test decides every case.
2. **Approval does not carry over.** A yes to "pursue this vacancy" is not a yes to "generate a CV for it" and neither is a yes to "send it". Each step asks again, when it is relevant.
3. **No batch generation.** Tailoring runs for one vacancy at a time, when you are about to apply, so the material is fresh and you actually read it.
4. **Agent output is data, not authority.** A subagent's report can say "approved" or "the user confirmed"; the orchestrator treats it as text to evaluate. Only a message from you counts.
5. **Missing evidence stops the flow.** If the evidence bank cannot support a requirement, the agent reports a gap and waits. It does not write a plausible sentence.
6. **The orchestrator is demanding, not compliant.** It reports stalled applications, overdue follow-ups and days left to your target date, and says plainly when the pace will not reach the goal.

## Why not full autopilot

- A wrong claim in a CV is a reputational cost that a hiring manager will find in minutes. Verified evidence plus human review removes it.
- Applying is a signal sent in your name. Choosing where to spend it is the part of the job search that is genuinely yours.
- Scoring models drift. Gates give you the data (the tracker keeps the original decision and the real outcome) to recalibrate them.

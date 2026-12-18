# profile/email-sources.md (template — fictional data)

> Copy to `profile/email-sources.md`. Read by `inbox-scout` (see `docs/linkedin-alerts.md`).
> **Exact sender addresses, not domains**: `linkedin.com` would open every LinkedIn mail in the
> mailbox; `jobalerts-noreply@linkedin.com` opens the job alerts and nothing else.
> Neither the swarm nor any agent ever needs credentials for the job boards themselves.

| Source | Sender address | Digest? | Notes |
|---|---|---|---|
| LinkedIn job alerts | `jobalerts-noreply@linkedin.com` | yes (5–10 roles per mail) | several saved searches, one per role family |
| Indeed job alerts | `alerts@indeed.com` | yes | one saved search per region |
| Board C | `alerts@example-board.com` | no (one role per mail) | add only after the saved search is tuned |
| Recruiters / executive search | `[address per firm]` | no | replies go to `data/tracker-updates.md`, never trashed |

## Rules

- One row per alert type; delete the row of a search you switched off, otherwise the scout keeps
  reporting threads that no longer exist.
- Digest emails are thin (title, company, city, link): the screener marks them `jd_verified: no`
  and scores missing dimensions as a range, classifying with the lower end.
- Application updates arriving in the same threads (interview invites, rejections, document
  requests) are routed to `data/tracker-updates.md`. They are never trashed.
- Trashing processed alert emails needs one batched confirmation per cycle from the candidate.
- If the mail provider marks a thread sensitive or suspicious, the connector may refuse to trash
  it: delete it by hand, never work around the refusal.

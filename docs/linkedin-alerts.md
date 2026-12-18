# Using job-alert emails instead of scraping LinkedIn

## The problem

LinkedIn is where many senior roles are posted, but it is the hardest source to automate:

- Its terms of use prohibit automated scraping and bots, and accounts that do it get restricted.
- Public pages sit behind login walls and rate limits; programmatic fetches are blocked in most environments (including the sandboxed one this swarm was built in).
- Browser-automation workarounds are fragile and put your own account, the one you need for networking, at risk.

## The approach: let LinkedIn come to you

LinkedIn, Indeed and most boards offer **job alerts**: saved searches that email you the matching vacancies. The swarm treats that mailbox as an ordinary, permitted data source:

```
saved searches (set up by you, in the board's UI)
        │  email
        ▼
  your inbox ──► inbox-scout (read-only email access)
                       │  extracts EVERY vacancy in each email body
                       ▼
                data/jobs-inbox.md  (unscored candidates)
```

Nothing is scraped, no LinkedIn session is automated, and no credentials for the board are ever given to an agent. The agent only needs read/search access to your mailbox.

## Setting it up

1. **Create saved searches** on each board for your target roles and geographies (one per role family or per region works better than one giant search).
2. **Turn on email alerts**, daily frequency.
3. **List the exact sender addresses** in `profile/email-sources.md`, one per alert type. Exact addresses, not domains, keep the agent from touching unrelated mail:

   ```markdown
   | Source | Sender address | Notes |
   |---|---|---|
   | LinkedIn alert A | jobalerts-noreply@linkedin.com | digest, several vacancies per email |
   | Board B | alerts@example-board.com | one vacancy per email |
   ```
4. **Run `/job-hunt`.** `inbox-scout` searches those senders, reads each thread and appends the vacancies.

## Rules that make it reliable

- **Extract every vacancy in the email body**, not only the first or the "top pick". Digests commonly hold five to ten roles.
- **Deduplicate** against both the inbox and the permanent tracker before appending; the same role arrives from several boards.
- **Digest emails are thin.** They carry title, company, city and a link, rarely the full description. The `screener` marks such vacancies as *JD not verified* and scores missing dimensions as a range, classifying with the lower end, instead of pretending to know. Open the best ones yourself before applying.
- **Separate application updates from alerts.** A recruiter reply or rejection in the same inbox goes to `tracker-updates.md` and is never deleted.
- **Trash only after one batched confirmation.** The agent returns the list of threads it fully processed; the orchestrator asks once ("trash these N emails?"), never per email, and never before you answer. A thread that could not be parsed is reported, not touched.

## Limits

- Alerts are only as good as your saved searches and the board's matching. Treat the swarm as a filter on top of them, not a replacement for networking and recruiters.
- Some alert emails are marked sensitive or suspicious by the mail provider; the connector may refuse to trash them. Do not work around that; delete them by hand.
- Other sources (career pages, public job APIs) are handled by `job-scout`, which only reads public pages and respects what the environment allows.

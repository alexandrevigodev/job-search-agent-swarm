# Publishing kit

Everything needed to publish this repository as a portfolio piece and make it easy to find.

## Repository settings (GitHub → Settings)

- **Name:** `job-search-agent-swarm`
- **Description (≤350 chars):**
  `Multi-agent job search with Claude Code: job-alert triage (no LinkedIn scraping), vacancy scoring, SOAR-based tailored CVs and cover letters, application tracking and interview prep, with a human in the loop.`
- **Website:** leave empty, or link your portfolio/LinkedIn post.
- **Social preview:** upload `assets/social-preview.png` (Settings → General → Social preview).
- **Topics** (up to 20):
  `claude-code` `claude` `anthropic` `ai-agents` `multi-agent` `agentic-workflow` `subagents` `agent-skills` `job-search` `job-hunting` `resume` `cv` `cover-letter` `ats` `human-in-the-loop` `prompt-engineering` `automation` `career` `llm` `orchestration`
- Enable **Discussions** if you want questions; disable Wiki.
- Add a **release** (`v1.0.0`) with the MP4 attached: releases are indexed and shareable.

## Being found

- **GitHub search and Google:** the README opens with the keywords people search for (multi-agent, job search, Claude Code, SOAR, cover letter, human in the loop), the description and topics repeat them, and every doc has a descriptive title. Google indexes public repositories and their markdown within days to weeks; linking to the repo from your LinkedIn profile, a post or a personal site speeds this up.
- **LLMs (Claude, ChatGPT, Perplexity):** they find it through web search and training crawls. [`llms.txt`](../llms.txt) gives them a plain-text map, the [FAQ](faq.md) is written as questions and answers, and the README has a "related terms" line. No setup guarantees a citation; stars, inbound links and a post that links the repo help most.

## Post copy

**LinkedIn / X (short):**
> I built a swarm of AI agents that runs my job search: it reads job-alert emails (no LinkedIn scraping), scores every vacancy, and tailors CVs and cover letters from a bank of verified achievements. Nothing is sent or applied for without my yes.
> 1 orchestrator, 9 subagents, 7 skills. Architecture, skills and an animated walkthrough are open source: <link>
> #ClaudeCode #AIAgents #JobSearch #HumanInTheLoop

**Attach:** `assets/swarm-flow.mp4` (22 s, 1200×720). Use `assets/social-preview.png` for link cards.

## Before you publish (checklist)

- [ ] Put your name in `LICENSE` and `CITATION.cff`.
- [ ] Create a **new** public repository and copy this folder's contents into it. Do not make a repository that holds a real instance public; its history contains your data.
- [ ] Search the folder for anything personal (names, employers, emails, phone numbers, IDs, internal URLs) and confirm none is real.
- [ ] Keep `profile/`, `data/` (except `tracker.sample.csv`) and `generated/` out; the `.gitignore` already does.
- [ ] Open the README on GitHub and check the animated diagram plays.

#!/usr/bin/env python3
"""Validate the invariants this repository documents but nothing enforced.

Standard library only, no network, no side effects. Exit code 0 when every check
passes, 1 otherwise. Run from anywhere:  python3 scripts/validate.py

Checks
------
* skills/      frontmatter complete, name == folder, listed in docs/skills.md
* agents/      frontmatter complete, tools in the known set, never Agent/Task,
               model known, declared skills exist, listed in docs/agents.md
* tracker.csv  header == documented columns, one column count per row, unique ids,
               known classes and statuses, dates, score arithmetic
* README       the advertised counts (orchestrator/subagents/skills) match the tree
* links        relative markdown links resolve
* privacy      personal paths stay git-ignored while examples/profile stays tracked
"""

from __future__ import annotations

import csv
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

ERRORS: list[str] = []
PASSED = 0

SKILL_COUNT_ADVERTISED = 7
AGENT_COUNT_ADVERTISED = 9

KNOWN_TOOLS = {
    "Read",
    "Write",
    "Edit",
    "Grep",
    "Glob",
    "Bash",
    "WebFetch",
    "WebSearch",
    "NotebookEdit",
    "TodoWrite",
}
# Subagents cannot launch other subagents: one level of delegation.
FORBIDDEN_TOOLS = {"Agent", "Task"}
KNOWN_MODELS = {"sonnet", "opus", "haiku", "inherit"}

# docs/scoring.md section 3 plus the status machine in docs/architecture.md
INITIAL_DECISIONS = {"priority", "apply", "review", "discard", "vetoed"}
STATUSES = INITIAL_DECISIONS | {
    "applied",
    "interview",
    "offer",
    "rejected",
    "withdrawn",
    "closed",
}

TRACKER_DOCUMENTED_COLUMNS = [
    "id",
    "company",
    "role",
    "location",
    "country",
    "sector",
    "source_url",
    "job_id",
    "initial_decision",
    "status",
    "score_desirability",
    "score_fit",
    "score_avg",
    "geo_tier",
    "cv_master",
    "date_found",
    "date_applied",
    "offer_deadline",
    "next_action",
    "next_action_date",
    "notes",
]

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def check(condition: bool, message: str) -> bool:
    global PASSED
    if condition:
        PASSED += 1
    else:
        ERRORS.append(message)
    return condition


def read_frontmatter(path: Path) -> tuple[dict[str, str], str]:
    """Return (frontmatter, body). Frontmatter is a flat key: value block."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    fm: dict[str, str] = {}
    for line in parts[1].strip().splitlines():
        if ":" in line and not line.startswith((" ", "\t", "#")):
            key, value = line.split(":", 1)
            fm[key.strip()] = value.strip()
    return fm, parts[2]


# ---------------------------------------------------------------- skills


def validate_skills() -> dict[str, Path]:
    skill_dirs = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    skills: dict[str, Path] = {}

    check(
        len(skill_dirs) == SKILL_COUNT_ADVERTISED,
        f"skills/: {len(skill_dirs)} folders, README advertises {SKILL_COUNT_ADVERTISED}",
    )

    skills_doc = (ROOT / "docs" / "skills.md").read_text(encoding="utf-8")

    for folder in skill_dirs:
        md = folder / "SKILL.md"
        if not check(md.exists(), f"skills/{folder.name}: missing SKILL.md"):
            continue
        fm, body = read_frontmatter(md)
        name = fm.get("name", "")
        description = fm.get("description", "")
        check(bool(name), f"skills/{folder.name}: frontmatter has no name")
        check(
            name == folder.name,
            f"skills/{folder.name}: frontmatter name is '{name}', folder is '{folder.name}'",
        )
        check(
            len(description) >= 20,
            f"skills/{folder.name}: description missing or too short",
        )
        check(
            len(body.strip()) >= 400,
            f"skills/{folder.name}: body shorter than 400 chars — rules belong in the skill",
        )
        check(
            f"../skills/{folder.name}/SKILL.md" in skills_doc,
            f"skills/{folder.name}: not listed in docs/skills.md",
        )
        skills[name or folder.name] = md

    # Every skill linked from docs/skills.md must exist.
    for link in re.findall(r"\.\./skills/([A-Za-z0-9_-]+)/SKILL\.md", skills_doc):
        check(link in skills, f"docs/skills.md links to missing skill '{link}'")

    return skills


# ---------------------------------------------------------------- agents


def validate_agents(skills: dict[str, Path]) -> None:
    agent_files = sorted((ROOT / "agents").glob("*.md"))
    check(
        len(agent_files) == AGENT_COUNT_ADVERTISED,
        f"agents/: {len(agent_files)} files, README advertises {AGENT_COUNT_ADVERTISED}",
    )

    agents_doc = (ROOT / "docs" / "agents.md").read_text(encoding="utf-8")
    documented = set(re.findall(r"\.\./agents/([A-Za-z0-9_-]+)\.md", agents_doc))
    present = {p.stem for p in agent_files}
    for missing in sorted(present - documented):
        check(False, f"agents/{missing}.md: not listed in docs/agents.md")
    for missing in sorted(documented - present):
        check(False, f"docs/agents.md links to missing agent '{missing}'")

    for path in agent_files:
        fm, body = read_frontmatter(path)
        slug = path.stem

        for field in ("name", "description", "tools", "model"):
            check(bool(fm.get(field)), f"agents/{slug}.md: frontmatter has no {field}")

        check(fm.get("name") == slug, f"agents/{slug}.md: name '{fm.get('name')}' != file '{slug}'")

        tools = {t.strip() for t in fm.get("tools", "").split(",") if t.strip()}
        for tool in sorted(tools):
            check(
                tool in KNOWN_TOOLS,
                f"agents/{slug}.md: unknown or forbidden tool '{tool}' (one level of delegation)",
            )
            check(
                tool not in FORBIDDEN_TOOLS,
                f"agents/{slug}.md: '{tool}' would let a subagent launch subagents",
            )
        check(bool(tools), f"agents/{slug}.md: empty tool allow-list")

        check(
            fm.get("model") in KNOWN_MODELS,
            f"agents/{slug}.md: model '{fm.get('model')}' not in {sorted(KNOWN_MODELS)}",
        )

        # Skills declared in the body ("## Skills" section, after the last colon)
        # must exist.
        section = re.search(r"^##\s+Skills\s*$(.*?)(?=^##\s|\Z)", body, re.MULTILINE | re.DOTALL)
        if section:
            declared_section = section.group(1)
            listed_line = ""
            for line in declared_section.splitlines():
                if ":" in line:
                    listed_line = line.rsplit(":", 1)[1]
            declared = [t.strip() for t in listed_line.split(",") if t.strip()]
            check(
                bool(declared),
                f"agents/{slug}.md: '## Skills' section does not list any skill",
            )
            for token in declared:
                word = token.strip("().,:;")
                if not word:
                    continue
                check(
                    word in skills,
                    f"agents/{slug}.md: declares skill '{word}' that does not exist in skills/",
                )
    # orchestrator skill exists (the /job-hunt entrypoint)
    check("job-hunt" in skills, "skills/job-hunt is the orchestrator entrypoint and must exist")


# ---------------------------------------------------------------- tracker


def validate_tracker() -> None:
    sample = ROOT / "data" / "tracker.sample.csv"
    if not check(sample.exists(), "data/tracker.sample.csv is missing"):
        return

    architecture = (ROOT / "docs" / "architecture.md").read_text(encoding="utf-8")
    documented = None
    for line in architecture.splitlines():
        if line.startswith("`id, company,"):
            documented = [c.strip() for c in line.strip("`").split(",")]
            break
    check(
        documented == TRACKER_DOCUMENTED_COLUMNS,
        "docs/architecture.md tracker column list drifted from the expected 21 columns",
    )

    with sample.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.reader(handle))

    header = rows[0]
    check(
        header == TRACKER_DOCUMENTED_COLUMNS,
        f"tracker.sample.csv header has {len(header)} columns; docs advertise {len(TRACKER_DOCUMENTED_COLUMNS)}",
    )

    seen_ids: set[str] = set()
    for index, row in enumerate(rows[1:], start=2):
        check(
            len(row) == len(header),
            f"tracker.sample.csv line {index}: {len(row)} columns, expected {len(header)}",
        )
        if len(row) != len(header):
            continue
        record = dict(zip(header, row))

        row_id = record["id"]
        check(row_id not in seen_ids, f"tracker.sample.csv line {index}: duplicate id '{row_id}'")
        seen_ids.add(row_id)

        check(
            record["initial_decision"] in INITIAL_DECISIONS,
            f"tracker.sample.csv line {index}: initial_decision '{record['initial_decision']}' unknown",
        )
        check(
            record["status"] in STATUSES,
            f"tracker.sample.csv line {index}: status '{record['status']}' unknown",
        )

        for column in ("date_found", "date_applied", "offer_deadline", "next_action_date"):
            value = record[column]
            if value:
                check(
                    bool(DATE_RE.match(value)),
                    f"tracker.sample.csv line {index}: {column} '{value}' is not YYYY-MM-DD",
                )

        scores = []
        for column in ("score_desirability", "score_fit", "score_avg"):
            value = record[column]
            if value:
                try:
                    number = float(value)
                except ValueError:
                    check(False, f"tracker.sample.csv line {index}: {column} '{value}' is not numeric")
                    scores.append(None)
                    continue
                check(
                    0.0 <= number <= 10.0,
                    f"tracker.sample.csv line {index}: {column} {value} outside 0-10",
                )
                scores.append(number)
            else:
                scores.append(None)

        desirability, fit, average = scores
        if desirability is not None and fit is not None:
            expected = round((desirability + fit) / 2, 1)
            check(
                average is not None and abs(average - expected) < 0.05,
                f"tracker.sample.csv line {index}: score_avg {average} != mean({desirability}, {fit}) = {expected}",
            )
        if average is not None and (desirability is None or fit is None):
            check(False, f"tracker.sample.csv line {index}: score_avg set without both scores")


# ---------------------------------------------------------------- README claims


def validate_readme_claims(skills: dict[str, Path]) -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    claim = re.search(
        r"`(\d+) orchestrator`\s*·\s*`(\d+) subagents`\s*·\s*`(\d+) skills`", readme
    )
    if not check(bool(claim), "README: advertised counts line not found"):
        return
    assert claim is not None
    orchestrator, subagents, skill_count = (int(g) for g in claim.groups())
    check(orchestrator == 1, f"README: {orchestrator} orchestrators advertised, expected 1")
    check(
        subagents == AGENT_COUNT_ADVERTISED,
        f"README: {subagents} subagents advertised, expected {AGENT_COUNT_ADVERTISED}",
    )
    check(
        skill_count == len(skills),
        f"README: {skill_count} skills advertised, {len(skills)} found in skills/",
    )


# ---------------------------------------------------------------- links


def validate_links() -> None:
    documents = [ROOT / "README.md", ROOT / "llms.txt"]
    documents += sorted((ROOT / "docs").glob("*.md"))

    for document in documents:
        text = document.read_text(encoding="utf-8")
        text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        text = re.sub(r"`[^`\n]*`", "", text)
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (document.parent / path_part).resolve()
            check(
                resolved.exists(),
                f"{document.relative_to(ROOT)}: broken relative link '{target}'",
            )


# ---------------------------------------------------------------- privacy


def git_ignored(path: str) -> bool | None:
    try:
        result = subprocess.run(
            ["git", "check-ignore", "-q", path],
            cwd=ROOT,
            capture_output=True,
        )
    except FileNotFoundError:
        return None
    return result.returncode == 0


def validate_privacy() -> None:
    personal = ["profile/criteria.md", "data/tracker.csv", "generated/example.pdf", ".env"]
    templates = ["examples/profile/criteria.md", "examples/profile/email-sources.md"]

    for path in personal:
        ignored = git_ignored(path)
        if ignored is None:
            return  # git not available: skip silently
        check(ignored, f".gitignore must keep personal path ignored: {path}")

    for path in templates:
        ignored = git_ignored(path)
        if ignored is None:
            return
        check(not ignored, f".gitignore must NOT ignore the fictional template: {path}")


def main() -> int:
    skills = validate_skills()
    validate_agents(skills)
    validate_tracker()
    validate_readme_claims(skills)
    validate_links()
    validate_privacy()

    print(f"{PASSED} checks passed")
    if ERRORS:
        print(f"\n{len(ERRORS)} problem(s):")
        for error in ERRORS:
            print(f"  ✗ {error}")
        return 1
    print("all invariants hold")
    return 0


if __name__ == "__main__":
    sys.exit(main())

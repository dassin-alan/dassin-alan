"""Check the two profile entry points without a network or dependencies."""
from collections import Counter
import os
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
OWNER = "https://github.com/dassin-alan/"
FEATURED = {"agentdeck", "chronoslab", "dass-portfolio", "txnforge", "research-workflow", "worldcheck"}
INDEX = FEATURED | {"agentflow-studio", "reliable-job-queue", "agent-workflow-evals",
                    "modeling-workflow-skills", "skill-lab", "short-drama-workflow",
                    "runforge", "2d-rig-production", "project-workflow-skills",
                    "concurrent-json-store", "local-agent-orchestrator"}
EXTERNAL_LINKS = {"github.com", "dassin-alan.github.io"}
NOTES = {'notes/acceptance.md': 'agentdeck',
 'notes/capability.md': 'agentdeck',
 'notes/one-invariant.md': 'txnforge',
 'notes/passing-score.md': 'agent-workflow-evals',
 'notes/percent.md': 'modeling-workflow-skills',
 'notes/scheduler-restart.md': 'agentdeck',
 'notes/second-solver.md': 'chronoslab',
 'notes/underpass.md': 'worldcheck'}
errors = []


def links(path):
    text = path.read_text(encoding="utf-8")
    # These pages use inline links, including images wrapped in links.
    return re.findall(r"\]\(([^)\s]+)\)", text)


def check_local(path, target):
    url = urlsplit(target)
    if url.scheme == "https" and url.hostname:
        # Notes and Pages links must use projects in the reviewed public catalog.
        parts = unquote(url.path).lower().strip("/").split("/")
        repo = None
        if url.hostname == "github.com" and len(parts) >= 2 and parts[0] == "dassin-alan":
            repo = parts[1]
        elif url.hostname == "dassin-alan.github.io" and parts[0]:
            repo = parts[0]
        if url.hostname not in EXTERNAL_LINKS or not repo or url.netloc != url.hostname:
            errors.append(f"{path.name}: unapproved external link {target}")
        if repo and repo not in INDEX:
            errors.append(f"{path.name}: project outside public catalog: {repo}")
        return
    dest = Path(os.path.abspath(path.parent / unquote(url.path)))
    if url.scheme or url.netloc or not dest.resolve().is_relative_to(ROOT) or not dest.is_file():
        errors.append(f"{path.name}: broken or unsupported link {target}")
        return
    # Catch capitalization mistakes even on a case-insensitive workstation.
    for part in dest.relative_to(ROOT).parents:
        folder = ROOT / part
        child = dest.relative_to(folder).parts[0]
        if child not in {p.name for p in folder.iterdir()}:
            errors.append(f"{path.name}: incorrect case in {target}")
            break


def check_pair(stem, projects):
    en = ROOT / f"{stem}.md"
    zh = ROOT / f"{stem}.zh-CN.md"
    en_links, zh_links = links(en), links(zh)
    for path, targets, other in [(en, en_links, zh), (zh, zh_links, en)]:
        if other.name not in targets:
            errors.append(f"{path.name}: missing language switch")
        for project in sorted(projects):
            if OWNER + project not in targets:
                errors.append(f"{path.name}: missing {project}")
        roots = {urlsplit(t).path.split("/")[2] for t in targets
                 if t.startswith(OWNER) and urlsplit(t).path.count("/") == 2}
        if roots != projects:
            errors.append(f"{path.name}: unexpected project selection")
        if stem == "README" and {t for t in targets if t.startswith("notes/")} != set(NOTES):
            errors.append(f"{path.name}: unexpected note selection")
        if stem == "README" and "images/driving.png" not in targets:
            errors.append(f"{path.name}: missing images/driving.png")

    def normalize(items):
        return Counter(t.replace(".zh-CN.md", ".md") for t in items)

    left, right = normalize(en_links), normalize(zh_links)
    if left != right:
        errors.append(f"{stem}: different link targets {left - right} / {right - left}")


if __name__ == "__main__":
    pages = sorted(ROOT.glob("*.md")) + sorted((ROOT / "notes").glob("*.md"))
    for page in pages:
        for link in links(page):
            check_local(page, link)
    for name, repo in NOTES.items():
        page = ROOT / name
        if not page.is_file() or OWNER + repo not in links(page):
            errors.append(f"{name}: missing note source {repo}")
    check_pair("README", FEATURED)
    check_pair("PROJECTS", INDEX)
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Verified {len(pages)} Markdown files, bilingual link parity and project coverage.")

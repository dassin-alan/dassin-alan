"""Check the two profile entry points without a network or dependencies."""
from collections import Counter
import os
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
OWNER = "https://github.com/dassin-alan/"
FEATURED = {"dass-portfolio", "agentflow-studio", "agentdeck", "chronoslab",
            "reliable-job-queue", "agent-workflow-evals"}
FEATURED |= {"worldcheck", "skill-lab", "short-drama-workflow", "research-workflow",
             "modeling-workflow-skills"}
INDEX = FEATURED.copy()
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
    check_pair("README", FEATURED)
    check_pair("PROJECTS", INDEX)
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Verified {len(pages)} Markdown files, bilingual link parity and project coverage.")

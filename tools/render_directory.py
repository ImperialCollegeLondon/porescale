"""Render the static project catalog from docs/data/projects.json.

Run `python tools/render_directory.py --write` after editing the catalog.
Use `--check` to verify that the README and both HTML directories are current.
"""

import argparse
import json
import re
import sys
from datetime import date
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ORG = "https://github.com/ImperialCollegeLondon"
LANGUAGE_COLOURS = {"Python": "#3572a5", "C++": "#f34b7d", "C": "#555555"}
LEGACY_ANCHORS = {
    "artificial-intelligence": "ai",
    "experimental-data-processing": "experimental-data-analysis",
}


def href(p):
    if p.get("status") == "pending":
        return f"{ORG}/porescale#{p['slug'].lower()}"
    return f"{ORG}/{p['slug']}"


def link(url, label, title=""):
    tooltip = f' title="{escape(title)}"' if title else ""
    return f'<a href="{escape(url)}"{tooltip}>{escape(label)}</a>'


def icon(name):
    return (f'<svg class="icon" width="16" height="16" aria-hidden="true">'
            f'<use href="#i-{name}"></use></svg>')


def time_label(stats):
    iso = stats["pushed"]
    day = date.fromisoformat(iso[:10])
    return (f'<time datetime="{escape(iso)}" title="Most recent push">'
            f'Pushed {day.day} {day:%b %Y}</time>')


def metric_link(p, field, name, path, symbol):
    n = p["stats"][field]
    return (f'<a class="metric" href="{href(p)}/{path}" title="{name}: {n}" '
            f'aria-label="{name}: {n}">{icon(symbol)} {n}</a>')


def license_label(p):
    license_info = p.get("license")
    if not license_info:
        return ""
    terms = link(license_info["url"], license_info["label"], license_info.get("note",""))
    if license_info.get("noticeUrl"):
        terms += " · " + link(license_info["noticeUrl"], license_info.get("noticeLabel", "Module notice"), license_info.get("note",""))
    return f'<span class="metric">{icon("law")}{terms}</span>'


def version_label(p):
    for key, kind in [("release", "Release"), ("tag", "Tag")]:
        if p.get(key):
            version = p[key]
            return link(version["url"], f'{kind} {version["label"]}')
    if p.get("revision"):
        sha = p["revision"]
        return link(f"{href(p)}/commit/{sha}", f"Source {sha[:7]}",
                    "Default-branch revision at the directory snapshot; no published release or tag")
    return ""


def metadata(p, mode):
    lang = p["language"]
    colour = LANGUAGE_COLOURS.get(lang, "var(--muted)")
    language = (link(p["languageSource"], lang, "Implementation language: source files")
                if p.get("languageSource") else escape(lang))
    parts = [f'<span class="metric"><i class="dot" style="background:{colour}"></i>{language}</span>',
             metric_link(p, "stars", "Stars", "stargazers", "star"),
             metric_link(p, "forks", "Forks", "forks", "repo-forked")]
    if mode == "recent":
        parts.insert(0, time_label(p["stats"]))
    if mode == "row":
        parts += [license_label(p), metric_link(p, "issues", "Open issues", "issues", "issue-opened"),
                  metric_link(p, "pullRequests", "Open pull requests", "pulls", "git-pull-request"),
                  time_label(p["stats"])]
    parts.append(version_label(p))
    if p.get("archived"):
        parts.append("Archived")
    if p.get("developmentStatus"):
        status = p["developmentStatus"]
        parts.append(link(status["url"], status["label"]))
    return '<div class="meta">' + "".join(part for part in parts if part) + '</div>'


def heading(p):
    title = f'<a class="name" href="{href(p)}">{escape(p["name"])}</a>'
    if p.get("status") == "pending":
        title += '<span class="badge">Release pending</span>'
    return (f'<div class="title-line">{title}'
            f'<span class="research-task">{escape(p["category"])}</span></div>')


def resources(p):
    info = p.get("resources")
    if not info:
        return ""
    references = [link(info[key]["url"], info[key]["label"])
                  for key in ("docs", "example", "citation") if info.get(key)]
    return (f'<details class="tool-resources"><summary>Usage and citation</summary>'
            f'<dl><dt>Input</dt><dd>{escape(info["input"])}</dd>'
            f'<dt>Output</dt><dd>{escape(info["output"])}</dd></dl>'
            f'<div class="resource-links">{" · ".join(references)}</div></details>')


def project_links(p):
    references = [link(item["url"], item["label"]) for item in p.get("links", [])]
    if not references:
        return ""
    return f'<div class="resource-links">{" · ".join(references)}</div>'


def pin(p, mode):
    method = f'<strong class="method-label">{escape(p["method"])}</strong><br>' if mode == "common" else ""
    return (f'<article class="pin" data-name="{escape(p["name"])}">'
            f'<div class="pin-title">{icon("repo")}{heading(p)}</div>'
            f'<p>{method}<span class="project-description">{escape(p["description"])}</span></p>'
            f'{metadata(p, mode)}{resources(p) if mode == "common" else project_links(p)}</article>')


def activity_chart(p):
    counts = p["stats"]["weeklyCommits"]
    max_count = max(max(counts), 1)
    points = " ".join(f'{i*150/(len(counts)-1):.2f},{36-30*v/max_count:.2f}' for i,v in enumerate(counts))
    summary = (f"{sum(counts)} default-branch commits across {len(counts)} calendar weeks; "
               "weekly counts: " + ", ".join(map(str, counts)))
    return (f'<a class="chart" href="{href(p)}/commits/{escape(p["stats"]["branch"])}" aria-label="{summary}">'
            f'<svg width="152" height="42" viewBox="-1 0 152 42" role="img"><title>{summary}</title>'
            f'<polygon points="0,36 {points} 150,36" fill="var(--chart)" opacity=".12"/>'
            f'<polyline points="{points}" fill="none" stroke="var(--chart)" stroke-width="2" '
            f'stroke-linejoin="round"/></svg></a>')


def row(p, category_aliases):
    pending = p.get("status") == "pending"
    stats = p.get("stats", {})
    search = [p["name"], p["slug"], p["description"], p["category"], p.get("method",""),
              p.get("credit", ""), *category_aliases, *p.get("searchAliases", []),
              *(item["label"] for item in p.get("links", []))]
    data = {"name": p["name"], "slug": p["slug"], "language": p.get("language",""),
            "category": p["category"], "search": " ".join(filter(None,search))}
    for key in ("stars","forks","pushed","type"):
        data[key] = stats.get(key,"")
    if pending:
        data["status"] = "pending"
    attrs = " ".join(f'data-{key}="{escape(str(value))}"' for key,value in data.items())
    body = f'{heading(p)}<p class="project-description">{escape(p["description"])}</p>'
    if not pending:
        body += metadata(p, "row")
    body += project_links(p)
    return (f'<article class="repo-row" {attrs}><div class="info">{body}</div>'
            f'{"" if pending else activity_chart(p)}</article>')


def option(value, text, fragments=()):
    attrs = f' data-fragments="{escape(" ".join(fragments))}"' if fragments else ""
    return f'<option value="{escape(value)}"{attrs}>{escape(text)}</option>'


def html_regions(data):
    projects = {p["slug"]:p for p in data["projects"]}
    categories = data["categories"]
    aliases = {c["name"]:c["aliases"] for c in categories}
    public = sorted((p for p in projects.values() if p.get("status") != "pending"),
                    key=lambda p:p["stats"]["pushed"], reverse=True)
    pending = [p for p in projects.values() if p.get("status") == "pending"]
    tasks = [option("all","All research tasks")]
    for c in categories:
        fragments = [c["anchor"]]
        if c["anchor"] in LEGACY_ANCHORS:
            fragments.append(LEGACY_ANCHORS[c["anchor"]])
        tasks.append(option(c["name"], c["name"], fragments))
    languages = sorted({p["language"] for p in public})
    return {
        "recent": "\n".join(pin(project, "recent") for project in public[:2]),
        "common": "\n".join(pin(projects[k],"common") for k in data["common"]),
        "public-list": "\n".join(row(p,aliases[p["category"]]) for p in public),
        "pending-list": "\n".join(row(p,aliases[p["category"]]) for p in pending),
        "research-options": "".join(tasks),
        "language-options": option("all","All languages") + "".join(option(lang,lang) for lang in languages),
        "count": (f"{len(public)} projects with public repositories · {len(pending)} "
                  f"{'project' if len(pending)==1 else 'projects'} awaiting release"),
    }


def md_regions(data):
    navigation = []
    lines = []
    for c in data["categories"]:
        anchor, name = c["anchor"], c["name"]
        navigation.append(f'[{name}](#{anchor})')
        if anchor in LEGACY_ANCHORS:
            lines.extend([f'<a name="{LEGACY_ANCHORS[anchor]}"></a>', ""])
        lines.extend([f'### {name}',""])
        for p in data["projects"]:
            if p["category"] != name:
                continue
            figure = p.get("figure")
            text = p["description"]
            if p.get("credit"):
                text += " " + p["credit"]
            if p.get("status") == "pending":
                lines.extend(["",f'<a name="{p["slug"].lower()}"></a>',""])
                text = f'**{p["name"]} (release pending).** {text} Public code release is planned after publication of the associated paper.'
            else:
                text = f'- **[{p["name"]}]({href(p)})** — {text}'
            if figure:
                text += f' [{figure["label"]}]({figure["url"]})'
            if p.get("links"):
                text += " " + " · ".join(f'[{item["label"]}]({item["url"]})' for item in p["links"])
            lines.append(text)
        lines.append("")
    return {"task-navigation":" · ".join(navigation), "project-catalog":"\n".join(lines).rstrip()}


def render_regions(source, regions):
    for name, value in regions.items():
        start = f"<!-- directory:{name} -->"
        end = f"<!-- /directory:{name} -->"
        if source.count(start) != 1 or source.count(end) != 1:
            raise ValueError(f"Expected exactly one generated region named {name!r}")
        before, rest = source.split(start,1)
        _, after = rest.split(end,1)
        source = f"{before}{start}\n{value}\n{end}{after}"
    return source


def validate(data):
    categories = {c["name"] for c in data["categories"]}
    seen = set()
    for p in data["projects"]:
        slug = p["slug"]
        if slug in seen or not re.fullmatch(r"[A-Za-z0-9_.-]+",slug):
            raise ValueError(f"Invalid or duplicate project slug: {slug!r}")
        seen.add(slug)
        if p["category"] not in categories or not p["description"].strip():
            raise ValueError(f"Missing description or unknown research category for {slug}")
        if p.get("status") == "pending":
            continue
        counts = p["stats"]["weeklyCommits"]
        if len(counts) != 12 or not all(type(n) is int and n >= 0 for n in counts):
            raise ValueError(f"{slug}: expected 12 non-negative weekly commit counts")
        if p.get("revision") and not re.fullmatch(r"[0-9a-f]{40}",p["revision"]):
            raise ValueError(f"{slug}: expected a full source commit SHA")
    pins = data["common"]
    if len(set(pins)) != len(pins) or not set(pins) <= seen:
        raise ValueError("Pinned projects must be distinct catalog entries")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write",action="store_true",help="Regenerate the project listings")
    mode.add_argument("--check",action="store_true",help="Verify generated files without writing")
    args = parser.parse_args()
    data = json.loads((ROOT / "docs/data/projects.json").read_text(encoding="utf8"))
    validate(data)
    catalog = html_regions(data)
    outputs = {"docs/index.html":catalog, "docs/projects.html":catalog, "README.md":md_regions(data)}
    stale = []
    for file, regions in outputs.items():
        path = ROOT / file
        original = path.read_bytes().decode("utf8")
        rendered = render_regions(original,regions)
        if rendered != original:
            stale.append(file)
            if args.write:
                path.write_bytes(rendered.encode("utf8"))
    if stale and args.check:
        sys.exit("Regenerate with python tools/render_directory.py --write: " + ", ".join(stale))
    print("Updated " + ", ".join(stale) if stale else "Directory is current.")


if __name__ == "__main__":
    main()

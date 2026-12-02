#!/usr/bin/env python3
"""Generate the "Index by Task" table of benchmarks and datasets in README.md.

Papers are filed once, by task. A paper that introduces a benchmark or dataset
others can use carries a dataset tag on its own line, directly under the title
line (or under the "(The X Paper)" line when there is one):

    - **[Paper Title](https://arxiv.org/abs/XXXX.XXXXX)** (Venue Year)
        `dataset: Name`
        [[code](https://github.com/owner/repo)]

One tag covers benchmarks and datasets alike. It carries the name the paper
gives the resource (`dataset: Name`) and is left bare when the paper does not
name it (`dataset`). A paper that introduces several puts the tags side by side
on that line (`dataset: A` `dataset: B`).

This script collects every tag, groups the entries by the section their paper
is filed under, and writes the table between the DATASET-INDEX markers in the
README. The table is derived data: edit the entries, never the table.

It also validates the tags, so a malformed or misplaced one fails CI instead of
silently dropping out of the index:

  * a tag is `dataset`, optionally followed by `: Name`;
  * the tag line holds nothing but tags;
  * the tag line sits directly under the title line or the nickname line;
  * an entry has at most one tag line, and it is under a year heading.

Usage:
    python3 scripts/gen_dataset_index.py            # report whether the table is current
    python3 scripts/gen_dataset_index.py --write    # rewrite the table in place
    python3 scripts/gen_dataset_index.py --check    # exit 1 if stale or a tag is invalid (CI)
"""

import re
import sys

START = "<!-- DATASET-INDEX:START -->"
END = "<!-- DATASET-INDEX:END -->"
UNNAMED = "—"

ENTRY_RE = re.compile(r"^- (?:\*\*)?\[(.+?)\]\((https?://[^)\s]+)\)")
SPAN_RE = re.compile(r"`([^`]*)`")
SPAN_LINE_RE = re.compile(r"^`[^`]*`(?: `[^`]*`)*$")  # a line made only of code spans
TAG_RE = re.compile(r"^dataset(?:: (\S.*))?$")
TAG_LIKE_RE = re.compile(r"^(?:dataset|benchmark)\b")  # a span that was meant as a tag
YEAR_RE = re.compile(r"(\d{4})")


def slug(heading):
    """GitHub's anchor for a heading: lowercase, drop punctuation and emoji, spaces to hyphens."""
    kept = "".join(c for c in heading.lower() if c.isalnum() or c in " -_")
    return kept.replace(" ", "-")


def parse(lines):
    """Return ([datasets], [errors]).

    A dataset is (section heading, year, name, paper title, paper url), in
    document order; name is None when the paper does not name it.
    """
    datasets, errors = [], []
    h2 = h3 = year = None
    entry = None  # {"title", "url", "offset", "tagged"} for the entry being read
    in_index = False

    for lineno, line in enumerate(lines, start=1):
        if line.strip() == START:
            in_index = True
            continue
        if line.strip() == END:
            in_index = False
            continue
        if in_index:
            continue

        if line.startswith("## "):
            h2, h3, year, entry = line[3:].strip(), None, None, None
            continue
        if line.startswith("### "):
            h3, year, entry = line[4:].strip(), None, None
            continue
        if line.startswith("#### "):
            m = YEAR_RE.search(line)
            year, entry = (m.group(1) if m else None), None
            continue

        m = ENTRY_RE.match(line)
        if m:
            entry = {"title": m.group(1), "url": m.group(2), "offset": 0, "tagged": False}
            if any(TAG_LIKE_RE.match(span) for span in SPAN_RE.findall(line[m.end():])):
                errors.append((lineno, "dataset tag belongs on its own line under the title"))
            continue

        if entry is None or not line.startswith("    ") or not line.strip():
            if line.strip():
                entry = None
            continue

        entry["offset"] += 1
        text = line.strip()
        if entry["offset"] == 1 and text.startswith("(The ") and text.endswith(" Paper)"):
            entry["offset"] = 0  # the tag line may follow the nickname line
            continue
        spans = SPAN_RE.findall(text)
        if not SPAN_LINE_RE.match(text):
            if not text.startswith(("_", "[[")) and any(TAG_LIKE_RE.match(span) for span in spans):
                errors.append((lineno, f"dataset tags need a line of their own: {text}"))
            continue

        tags = [TAG_RE.match(span) for span in spans]
        if not all(tags):
            bad = ", ".join(f"`{span}`" for span, tag in zip(spans, tags) if not tag)
            errors.append((lineno, f"not a dataset tag: {bad} (use `dataset` or `dataset: Name`)"))
            continue
        if entry["tagged"]:
            errors.append((lineno, "entry has more than one dataset tag line"))
            continue
        entry["tagged"] = True
        if entry["offset"] != 1:
            errors.append((lineno, "dataset tag line must sit directly under the title or nickname line"))
        if not year:
            errors.append((lineno, "tagged entry is not under a year heading"))
            continue
        for tag in tags:
            name = tag.group(1).strip() if tag.group(1) else None
            datasets.append((h3 or h2, year, name, entry["title"], entry["url"]))
    return datasets, errors


def cell(text):
    return text.replace("|", "\\|")


def render(datasets):
    papers = len({url for *_rest, url in datasets})
    sections = []
    for section, *_rest in datasets:
        if section not in sections:
            sections.append(section)

    out = [
        START,
        "<!-- Generated by scripts/gen_dataset_index.py from the dataset tags on entries. Edit the entries, not this table. -->",
        "",
        f"_{len(datasets)} benchmarks and datasets from {papers} papers, grouped by the section each paper is filed under. {UNNAMED} marks one its paper does not name._",
        "",
        "| Name | Year | Paper |",
        "|---|---|---|",
    ]
    for section in sections:
        out.append(f"| **[{cell(section)}](#{slug(section)})** | | |")
        for sec, year, name, title, url in datasets:
            if sec == section:
                out.append(f"| {cell(name) if name else UNNAMED} | {year} | [{cell(title)}]({url}) |")
    out += ["", END]
    return out


def main():
    args = [a for a in sys.argv[1:] if a.startswith("--")]
    paths = [a for a in sys.argv[1:] if not a.startswith("--")]
    unknown = [a for a in args if a not in ("--write", "--check")]
    if unknown:
        sys.exit(f"Unknown option: {' '.join(unknown)}")
    readme = paths[0] if paths else "README.md"

    with open(readme, encoding="utf-8", newline="") as f:
        text = f.read()
    lines = text.split("\n")

    try:
        start = next(i for i, l in enumerate(lines) if l.strip() == START)
        end = next(i for i, l in enumerate(lines) if l.strip() == END)
    except StopIteration:
        sys.exit(f"Markers {START} / {END} not found in {readme}")
    if end < start:
        sys.exit("DATASET-INDEX markers are out of order")

    datasets, errors = parse(lines)
    for lineno, message in errors:
        print(f"{readme}:{lineno}: {message}", file=sys.stderr)
    if not datasets:
        sys.exit("No dataset tags found — README format may have changed")

    new_lines = lines[:start] + render(datasets) + lines[end + 1:]
    stale = new_lines != lines

    if "--write" in args and not errors:
        if stale:
            with open(readme, "w", encoding="utf-8", newline="") as f:
                f.write("\n".join(new_lines))
        print(f"{'Updated' if stale else 'Already current'}: {len(datasets)} benchmarks and datasets indexed.")
        return

    if errors:
        sys.exit(f"{len(errors)} invalid dataset tag(s) — fix them before regenerating.")
    if stale:
        print("The benchmark and dataset index is out of date.")
        print("Run: python3 scripts/gen_dataset_index.py --write")
        sys.exit(1 if "--check" in args else 0)
    print(f"OK: index is current ({len(datasets)} benchmarks and datasets).")


if __name__ == "__main__":
    main()

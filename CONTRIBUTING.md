# Contributing to Awesome AI4Review

Thanks for helping keep this list useful! Contributions of new products, deployments, papers, benchmarks, policies, and events are all welcome — as are link fixes and better categorization.

## What belongs here

- **Products**: systems whose primary purpose is assessing scholarly work — AI reviewers that draft review feedback on a manuscript, editorial screening and reviewer-finding tools, review-quality checkers, and research-integrity or verification tools.
- **Live Deployments**: AI used inside a real review process at a conference, journal, preprint server or funder, documented by that organisation.
- **Papers / Benchmarks / Surveys**: peer-reviewed or preprint work on AI for peer review — review generation, evaluation of AI reviewers, human–AI collaboration in reviewing, research-quality judgment, desk screening, reviewer assignment, review quality assessment, rebuttal, meta-review, manuscript verification, and bias, manipulation or detection risks.
- **Policies & Guidelines**: rules from venues, publishers, funders and ethics bodies on AI use in peer review.
- **Peer Review Foundations**: a small set of canonical meta-research on human peer review that AI-review work builds on.
- **Workshops & Events**: programmes with substantial peer-review content.

Out of scope: general "AI scientist" systems, generic writing assistants, plagiarism checkers, literature-screening tools for systematic reviews, bibliometric rankers, and code review — unless a component performs a defined review or verification task on scholarly manuscripts. LLM "peer review" as a metaphor for model ensembling or evaluation is also out of scope.

## Entry format

### Open-Source products

Ordered by GitHub star count (descending). Use a numbered entry with a star badge and a role tag (`reviewer`, `verification`, `assignment` or `review-qa`) at the start of the description:

```markdown
N. **[Name](https://homepage)**
     ![Star](https://img.shields.io/github/stars/owner/repo.svg?style=social&label=Star)
     [[code](https://github.com/owner/repo)]
     [[paper](https://arxiv.org/abs/XXXX.XXXXX)]
     _`reviewer` One-line factual description (≤ 25 words)._
```

Place the new entry at the position matching its current star count. Products with fewer than 100 stars go inside the collapsed **Emerging projects** `<details>` block at the end of the section (numbering continues there); they graduate into the main list once they cross 100 stars. CI checks both the ordering and this boundary weekly, with a ±10-star grace band so projects hovering around 100 don't bounce between sections.

The repository must carry an open-source licence. Agent skills and prompt packs qualify when reviewing a manuscript is their primary purpose **and** they document a mechanism beyond a role-play prompt — for example evidence checks run by script, literature search, structured adjudication, or a published evaluation. General research-workflow suites that include a review step do not qualify. A port or adaptation of a listed product is nested under it as an unranked sub-item.

### Closed-Source products

Unnumbered bullet, no star badge, placed **alphabetically** within its group (AI Reviewers, Editorial Workflow & Screening, or Research Integrity & Verification):

```markdown
-  [Name](https://homepage)
   [[blog](https://...)]
   _One-line factual description (≤ 25 words)._
```

Source-available products also go here: the code is public, but the licence is not an open-source one in the OSI sense (for example PolyForm Noncommercial, CC BY-NC, BUSL, or a custom research licence). Link the repository as `source-available` and the licence file as `license` in place of a `code` link.

### Live deployments

```markdown
- [Name](https://primary-source) — Venue and edition · `status` · who sees the AI output
    [[paper](https://arxiv.org/abs/XXXX.XXXXX)]
    _One or two factual sentences: what the AI produces, who receives it, who makes the decision._
```

`status` is one of `announced`, `piloted` or `operational`. The primary link should be the organisation's own source (blog post, policy page, press release, or organiser paper); use news coverage only where no primary source exists, and say so in the description.

### Papers, benchmarks, surveys

Grouped by year (newest first): the year of the arXiv identifier if the paper has one; otherwise the year of the published version, or of first release for other preprints and reports. **Bold** the title if code is publicly available, and add the `[[code](...)]` link. Add the venue and year in parentheses once the paper is published:

```markdown
- **[Paper Title](https://arxiv.org/abs/XXXX.XXXXX)** (Venue Year)
    (The Nickname Paper)
    `dataset: Name`
    [[code](https://github.com/owner/repo)]
    _Optional one-line factual note._
```

Only the title line is required. The optional lines keep this order: a nickname line, when the paper is known by a name its title does not contain; a [dataset tag](#benchmarks-and-datasets); link labels; a note.

Within a year, entries with code come first. In each of the two groups, entries without an arXiv identifier come first, in alphabetical order by title, followed by arXiv papers from the newest identifier to the oldest.

File a paper once, under the task it serves. A tool or study about a **review** belongs under Editorial Workflow; one about a **manuscript** belongs under Manuscript Verification. A paper that introduces a benchmark or dataset follows the same rule: it goes with its task, not into a section of its own. The only papers filed under Benchmarks & Datasets are general-purpose peer-review corpora that serve no single task.

### Benchmarks and datasets

A paper that introduces a benchmark or dataset others can use carries a **dataset tag**, and the index under [Benchmarks & Datasets](README.md#-index-by-task) is generated from those tags. One tag covers both: papers use the two words interchangeably, so the list does not try to tell them apart.

- **When to tag.** The paper names a benchmark or dataset it introduces, announces one in its title, or says in its abstract that it introduces or releases one. Data assembled only for the paper's own experiments does not count.
- **The name.** Add the name the paper gives it: `` `dataset: Name` ``. Leave the tag bare (`` `dataset` ``) when the paper does not name it; do not invent a name.
- **Several in one paper.** Put the tags side by side on one line: `` `dataset: A` `dataset: B` ``.
- **A nickname that is the dataset.** When the name a paper is known by is its benchmark or dataset, the tag carries it and the nickname line is dropped.

After adding or changing a tag, regenerate the index and commit the result:

```bash
python3 scripts/gen_dataset_index.py --write
```

Never edit the index table by hand. CI runs the same script with `--check` and fails if the table is out of date or a tag is malformed.

### Policies

```markdown
- [Organisation: Policy name](https://policy-page) (edition or date last checked)
    _One-line factual gist of what reviewers may and may not do._
```

### Link labels

Keep the label vocabulary small and say what the link *is*: `code`, `paper`, `published`, `preprint`, `docs`, `blog`, `data`, `model`, `eval`, plus `source-available` and `license` for source-available products.

- **`eval`** — the project's own published evaluation results (self-reported, however reproducible the harness). Independent results belong in the description with a sourced attribution, not in a link label.
- **`published`** — the journal or proceedings version of a paper whose title links to the preprint.
- **`preprint`** — a freely readable version of a paper whose title links to a paywalled publication.
- Deployment and policy entries may also use short source labels that name the source: a venue (`ICML`, `NeurIPS`), `announcement`, `policy`, `update`, `news`, or an edition (`2026 edition`).
- **No package-registry links.** PyPI, npm and similar are distribution channels, not primary sources.

## Editorial policy

- **Same rules for everyone.** This list is maintained by XSci, which is itself an AI-review provider. Entries affiliated with the maintainers follow the same inclusion, ordering, format and style rules as every other entry, and are marked with † in the README. Changes to affiliated entries, and to direct comparisons involving them, go through public pull requests.
- **Stars are a signal, not a verdict.** Star ordering is an objective, CI-checked popularity signal — it is not a quality ranking or an endorsement. Closed-source products are alphabetical for the same reason.
- **Claims name their evidence.** When an entry reports that AI reviews match or beat human reviews, or any other performance result, say what kind of evidence it is: `vendor evaluation`, `offline benchmark`, `blinded expert comparison`, `field deployment` or `randomized field study`. State what was compared, on which papers, and by whom. Numbers reported by a vendor or by a venue's organisers are labelled as such.
- **Deployments name their authority.** Say who sees the AI output (author, reviewer, editor) and who makes the decision. An announcement verifies that a deployment exists; it does not verify outcomes.
- **Detection is not proof.** Prevalence estimates of AI-written reviews are reported with their source; a detector's output about an individual review is never described as established fact.
- **Neutral statuses.** Projects that go inactive or whose claims are credibly disputed move to the Archival section with a neutral status label (Disputed / Inactive / Archived), links to the evidence, and the date the status was last checked — we document, we don't editorialize.

## Style rules

- Descriptions are factual, not promotional — no superlatives, pricing, or marketing copy.
- Link to primary sources (official homepage, arXiv abstract page, publisher DOI page, GitHub repo).
- Use LF line endings (enforced by `.gitattributes`); please don't let your editor convert the file to CRLF.
- One resource per PR is easiest to review, but related batches are fine.

## Before submitting

1. Check the resource isn't already listed (search the README — projects and papers sometimes appear under a different name).
2. Verify all links resolve.
3. Confirm placement: correct section, correct year group, correct star-rank or alphabetical position.
4. For a paper that introduces a benchmark or dataset, add the dataset tag and regenerate the index.
5. State your affiliation with the resource in the PR, if any.

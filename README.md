<a name="readme-top"></a>

<h1 align="center">🔎 Awesome AI4Review</h1>

<p align="center">
    A curated guide to AI in scholarly peer review — from author feedback and editorial screening to referee reports, research integrity, evaluation, and policy.
</p>

<p align="center">
   👀 Papers and resources with <b>publicly available code</b> are marked in bold and listed first within each year.
</p>

<p align="center">
   <a href="https://github.com/sindresorhus/awesome"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
   <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache_2.0-blue.svg" alt="License: Apache 2.0"></a>
   <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs Welcome"></a>
   <a href="https://github.com/OxSci-AI/awesome-ai4review/commits/main"><img src="https://img.shields.io/github/last-commit/OxSci-AI/awesome-ai4review" alt="Last Commit"></a>
</p>

---

### 🧭 Start Here

| If you want to… | Jump to |
|---|---|
| Get feedback on a draft or preprint | [💿 Products → Open-Source](#open-source) · [AI Reviewers](#ai-reviewers) |
| Screen submissions, find reviewers, or check integrity at a journal | [Editorial Workflow & Screening](#editorial-workflow--screening) · [Research Integrity & Verification](#research-integrity--verification) |
| See where AI is already used in real review processes | [🚀 Live Deployments](#-live-deployments) |
| Check what your venue, publisher or funder allows | [📜 Policies & Guidelines](#-policies--guidelines) |
| Get oriented in the field | [📚 Surveys & Perspectives](#-surveys--perspectives) |
| Evaluate an AI reviewer, or find data to train one | [📏 Benchmarks & Datasets](#-benchmarks--datasets) · [🔬 Evaluation](#-papers---evaluation--human-ai-collaboration) |
| Build an AI reviewer | [📝 Review Generation](#-papers---review-generation) · [🔍 Manuscript Verification](#-papers---manuscript-verification) |
| Understand what can go wrong | [🚨 Risks, Bias & Integrity](#-papers---risks-bias--integrity) |

**The peer-review lifecycle, and where AI enters it**

| Stage | What AI is asked to do | Start with |
|---|---|---|
| Author feedback | Give authors private feedback on a draft or preprint | [Products](#-products) · [Review Generation](#-papers---review-generation) |
| Desk screening | Check scope, integrity, references and reporting; triage | [Desk Screening & Triage](#-desk-screening--triage) · [Manuscript Verification](#-papers---manuscript-verification) |
| Reviewer assignment | Suggest reviewers by expertise and flag potential conflicts | [Reviewer Assignment](#-reviewer-assignment) |
| Reviewing | Draft or assist a referee report; verify claims | [Review Generation](#-papers---review-generation) · [Human-AI Collaboration](#-human-ai-collaboration--attitudes) |
| Review quality control | Check reviews for errors, vagueness and policy violations | [Review Quality Assessment](#-review-quality-assessment) · [Detection of AI-Written Reviews](#-prevalence--detection-of-ai-written-reviews) |
| Discussion and rebuttal | Support author responses and reviewer discussion | [Rebuttal, Revision & Discussion](#-rebuttal-revision--discussion) |
| Meta-review and decision | Summarise reviews, surface disagreement, inform decisions | [Meta-Review & Decision Support](#-meta-review--decision-support) · [Research Judgment](#-research-judgment--decision-prediction) |
| After publication | Find errors and integrity problems in the published record | [Manuscript Verification](#-papers---manuscript-verification) |

<details>
  <summary>📋 <b>How this list is curated</b></summary>

  - **Scope.** AI for the assessment of scholarly work: referee-report generation, desk screening, reviewer assignment, review quality control, rebuttal and meta-review, manuscript verification, and the risks and policies that come with them — across disciplines, journals, conferences and funders. General "AI scientist" systems, generic writing assistants, plagiarism checkers and literature-screening tools for systematic reviews are out of scope unless a component performs a defined review or verification task.
  - **Ordering.** Open-source products are ordered by GitHub star count — an objective, CI-checked popularity signal, not a quality ranking or an endorsement. Products with fewer than 100 stars sit in a collapsed **Emerging projects** section. Closed-source products are listed alphabetically. Papers are grouped by year, newest first.
  - **Bold** marks papers and resources with publicly available code; check the linked repository for its licence terms. Papers with an arXiv identifier are grouped by the year of that identifier; all others by the year of the published version, or of first release for other preprints and reports. A venue and year in parentheses identify the published version.
  - **Benchmarks and datasets.** Each paper is filed once, under the task it serves. A paper that introduces a benchmark or dataset carries a `dataset` tag, with the name when the paper gives one, and the [index](#-index-by-task) is generated from those tags.
  - **Claims name their evidence.** Descriptions are factual, not promotional (see the [contributing guide](CONTRIBUTING.md)). A claim that AI reviews match or beat human reviews is described by its study design — `vendor evaluation`, `offline benchmark`, `blinded expert comparison`, `field deployment` or `randomized field study` — together with what was compared and on which papers. Vendor- and organiser-reported numbers are labelled as such.
  - **Deployments name their authority.** A live deployment is described by who sees the AI output and who makes the decision, with the venue's or publisher's own source.
  - **Conflicts of interest.** † marks entries affiliated with [XSci](https://xsci.com/), which maintains this list and is itself an AI-review provider. Those entries follow the same inclusion, ordering, format and style rules as every other entry, and changes to them — or to direct comparisons involving them — go through public pull requests.
  - **Archival.** Projects that are inactive, archived, or whose claims are disputed move to the [Archival](#archival) subsection with a neutral status label, the evidence, and the date the status was last checked.

</details>

<details open>
  <summary>📰 <b>In the News</b></summary>

- 📰 [[Research Information (2026-12-02)] Beyond disclosure: making peer review accountable in the AI era (partner-content viewpoint by XSci's publishing and editorial director)](https://www.researchinformation.info/viewpoint/beyond-disclosure-making-peer-review-accountable-in-the-ai-era/) †
- 📰 [[ICML (2026-11-24)] New Peer Review Policies for ICML 2027: one reviewer LLM policy, mandatory author AI disclosure, two-stage reviewing](https://blog.icml.cc/2026/11/24/new-peer-review-policies-for-icml-2027/)
- 📰 [[Retraction Watch (2026-11-19)] 'Give this paper a good review': Prompts for AI reviewers make their way into published papers](https://retractionwatch.com/2026/11/19/prompt-injection-ai-llm-peer-review-published-papers/)
- 📰 [[Nature (2026-11-06)] Preprint platform offers to pay researchers to review papers, but questions remain](https://www.nature.com/articles/d41586-026-03442-z) †
- 📰 [[Harvard working paper (2026-10-28)] King & Worthington report editors preferring AI reviews to high-quality paid human reviews in paired comparisons (not yet peer reviewed)](https://gking.harvard.edu/peerless/)
- 📰 [[Springer Nature (2026-10-26)] Springer Nature and Google DeepMind collaborate to enhance the peer review experience](https://group.springernature.com/gp/group/media/press-releases/research-partnership-with-googledeepmind-to-support-peer-review/53891572)
- 📰 [[Google Research (2026-10-14)] Analyzing technical documents with Deep Review (public release of the former Paper Assistant Tool)](https://research.google/blog/analyzing-technical-documents-with-deep-review/)
- 📰 [[TMLR (2026-10)] Each TMLR submission now receives an AI review of whether its claims are supported by evidence, available to action editors for desk rejections and decisions](https://blog.tmlr.org/2026/adapting-our-processes-to-the-changing-world-of-scientific-publication/)
- 📰 [[Times Higher Education (2026-10-05)] Grant proposals rejected by 'AI triage' to be reassessed](https://www.timeshighereducation.com/news/grant-proposals-rejected-ai-triage-be-reassessed)
- 📰 [[arXiv (2026-09-16)] Use and Effects of LLMs in Peer Review: A Randomized Experiment and Survey at ICML 2026](https://arxiv.org/abs/2609.19420)
- 📰 [[The Transmitter (2026-07-01)] Scientists decry conference's use of hidden prompts to snare AI peer reviews](https://www.thetransmitter.org/publishing/scientists-decry-conferences-use-of-hidden-prompts-to-snare-ai-peer-reviews/)
- 📰 [[openRxiv (2026-06)] bioRxiv authors can opt to send a preprint to Reviewer3 for automated feedback](https://openrxiv.org/reviewer3-feedback-option/)
- 📰 [[EMNLP (2026-05-10)] EMNLP 2026 AI Reviewing Experiment: opt-in AI reviews delivered to authors, outside the decision process](https://2026.emnlp.org/ai-reviewing-experiment/)
- 📰 [[IOP Publishing (2026-05-05)] New IOP Publishing tool detects duplicate peer reviews in push against reviewer fraud](https://ioppublishing.org/news/new-iop-publishing-tool-detects-duplicate-peer-reviews-in-push-against-reviewer-fraud/)
- 📰 [[arXiv (2026-04-15)] AI-Assisted Peer Review at Scale: The AAAI-26 AI Review Pilot](https://arxiv.org/abs/2604.13940)
- 📰 [[ICLR (2026-03-31)] A Retrospective on the ICLR 2026 Review Process](https://blog.iclr.cc/2026/03/31/a-retrospective-on-the-iclr-2026-review-process/)
- 📰 [[ERC (2026-03-24)] ERC clarifies limits on AI use in grant evaluation](https://erc.europa.eu/news-events/news/erc-clarifies-limits-ai-use-grant-evaluation)
- 📰 [[ICML (2026-03-18)] On Violations of LLM Review Policies: 497 submissions desk-rejected because their reciprocal reviewers used LLMs against policy](https://blog.icml.cc/2026/03/18/on-violations-of-llm-review-policies/)
- 📰 [[Fortune (2026-01-21)] NeurIPS accepted research papers with 100+ AI-hallucinated citations, new report claims](https://fortune.com/2026/01/21/neurips-ai-conferences-research-papers-hallucinations/)
- 📰 [[Pangram Labs (2025-11-18)] Pangram Predicts 21% of ICLR Reviews are AI-Generated (vendor estimate)](https://pangram.com/blog/pangram-predicts-21-of-iclr-reviews-are-ai-generated)
- 📰 [[Nature (2025-07)] Scientists hide messages in papers to game AI peer review](https://www.nature.com/articles/d41586-025-02172-y)

</details>

---

<details open>
  <summary>🗂️ <b>Table of Contents</b> </summary>
  <ul>
    <li><a href="#-products">💿 Products</a></li>
    <li><a href="#-live-deployments">🚀 Live Deployments</a></li>
    <li><a href="#-surveys--perspectives">📚 Surveys & Perspectives</a></li>
    <ul>
        <li><a href="#-surveys">📖 Surveys</a></li>
        <li><a href="#-perspectives--position-papers">💬 Perspectives & Position Papers</a></li>
    </ul>
    <li><a href="#-benchmarks--datasets">📏 Benchmarks & Datasets</a></li>
    <ul>
        <li><a href="#-index-by-task">📇 Index by Task</a></li>
        <li><a href="#-peer-review-corpora">📦 Peer-Review Corpora</a></li>
    </ul>
    <li><a href="#-papers---review-generation">📝 Papers - Review Generation</a></li>
    <ul>
        <li><a href="#-agentic--multi-agent-reviewers">🤖 Agentic & Multi-Agent Reviewers</a></li>
        <li><a href="#-trained-reviewer-models">🎓 Trained Reviewer Models</a></li>
    </ul>
    <li><a href="#-papers---evaluation--human-ai-collaboration">🔬 Papers - Evaluation & Human-AI Collaboration</a></li>
    <ul>
        <li><a href="#-empirical-evaluations-of-ai-reviewers">📊 Empirical Evaluations of AI Reviewers</a></li>
        <li><a href="#-human-ai-collaboration--attitudes">🤝 Human-AI Collaboration & Attitudes</a></li>
        <li><a href="#-research-judgment--decision-prediction">💡 Research Judgment & Decision Prediction</a></li>
    </ul>
    <li><a href="#-papers---editorial-workflow">📋 Papers - Editorial Workflow</a></li>
    <ul>
        <li><a href="#-desk-screening--triage">🚦 Desk Screening & Triage</a></li>
        <li><a href="#-reviewer-assignment">🧩 Reviewer Assignment</a></li>
        <li><a href="#-review-quality-assessment">✅ Review Quality Assessment</a></li>
        <li><a href="#-rebuttal-revision--discussion">🔁 Rebuttal, Revision & Discussion</a></li>
        <li><a href="#-meta-review--decision-support">🧮 Meta-Review & Decision Support</a></li>
    </ul>
    <li><a href="#-papers---manuscript-verification">🔍 Papers - Manuscript Verification</a></li>
    <li><a href="#-papers---risks-bias--integrity">🚨 Papers - Risks, Bias & Integrity</a></li>
    <ul>
        <li><a href="#-bias--reliability">🎭 Bias & Reliability</a></li>
        <li><a href="#-manipulation--prompt-injection">💉 Manipulation & Prompt Injection</a></li>
        <li><a href="#-prevalence--detection-of-ai-written-reviews">👀 Prevalence & Detection of AI-Written Reviews</a></li>
        <li><a href="#-systemic-effects">🌀 Systemic Effects</a></li>
    </ul>
    <li><a href="#-policies--guidelines">📜 Policies & Guidelines</a></li>
    <li><a href="#-peer-review-foundations">🔭 Peer Review Foundations</a></li>
    <li><a href="#-workshops--events">👥 Workshops & Events</a></li>
  </ul>
</details>

<div align="left">

**If you find this page helpful, please give it a ⭐️ — starring also keeps updates in your GitHub feed.**

_🤝 Contributions welcome! Feel free to open an issue or submit a pull request to add papers, fix links, or improve categorization — see the [contributing guide](CONTRIBUTING.md) for entry formats._

</div>

---

## 💿 Products

### Open-Source

_Ordered by the number of GitHub stars. Products with fewer than 100 stars continue the list inside the collapsed **Emerging projects** section below — they graduate into the main list once they cross that threshold. Each description starts with a role tag: `reviewer` (drafts review feedback on a manuscript), `verification` (checks references, statistics or integrity), `assignment` (matches papers to reviewers), `review-qa` (checks a review). Agent skills and prompt packs are listed only when reviewing a manuscript is their primary purpose and they document a mechanism beyond a role-play prompt; ports and adaptations are nested under their parent as unranked sub-items._

1. **[PaperJury](https://spark-to-paper-skills.github.io/paperjury/)**
     ![Star](https://img.shields.io/github/stars/Spark-To-Paper-Skills/paperjury.svg?style=social&label=Star)
     [[code](https://github.com/Spark-To-Paper-Skills/paperjury)]
     [[paper](https://arxiv.org/abs/2606.16322)]
     _`reviewer` Claude Code skill for pre-submission review of LaTeX CS papers: adversarial review, verdicts, and bounded patch-based revision under deterministic control code._

    - **[PaperJury Codex](https://github.com/Spark-To-Paper-Skills/paperjury-codex)**
        ![Star](https://img.shields.io/github/stars/Spark-To-Paper-Skills/paperjury-codex.svg?style=social&label=Star)
        [[code](https://github.com/Spark-To-Paper-Skills/paperjury-codex)]
        _Codex port of PaperJury by the same authors; listed as an unranked sub-item of its parent._

2. **[Ai-Review](https://github.com/NeuroDong/Ai-Review)**
     ![Star](https://img.shields.io/github/stars/NeuroDong/Ai-Review.svg?style=social&label=Star)
     [[code](https://github.com/NeuroDong/Ai-Review)]
     _`reviewer` LLM-assisted manuscript review with a web app; includes a Relative Rank mode comparing a manuscript against papers from a target venue._

3. **[DeepReviewer 2.0](https://github.com/ResearAI/DeepReviewer-v2)**
     ![Star](https://img.shields.io/github/stars/ResearAI/DeepReviewer-v2.svg?style=social&label=Star)
     [[code](https://github.com/ResearAI/DeepReviewer-v2)]
     [[paper](https://arxiv.org/abs/2604.09590)]
     _`reviewer` Agentic reviewer from WestlakeNLP: parses a PDF to Markdown, then a review agent reads, annotates and searches literature in a tool loop before exporting a report._

4. **[RefChecker](https://github.com/markrussinovich/refchecker)**
     ![Star](https://img.shields.io/github/stars/markrussinovich/refchecker.svg?style=social&label=Star)
     [[code](https://github.com/markrussinovich/refchecker)]
     [[paper](https://arxiv.org/abs/2607.00738)]
     _`verification` Validates references in academic papers against scholarly databases to catch fabricated citations and metadata mismatches; web UI, CLI and desktop builds._

5. **[Hallucinator](https://github.com/gianlucasb/hallucinator)**
     ![Star](https://img.shields.io/github/stars/gianlucasb/hallucinator.svg?style=social&label=Star)
     [[code](https://github.com/gianlucasb/hallucinator)]
     [[blog](https://www.bu.edu/eng/2026/06/17/fictional-bibliographies/)]
     _`verification` Extracts references from a PDF and matches them against academic databases to flag possibly fabricated citations; surfaces suspicion, not proof._

6. **[Reviewer (economics)](https://github.com/Ingar30/reviewer)**
     ![Star](https://img.shields.io/github/stars/Ingar30/reviewer.svg?style=social&label=Star)
     [[code](https://github.com/Ingar30/reviewer)]
     _`reviewer` Reproducible multi-agent reviewer for academic economics papers run through Codex or Claude Code, with local PDF preprocessing, validation and editor assembly._

7. **[coarse](https://coarse.ink)**
     ![Star](https://img.shields.io/github/stars/Davidvandijcke/coarse.svg?style=social&label=Star)
     [[code](https://github.com/Davidvandijcke/coarse)]
     [[eval](https://coarse.ink/compare)]
     _`reviewer` Multi-agent pipeline (CLI and web) producing a Markdown referee report with quote-verified comments, using the user's own LLM API key._

8. **[statcheck](https://statcheck.io)**
     ![Star](https://img.shields.io/github/stars/MicheleNuijten/statcheck.svg?style=social&label=Star)
     [[code](https://github.com/MicheleNuijten/statcheck)]
     [[paper](https://doi.org/10.3758/s13428-015-0664-2)]
     _`verification` R package and web app that extracts APA-style test results, recomputes p-values and flags inconsistencies; deterministic, no LLM._

9. **[Anti-Autoresearch](https://github.com/wanshuiyin/Anti-Autoresearch)**
     ![Star](https://img.shields.io/github/stars/wanshuiyin/Anti-Autoresearch.svg?style=social&label=Star)
     [[code](https://github.com/wanshuiyin/Anti-Autoresearch)]
     _`verification` Reviewer-side integrity forensics for AI-generated research papers: 61 self-consistency and fabrication signals with a deterministic verdict._

10. **[OpenAIReview](https://openaireview.org)**
     ![Star](https://img.shields.io/github/stars/ChicagoHAI/OpenAIReview.svg?style=social&label=Star)
     [[code](https://github.com/ChicagoHAI/OpenAIReview)]
     [[blog](https://openaireview.org/blog.html)]
     [[eval](https://arxiv.org/abs/2606.19749)]
     _`reviewer` Python tool and web demo from the Chicago Human+AI Lab that reads a paper sequentially and outputs comments anchored to quoted passages._

11. **[AI Peer Review](https://github.com/poldrack/ai-peer-review)**
     ![Star](https://img.shields.io/github/stars/poldrack/ai-peer-review.svg?style=social&label=Star)
     [[code](https://github.com/poldrack/ai-peer-review)]
     _`reviewer` Runs several LLMs as independent reviewers of a paper, then generates a meta-review of the key points; built for neuroscience papers._

    - **[ai-peer-review-skill](https://github.com/AlexWortega/ai-peer-review-skill)**
        ![Star](https://img.shields.io/github/stars/AlexWortega/ai-peer-review-skill.svg?style=social&label=Star)
        [[code](https://github.com/AlexWortega/ai-peer-review-skill)]
        _Claude Code skill adapted from AI Peer Review, using parallel reviewer subagents; listed as an unranked sub-item of its parent._

12. **[Open ScholarPeer](https://github.com/amirkiarafiei/open-scholar-peer)**
     ![Star](https://img.shields.io/github/stars/amirkiarafiei/open-scholar-peer.svg?style=social&label=Star)
     [[code](https://github.com/amirkiarafiei/open-scholar-peer)]
     [[paper](https://arxiv.org/abs/2601.22638)]
     _`reviewer` Community implementation of the ScholarPeer multi-agent review framework as skills, slash commands and MCP tools for AI coding agents._

<details>
  <summary>🌱 <b>Emerging projects</b> (fewer than 100 stars)</summary>

13. **[Reviewer 2](https://github.com/isitcredible/reviewer2)**
     ![Star](https://img.shields.io/github/stars/isitcredible/reviewer2.svg?style=social&label=Star)
     [[code](https://github.com/isitcredible/reviewer2)]
     _`reviewer` Chain of 30+ Gemini calls producing an adversarial critical review of an academic PDF; the original hosted service at isitcredible.com has been retired._

14. **[Paper-Reviewer Matcher](https://github.com/titipata/paper-reviewer-matcher)**
     ![Star](https://img.shields.io/github/stars/titipata/paper-reviewer-matcher.svg?style=social&label=Star)
     [[code](https://github.com/titipata/paper-reviewer-matcher)]
     _`assignment` Python package for paper-reviewer assignment using topic modelling and linear programming under load and conflict constraints._

15. **[FactReview](https://github.com/DEFENSE-SEU/FactReview)**
     ![Star](https://img.shields.io/github/stars/DEFENSE-SEU/FactReview.svg?style=social&label=Star)
     [[code](https://github.com/DEFENSE-SEU/FactReview)]
     [[paper](https://arxiv.org/abs/2604.04074)]
     _`reviewer` Reviews ML papers by tagging each major claim with a verdict linked to the paper, the literature, or numbers reproduced by running the paper's code._

16. **[Best-Paper-Review-Skill](https://gulucaptain.github.io/Best-Paper-Review-Skill/)**
     ![Star](https://img.shields.io/github/stars/gulucaptain/Best-Paper-Review-Skill.svg?style=social&label=Star)
     [[code](https://github.com/gulucaptain/Best-Paper-Review-Skill)]
     _`reviewer` Claude/Codex skill for reviewing ML/CV papers: page-anchored evidence checked by script, parallel novelty search per contribution, and an independent critic subagent._

17. **[Peer Review Assistant](https://github.com/stephenturner/skill-peer-review-assistant)**
     ![Star](https://img.shields.io/github/stars/stephenturner/skill-peer-review-assistant.svg?style=social&label=Star)
     [[code](https://github.com/stephenturner/skill-peer-review-assistant)]
     _`reviewer` Skill for pre-submission mock review that runs targeted Consensus literature searches to test background claims, missing citations and methods currency._

18. **[OpenReview Expertise](https://github.com/openreview/openreview-expertise)**
     ![Star](https://img.shields.io/github/stars/openreview/openreview-expertise.svg?style=social&label=Star)
     [[code](https://github.com/openreview/openreview-expertise)]
     _`assignment` Paper-reviewer affinity models (e.g. SPECTER-based) used to compute expertise scores for the OpenReview matching system._

19. **[Review Feedback Agent](https://github.com/zou-group/review_feedback_agent)**
     ![Star](https://img.shields.io/github/stars/zou-group/review_feedback_agent.svg?style=social&label=Star)
     [[code](https://github.com/zou-group/review_feedback_agent)]
     [[paper](https://arxiv.org/abs/2504.09737)]
     [[blog](https://blog.iclr.cc/2025/04/15/leveraging-llm-feedback-to-enhance-review-quality/)]
     _`review-qa` LLM agent deployed at ICLR 2025 that gives reviewers optional feedback on vague, mistaken or unprofessional review comments._

20. **[CMU Paper Reviewer](https://prometheus-eval.github.io/cmu-paper-reviewer/)**
     ![Star](https://img.shields.io/github/stars/prometheus-eval/cmu-paper-reviewer.svg?style=social&label=Star)
     [[code](https://github.com/prometheus-eval/cmu-paper-reviewer)]
     [[paper](https://arxiv.org/abs/2605.20668)]
     [[data](https://huggingface.co/datasets/prometheus-eval/peerreview-bench)]
     _`reviewer` OpenHands-based agentic reviewer with a web demo that returns the most critical issues (five by default) for an uploaded paper._

21. **[OpenReviewer (multi-agent)](https://github.com/AliManjotho/open-reviewer)**
     ![Star](https://img.shields.io/github/stars/AliManjotho/open-reviewer.svg?style=social&label=Star)
     [[code](https://github.com/AliManjotho/open-reviewer)]
     _`reviewer` Multi-agent system for pre-submission review and integrity auditing across methodology, experiments, citations and cross-section consistency._

22. **[AI Paper Review](https://github.com/UnaryLab/ai-paper-review)**
     ![Star](https://img.shields.io/github/stars/UnaryLab/ai-paper-review.svg?style=social&label=Star)
     [[code](https://github.com/UnaryLab/ai-paper-review)]
     [[paper](https://arxiv.org/abs/2606.01013)]
     _`reviewer` Runs a pool of AI reviewer personas in parallel on a PDF, then clusters and ranks their comments by how many reviewers raised them._

23. **[Agentic Paper Review System](https://github.com/ngstcf/agentic-paper-review)**
     ![Star](https://img.shields.io/github/stars/ngstcf/agentic-paper-review.svg?style=social&label=Star)
     [[code](https://github.com/ngstcf/agentic-paper-review)]
     [[blog](https://c3.unu.edu/blog/agentic-paper-review-release)]
     _`reviewer` United Nations University tool scoring papers against configurable criteria, comparing multiple LLMs with a judge agent, at batch scale._

</details>

### Closed-Source

_Hosted or proprietary products, **alphabetical within each group** — the order carries no ranking. Source-available products (public code under a non-open-source licence) are listed here with `source-available` and `license` links. Descriptions paraphrase each vendor's own public materials; `eval` links lead to the vendor's own evaluation._

#### AI Reviewers

-  [CSPaper Review](https://cspaper.org)
   [[eval](https://cspaper.org/benchmark)]
   _Venue-specific reviews for computer-science papers, plus idea, correctness, code and reference checks; its reviewer is used in TMLR's AI soundness review._

-  [Econ Paper Review Skill](https://openecon.ai)
   [[source-available](https://github.com/hanlulong/econ-paper-review-skill)]
   [[license](https://github.com/hanlulong/econ-paper-review-skill/blob/main/LICENSE)]
   _Agent skill for Claude Code and Codex that writes a referee report on an economics paper with verified comments and a revision plan; PolyForm Noncommercial licence._

-  [Explore Science](https://explorescience.ai)
   [[blog](https://explorescience.ai/blog)]
   _Formerly Paper-Wizard; reviews manuscripts with located comments, reference checks, a 0-100 score and a chat assistant._

-  [Google Deep Review](https://research.google/deepreview/)
   [[blog](https://research.google/blog/analyzing-technical-documents-with-deep-review/)]
   [[paper](https://arxiv.org/abs/2606.28277)]
   _Formerly Paper Assistant Tool (PAT); agentic feedback and technical verification of documents, piloted for pre-submission author feedback at STOC, ICML and NeurIPS 2026._

-  [Liner Peer Review](https://liner.com/features/research-agents/peer-review)
   [[blog](https://liner.com/news/liner-new-research-ai-agents)]
   _Research-agent feature with five sub-agents assessing novelty, rigor, clarity, impact and limitations of a draft._

-  [ManuscriptMind](https://manuscriptmind.com)
   _Analyzes methodology, statistics and literature of an uploaded manuscript, classifies issues by severity, and optionally verifies citations._

-  [Manusights](https://manusights.com)
   _Pre-submission readiness scan and full review scored on eight dimensions, with citation-claim verification and journal-fit guidance._

-  [PeerGenius](https://peergenius.ai)
   _Up to seven specialist AI reviewers read a manuscript in parallel; results are merged into one prioritized decision letter._

-  [PeerReviewAI](https://peerreviewai.org)
   _Detects study design and reporting guideline, checks references against PubMed and Crossref, and produces a sectioned review report._

-  [q.e.d Science](https://www.qedscience.com)
   [[blog](https://connect.biorxiv.org/news/2025/11/04/qed_review_tool)]
   _Decomposes a manuscript or grant proposal into claims, flags gaps in logic and evidence, and compares novelty against the literature._

-  [Refine](https://refine.ink)
   [[blog](https://refine.ink/blog)]
   _Reviews a document for technical errors and inconsistencies across text, tables and figures; returns ranked, passage-anchored comments; REST API and MCP._

-  [Researcher (CycleReviewer / DeepReviewer v1)](https://github.com/zhu-minjun/Researcher)
   [[source-available](https://github.com/zhu-minjun/Researcher)]
   [[license](https://github.com/zhu-minjun/Researcher/blob/main/LICENSE.md)]
   [[paper](https://arxiv.org/abs/2503.08569)]
   _Python library and fine-tuned models for automated review (CycleReviewer, DeepReviewer) and research generation; custom research licence._

-  [Reviewer3](https://reviewer3.com)
   [[eval](https://reviewer3.com/evidence/reviewbench)]
   [[paper](https://www.biorxiv.org/content/10.64898/2026.04.17.719279v1)]
   _Multi-agent checks on a manuscript (claims, methods, references, code reproducibility) with drafted review reports; also offers journal submission screening._

-  [SAI Review](https://sai.science/review)
   [[docs](https://sai.science/arena)]
   _Referee-style report with inline comments from SAI Labs; optional tiers check supplementary code and data or attempt replication._

-  [Skepthical](https://skepthical-ai.org)
   [[paper](https://arxiv.org/abs/2611.17052)]
   [[eval](https://github.com/inigozubeldia/skepthical-benchmark)]
   _Multi-agent reviewer from Denario Labs that retrieves cited papers, checks mathematics with computer algebra, and runs code to recompute numerical claims._

-  [Stanford Agentic Reviewer](https://paperreview.ai)
   [[docs](https://paperreview.ai/tech-overview)]
   _Free web tool from the Stanford ML Group that retrieves related arXiv work and emails an AI-generated review, optionally targeted to a venue._

-  [xPeerd](https://xpeerd.com)
   [[eval](https://xpeerd.com/xpeer-benchmark)]
   [[paper](https://arxiv.org/abs/2510.02027)]
   [[data](https://github.com/khalid-saqr/xPeerd_Evaluation)]
   _Web front end to the xPeer engine; generates a structured simulated peer-review report with summary, major and minor revisions, and recommendation._

-  [XSci](https://xsci.com) †
   [[docs](https://xsci.com/ai-paper-review)]
   [[blog](https://xsci.com/news)]
   _Preprint platform offering optional publication of labelled AI review reports and a separate expert assessment that can award certification. Maintainer-affiliated._

#### Editorial Workflow & Screening

-  [Alchemist Review](https://www.hum.works/review)
   [[blog](https://blog.hum.works/posts/hum-launches-alchemist-review)]
   _Hum's editor-facing screening: journal-fit scoring, manuscript summary dashboard, chat assistant, and citation validation including retracted or fabricated references._

-  [EditorialPilot](https://editorialpilot.integranxt.com/)
   _Integra's manuscript screening tool running configurable language, technical and integrity checks, with Editorial Manager and ScholarOne integrations._

-  [Eliza](https://www.world-brain-scholar.eu/)
   _World Brain Scholar's publisher assistant: journal matching, reference analysis, chat-with-paper for reviewers, review generation and decision-support summaries._

-  [Enago Read AI Peer Review Workspace](https://www.read.enago.com/ai-peer-review-workspace/)
   _Reviewer workspace for publishers in which LLM-generated insights are validated by human reviewers, with copilot Q&A and multi-LLM cross-checking._

-  [Global Campus](https://globalcampus.ai/)
   _Semantic search for reviewers, experts and journals with affiliation-based conflict-of-interest filtering._

-  [Paperpal Preflight](https://paperpal.com/preflight)
   _Cactus Communications' modular manuscript assessment for publishers: screening, integrity flags, reviewer-style assessment, and AI-text, image and plagiarism checks._

-  [Penelope.ai](https://www.penelope.ai)
   _Checks manuscripts against journal requirements (statements, structure, references) and returns annotated feedback to authors and editors._

-  [Prophy Referee Finder](https://www.prophy.ai/)
   [[docs](https://www.prophy.ai/referee-finder/)]
   _Finds candidate reviewers for a manuscript or proposal by semantic matching, with conflict-of-interest filters and an API._

-  [Reviewer.ly](https://reviewerly.ca)
   [[docs](https://reviewerly.ca/products/)]
   [[paper](https://doi.org/10.1145/3627673.3679081)]
   _Suite for editors and funders: reviewer matching (PeerFect), conflict-of-interest checks (PeerClear), review-quality scoring (PeeriScope), review-claim verification (Peerispect) and acceptance prediction (Peerevue)._

-  [ScholarOne Editor AI Console](https://www.silverchair.com/ai-lab/editor-ai-console/)
   _Silverchair's optional ScholarOne Manuscripts extension that analyzes submissions against journal aims and scope using editor-editable prompts._

#### Research Integrity & Verification

-  [Clear Skies](https://clear-skies.co.uk)
   [[docs](https://clear-skies.co.uk/solutions/)]
   _Integrity platform that screens submissions and monitors published articles for paper-mill and retraction-risk signals._

-  [DataSeer](https://dataseer.ai)
   _Identifies datasets associated with research texts and audits compliance with open-science policies._

-  [Imagetwin](https://imagetwin.ai)
   [[docs](https://imagetwin.ai/docs/api/)]
   _Screens figures for duplication, manipulation, plagiarism and AI generation against a database of published figures._

-  [Problematic Paper Screener](https://dbrech.irit.fr/pls/apex/f?p=9999:1)
   [[paper](https://arxiv.org/abs/2107.06751)]
   _Free academic service screening the published literature for tortured phrases, SCIgen/Mathgen text, and citations to retracted or flagged papers._

-  [Proofig AI](https://www.proofig.com)
   _Detects image duplication, manipulation and AI-generated images in manuscripts; sister products check references and whole-manuscript integrity._

-  [ReviewerZero](https://www.reviewerzero.ai)
   [[docs](https://www.reviewerzero.ai/docs)]
   _Checks figures, recomputes reported statistics, validates references, and offers structured AI peer reviews for publishers and integrity teams._

-  [SciScore](https://www.sciscore.com)
   [[paper](https://doi.org/10.1016/j.isci.2020.101698)]
   _Checks methods sections against MDAR, ARRIVE and CONSORT reporting items and resource identifiers, returning a report and score._

-  [Signals](https://www.research-signals.com)
   [[docs](https://www.research-signals.com/how-it-works/)]
   _Screens manuscripts at submission using signals on authors, references and content, with journal monitoring dashboards._

-  [STM Integrity Hub](https://stm-assoc.org/stm-integrity-hub/)
   _Shared publisher service that screens submitted manuscripts for paper-mill signals using its own and third-party detectors._

-  [Veracity](https://groundedai.company)
   [[docs](https://groundedai.company/research/)]
   _Grounded AI's citation verification platform that checks whether references exist and match their metadata; also used inside Alchemist Review._

### Archival

_Projects that are inactive or whose claims have been disputed by third parties. Status labels note the evidence and when the status was last checked._

-  [Rigorous](https://github.com/Agentic-Systems-Lab/rigorous) ❄️ Inactive (no commits since 2025-08; hosted site `rigorous.review` no longer resolves; last checked 2026-11)
   [[code](https://github.com/Agentic-Systems-Lab/rigorous)]
   _Multi-agent manuscript reviewer that output structured feedback, JSON and a PDF report._

-  [ChatGPT - Review & Rebuttal](https://github.com/LinXueyuanStdio/chatgpt-review-rebuttal-extension) ❄️ Inactive (no commits since 2023-03; last checked 2026-11)
   [[code](https://github.com/LinXueyuanStdio/chatgpt-review-rebuttal-extension)]
   _Browser extension that generated reviews and rebuttals inside OpenReview pages using ChatGPT; an early artefact of LLM use in reviewing._

-  [ChatOpenReview](https://github.com/kaixindelele/ChatOpenReview) ❄️ Inactive (no commits since 2023-04; last checked 2026-11)
   [[code](https://github.com/kaixindelele/ChatOpenReview)]
   _Community effort to fine-tune a review and rebuttal model on OpenReview data._

-  [The Black Spatula Project](https://the-black-spatula-project.github.io/) ❄️ Inactive (main repository untouched since 2024-12; last checked 2026-11)
   [[code](https://github.com/The-Black-Spatula-Project/black-spatula-project)]
   [[blog](https://secondthoughts.ai/p/the-black-spatula-project)]
   _Volunteer initiative testing how well LLMs detect errors in published scientific papers._

---

## 🚀 Live Deployments

_AI used inside a live review process, as documented by the venue, publisher or funder. Each entry gives the venue and edition, a **status** (`announced`, `piloted` or `operational`), and **who sees the AI output**: authors only, reviewers, or the editors and committees who decide. An announcement documents the intended workflow; deployment reports establish what ran, and evaluation reports establish what was measured._

### Conferences

- [AAAI-26 AI Review Pilot](https://aaai.org/aaai-launches-ai-powered-peer-review-assessment-system/) — AAAI-26 · `piloted` · decision-facing supplement
    [[paper](https://arxiv.org/abs/2604.13940)]
    _Organisers report one labelled AI-generated review for each of 22,977 main-track submissions that entered full review, plus AI discussion summaries; the AI review carried no score and human committees made all decisions._

- [AAAI-27 AI-generated supplementary review](https://aaai.org/conference/aaai/aaai-27/main-technical-track-call/) — AAAI-27 · `announced` · decision-facing supplement
    _The call continues the pilot: reviewers see the labelled AI review after submitting their own, authors see it at Phase 1 rejection or during author response, and senior committee members receive AI discussion summaries._

- [ICLR Review Feedback Agent](https://blog.iclr.cc/2025/04/15/leveraging-llm-feedback-to-enhance-review-quality/) — ICLR 2025 · `piloted` · reviewer-facing
    [[paper](https://arxiv.org/abs/2504.09737)]
    [[code](https://github.com/zou-group/review_feedback_agent)]
    [[announcement](https://blog.iclr.cc/2024/10/09/iclr2025-assisting-reviewers/)]
    _Optional LLM feedback on vague, mistaken or unprofessional comments in human reviews, sent to a random subset of reviews and studied as a randomized experiment._

- [ACL Rolling Review REVAS review assistant](https://aclrollingreview.org/revas-may26) — ARR March and May 2026 cycles · `piloted` · reviewer-facing
    _Reviewers were encouraged to try an experimental review-support tool on their own draft reviews._

- [Google Paper Assistant Tool (PAT) author feedback](https://research.google/blog/analyzing-technical-documents-with-deep-review/) — STOC 2026, ICML 2026, NeurIPS 2026, ICLR 2027 · `piloted` · author-facing
    [[STOC](https://research.google/blog/gemini-provides-automated-feedback-for-theoretical-computer-scientists-at-stoc-2026/)]
    [[ICML](https://blog.icml.cc/2026/03/30/retrospective-on-pat-x-icml-2026-ai-paper-assistant-program/)]
    [[NeurIPS](https://blog.neurips.cc/2026/04/21/neurips-supports-authors-with-googles-paper-assistant-tool-pat/)]
    [[ICLR](https://blog.iclr.cc/2026/09/10/making-googles-paper-assistant-tool-pat-available-to-iclr-submitters/)]
    [[paper](https://arxiv.org/abs/2606.28277)]
    _Opt-in, private pre-submission feedback for authors; output is not visible to reviewers or chairs and plays no part in decisions._

- [EMNLP AI Reviewing Experiment](https://2026.emnlp.org/ai-reviewing-experiment/) — EMNLP 2026 · `piloted` · author-facing
    [[update](https://2026.emnlp.org/ai-reviewing-experiment-update/)]
    _Opt-in experiment (7,921 submissions, organiser-reported) randomly allocating each submission to an AI review system; AI reviews are visible to authors and the AI Review Chairs, not to reviewers or area chairs._

- [NeurIPS AI-Assisted Reviewing Experiment](https://neurips.cc/Conferences/2026/ai-reviewing-experiment) — NeurIPS 2026 · `piloted` · reviewer-facing
    [[handbook](https://neurips.cc/Conferences/2026/MainTrackHandbook)]
    _For opted-in papers and volunteer reviewers, the protocol assigns each reviewer-paper pairing to no assistance, open-ended assistance or structured assistance from a sanctioned LLM inside OpenReview._

- [NeurIPS Checklist Assistant](https://blog.neurips.cc/2024/12/10/results-of-the-neurips-2024-experiment-on-the-usefulness-of-llms-as-an-author-checklist-assistant-for-scientific-papers/) — NeurIPS 2024 · `piloted` · author-facing
    [[paper](https://arxiv.org/abs/2411.03417)]
    _LLM verification of the author checklist before submission; 234 submissions used it, and organisers also report it could be gamed._

- [ICML LLM-policy enforcement](https://blog.icml.cc/2026/03/18/on-violations-of-llm-review-policies/) — ICML 2026 · `operational` · integrity screening of reviews
    [[policy](https://icml.cc/Conferences/2026/LLM-Policy)]
    [[paper](https://arxiv.org/abs/2609.19420)]
    _Hidden watermark instructions in submission PDFs flagged LLM use under the no-LLM policy; ICML reports 795 manually confirmed violations and desk-rejected 497 submissions whose designated reciprocal reviewers had violated the policy._

- [ICLR LLM detection and reference checking](https://blog.iclr.cc/2026/03/31/a-retrospective-on-the-iclr-2026-review-process/) — ICLR 2026 · `operational` · integrity screening of reviews and submissions
    [[policy](https://blog.iclr.cc/2025/11/19/iclr-2026-response-to-llm-generated-papers-and-reviews/)]
    _Area chairs received a flag when two detectors both classed a review as wholly AI-generated, as one input to review-quality assessment; references were machine-checked and humans verified flagged ones before desk rejection._

- [CVPR official LLM assistant](https://cvpr.thecvf.com/Conferences/2027/ReviewerGuidelines) — CVPR 2027 · `announced` · reviewer-facing
    _Reviewer guidelines provide an optional official LLM assistant inside OpenReview, the only LLM that may be given paper or review content; they also describe LLM-supported review-quality checks and rebuttal summaries._

- [Agents4Science](https://agents4science.stanford.edu) — 2025 · `piloted` · AI as first-round reviewer
    [[paper](https://arxiv.org/abs/2511.15534)]
    _Open conference requiring AI agents as primary authors and first-round reviewers, with reviews and prompts released._

### Journals, Publishers & Preprint Servers

- [TMLR AI soundness review](https://blog.tmlr.org/2026/adapting-our-processes-to-the-changing-world-of-scientific-publication/) — TMLR, from 2026-10 · `operational` · decision-facing supplement
    [[design](https://blog.tmlr.org/2026/ai-reviews-at-tmlr-for-assessing-soundness/)]
    [[eval](https://www.cs.cmu.edu/~nihars/preprints/TMLR_AI_reviewer_evals.pdf)]
    _Each submission receives an AI review, from CSPaper's reviewer, of whether its claims are supported by evidence; it is available to action editors at desk screening and alongside human reviews, and they may use it in their decision._

- [openRxiv × Reviewer3](https://openrxiv.org/reviewer3-feedback-option/) — bioRxiv, from 2026-06 · `operational` · author-facing
    _After submitting to bioRxiv, authors can opt to send their preprint to Reviewer3 from the Author Area for automated feedback._

- [bioRxiv × q.e.d Science](https://connect.biorxiv.org/news/2025/11/04/qed_review_tool) — bioRxiv, from 2025-11 · `piloted` · author-facing
    [[announcement](https://openrxiv.org/enabling-review-options/)]
    _openRxiv's first AI-review pilot, available to bioRxiv authors, who can opt to send a preprint to a claim-and-evidence review service._

- [Springer Nature editorial AI tools](https://group.springernature.com/gp/group/media/press-releases/ai-tools-support-less-friction-and-increased-author-satisfaction/27849346) — 2025-26 · `operational` · editor-facing screening and reviewer recommendation
    [[announcement](https://group.springernature.com/gp/group/media/press-releases/ai-tool-to-help-streamline-integrity-and-ethics-checks/27730892)]
    _In-house tools in the Snapp platform for editor evaluation, reviewer recommendation, transfer suggestions and integrity checks; usage figures are publisher-reported._

- [Springer Nature × Google DeepMind reviewer assistant](https://group.springernature.com/gp/group/media/press-releases/research-partnership-with-googledeepmind-to-support-peer-review/53891572) — 2026-10 · `announced` · reviewer-facing
    [[news](https://www.timeshighereducation.com/news/google-deepmind-and-springer-nature-create-ai-peer-review-tool)]
    _Research partnership co-designing a Gemini-based assistant for peer reviewers; the publisher describes a prototype in testing._

- [Frontiers AIRA](https://www.frontiersin.org/about/artificial-intelligence) — since 2018 · `operational` · editor- and reviewer-facing
    [[docs](https://www.frontiersin.org/guidelines/aira-review-guide-reviewers)]
    _In-house suite running quality and integrity checks on submissions, plus an in-platform assistant reviewers can query; use must be declared._

- [IOP Publishing Duplicate Review Checker](https://ioppublishing.org/news/new-iop-publishing-tool-detects-duplicate-peer-reviews-in-push-against-reviewer-fraud/) — 2026-05 · `operational` · integrity screening of reviews
    _Machine-learning tool that flags reused or near-identical reviewer reports to editors; counts are publisher-reported._

- [Hum Alchemist Review pilots](https://blog.hum.works/posts/ieee-launches-pilot-with-hums-alchemist-review) — IEEE 2025-09, IOP Publishing 2025-12, AIP Publishing 2026-06 · `piloted` · editor-facing screening
    [[IOPP](https://blog.hum.works/posts/iop-publishing-expands-alchemist-review)]
    [[AIP](https://publishing.aip.org/about/news/aip-publishing-partners-with-hum-to-strengthen-quality-control-for-aip-conference-proceedings/)]
    _Publisher pilots of an AI manuscript-assessment tool for editors; sources are vendor and publisher announcements._

- [Refine × economics societies](https://refine.ink/blog/economics-journal-partnerships) — 2026-08 · `announced` · technical checks on submissions
    _Vendor-announced partnership with the American Economic Association and the Econometric Society._

- [aiXiv](https://aixiv.science) — from 2025 · `operational` · AI as reviewer
    [[paper](https://arxiv.org/abs/2508.15126)]
    _Platform where proposals and papers from AI and human scientists are submitted, reviewed by AI agents, and iteratively revised._

- [AiraXiv](https://airaxiv.com) — from 2025 · `operational` · AI as reviewer
    [[paper](https://arxiv.org/abs/2605.21481)]
    _Preprint platform for AI-generated and human-authored papers with an AI review system; from WestlakeNLP._

### Funders

- ["la Caixa" Foundation AI-assisted prescreening](https://doi.org/10.1017/dap.2024.41) — 2023 funding round · `piloted` · prescreening with human check
    _A model flagged proposals unlikely to succeed and human reviewers confirmed or rescued each flag; reported in Data & Policy with an ethical analysis._

- [UKRI AI-assisted assessment trial](https://www.ukri.org/news/ukri-modernises-grant-assessment-for-the-age-of-ai/) — from 2026-10 · `announced` · retrospective comparison
    [[news](https://www.chemistryworld.com/news/ukri-opens-up-grant-proposal-data-to-explore-using-ai-to-smooth-peer-review/4022597.article)]
    _Among eight grant-assessment measures, a retrospective AI-assisted assessment trial comparing against past funding decisions._

- [CRANE "AI triage"](https://www.timeshighereducation.com/news/ai-only-research-grant-rejection-ukri-funded-call-sparks-alarm) — EPSRC-funded call, 2026-09 · `piloted` · automated triage
    [[news](https://www.timeshighereducation.com/news/grant-proposals-rejected-ai-triage-be-reassessed)]
    _Times Higher Education reports that LLM triage rejected nearly half of 179 proposals without human review, and that the organisers then committed to reassessing them._

---

## 📚 Surveys & Perspectives

### 📖 Surveys

#### 🗓️ 2026

- [Artificial Intelligence in Peer Review: A Bibliometric-Guided Thematic Review and a Task-Contingent Legitimacy Framework](https://doi.org/10.3390/publications14040063) (Publications 2026)

- [Artificial intelligence in scholarly peer review: a scoping review of applications, risks, and governance challenges](https://doi.org/10.1016/j.ijmedinf.2026.106418) (International Journal of Medical Informatics 2026)
    _PRISMA-ScR review of 189 sources separating assistive from autonomous uses._

- [From assistance to accountability: a systematic scoping review of LLMs in responsible scholarly review, research integrity, and scientometrics](https://doi.org/10.1186/s41073-026-00239-6) (Research Integrity and Peer Review 2026)
    _Scoping review of 74 studies from 2023-2025._

- [Transforming Science with Large Language Models: A Survey on AI-assisted Scientific Discovery, Experimentation, Content Generation, and Evaluation](https://doi.org/10.1145/3845596) (ACM Computing Surveys 2026)
    _Covers peer review as one of five tasks across the research lifecycle._

- [AI-Assisted Peer Review Across Research Communities: From Reviewer AI Policies to LLM Review Quality](https://arxiv.org/abs/2608.03581)

- [LLM-Based Scientific Peer Review: Methods, Benchmarks, and Reliability Challenges](https://arxiv.org/abs/2606.25057)

- [Can AI Be a Good Peer Reviewer? A Survey of Peer Review Process, Evaluation, and the Future](https://arxiv.org/abs/2604.27924) (ACL 2026)
    [[published](https://aclanthology.org/2026.acl-long.1504/)]

#### 🗓️ 2025

- [Large language models in peer review: challenges and opportunities](https://doi.org/10.1007/s11192-025-05440-w) (Scientometrics 2025)

- [Large language models for automated scholarly paper review: A survey](https://arxiv.org/abs/2501.10326) (Information Fusion 2025)
    [[published](https://doi.org/10.1016/j.inffus.2025.103332)]

#### 🗓️ 2024

- [An Analysis of Tasks and Datasets in Peer Reviewing](https://aclanthology.org/2024.sdp-1.24/) (SDP Workshop at ACL 2024)

- [Artificial intelligence to support publishing and peer review: A summary and review](https://doi.org/10.1002/leap.1570) (Learned Publishing 2024)
    _Finds automation useful for reviewer finding and initial quality control, with the value of AI for reviewing itself not yet demonstrated at the time._

- [What Can Natural Language Processing Do for Peer Review?](https://arxiv.org/abs/2405.06563)

#### 🗓️ 2022

- [Challenges, experiments, and computational solutions in peer review](https://doi.org/10.1145/3528086) (Communications of the ACM 2022)
    [[preprint](https://www.cs.cmu.edu/~nihars/preprints/SurveyPeerReview.pdf)]
    _Overview of peer-review problems (bias, noise, dishonesty, assignment) with experimental evidence and computational remedies._

#### 🗓️ 2021

- [Automated scholarly paper review: Concepts, technologies, and challenges](https://arxiv.org/abs/2111.07533) (Information Fusion 2023)
    [[published](https://doi.org/10.1016/j.inffus.2023.101830)]

### 💬 Perspectives & Position Papers

#### 🗓️ 2026

- [Designing AI-Augmented Peer Review](https://doi.org/10.3386/w35688) (NBER Working Paper 2026)
    _Theory of when sharing AI assessments with reviewers reduces the information editors receive; proposes randomized policy evaluation._

- [Fighting Fire with Fire: Infusing Artificial Intelligence into Peer Review to Sustain Quality Scholarship](https://doi.org/10.1287/mnsc.2026.00184) (Management Science 2026)
    _Proposes an LLM as a trained, contestable frontline reviewer and models when this improves turnaround and decision accuracy._

- [Giving AI a seat at the peer review table](https://www.nature.com/articles/s41587-026-03369-w) (Nature Biotechnology 2026)

- [Large language models and responsible research evaluation: an extension of the Leiden Manifesto](https://doi.org/10.1007/s11192-026-05552-x) (Scientometrics 2026)

- [More Versus Better: Artificial Intelligence, Incentives, and the Emerging Crisis in Peer Review](https://doi.org/10.1287/orsc.2026.ed.v37.n3) (Organization Science 2026)
    _Journal task-force report on rising submissions and AI-generated review text at one management journal._

- [The future of peer review requires AI support, not AI bans](https://doi.org/10.1038/d41586-026-02631-0) (Nature 2026)

- [Using AI to improve peer review and research integrity in scientific journals](https://doi.org/10.1093/haschl/qxag028) (Health Affairs Scholar 2026)

- [When AI-assisted criticism scales, peer review needs an obligation threshold](https://www.nature.com/articles/s42256-026-01349-y) (Nature Machine Intelligence 2026)

- [Change the Funnel, Not Who May Submit: Engineering Peer Review for the Flood](https://arxiv.org/abs/2611.01076)

- [Ignore the Writing: A Proposal for Peer Review in the Age of AI](https://arxiv.org/abs/2610.38062)

- [Stop Automating Peer Review Without Rigorous Evaluation](https://arxiv.org/abs/2605.03202) (ICML 2026)
    _Position paper arguing today's AI systems should not produce paper reviews, grounded in a human-versus-AI comparison of ICLR 2026 reviews._

- [When AI reviews science: Can we trust the referee?](https://arxiv.org/abs/2604.23593) (The Innovation Informatics 2026)

- [Beyond Detection: Governing GenAI in Academic Peer Review as a Sociotechnical Challenge](https://arxiv.org/abs/2603.20214)

- [Reimagining Peer Review Process Through Multi-Agent Mechanism Design](https://arxiv.org/abs/2601.19778) (ICSE 2026)

- [Preventing the Collapse of Peer Review Requires Verification-First AI](https://arxiv.org/abs/2601.16909)

- [Position on LLM-Assisted Peer Review: Addressing Reviewer Gap through Mentoring and Feedback](https://arxiv.org/abs/2601.09182) (AAAI 2026 AI4Research Workshop)

#### 🗓️ 2025

- [AI, peer review and the human activity of science](https://doi.org/10.1038/d41586-025-01839-w) (Nature 2025)

- [Artificial Intelligence in Peer Review](https://doi.org/10.1001/jama.2025.15827) (JAMA 2025)
    _JAMA Network editors' statement on AI in peer review._

- [AI and the Future of Academic Peer Review](https://arxiv.org/abs/2509.14189)

- [Position: Machine Learning Conferences Should Establish a "Refutations and Critiques" Track](https://arxiv.org/abs/2506.19882)

- [Position: The ML Community Must Build an AI-Augmented Peer-Review Ecosystem](https://arxiv.org/abs/2506.08134) (ICML 2026 Position Track)

- [Research quality evaluation by AI in the era of Large Language Models: Advantages, disadvantages, and systemic effects](https://arxiv.org/abs/2506.07748)

- [OpenReview Should be Protected and Leveraged as a Community Asset for Research in the Era of Large Language Models](https://arxiv.org/abs/2505.21537)

- [Position: The AI Conference Peer Review Crisis Demands Author Feedback and Reviewer Rewards](https://arxiv.org/abs/2505.04966)

- [Position: The Artificial Intelligence and Machine Learning Community Should Adopt a More Transparent and Regulated Peer Review Process](https://arxiv.org/abs/2502.00874)

#### 🗓️ 2024

- [Artificial intelligence and illusions of understanding in scientific research](https://doi.org/10.1038/s41586-024-07146-0) (Nature 2024)
    _Taxonomy of visions for AI in science, including AI as arbiter of peer review, and the epistemic risks of each._

- [ChatGPT is transforming peer review — how can we use it responsibly?](https://doi.org/10.1038/d41586-024-03588-8) (Nature 2024)

#### 🗓️ 2023

- [Fighting reviewer fatigue or amplifying bias? Considerations and recommendations for use of ChatGPT and other large language models in scholarly peer review](https://doi.org/10.1186/s41073-023-00133-5) (Research Integrity and Peer Review 2023)

- [A Critical Examination of the Ethics of AI-Mediated Peer Review](https://arxiv.org/abs/2309.12356)

---

## 📏 Benchmarks & Datasets

_Every benchmark and dataset on this page, in one index. Each paper is filed once, under the task it serves, and carries a `dataset` tag when it introduces a benchmark or dataset; the index is generated from those tags. Benchmarks use different reference standards — human reviews, editorial decisions, planted errors, or verified errors from errata and retractions — so check which one before comparing results._

### 📇 Index by Task

<!-- DATASET-INDEX:START -->
<!-- Generated by scripts/gen_dataset_index.py from the dataset tags on entries. Edit the entries, not this table. -->

_104 benchmarks and datasets from 102 papers, grouped by the section each paper is filed under. — marks one its paper does not name._

| Name | Year | Paper |
|---|---|---|
| **[📦 Peer-Review Corpora](#-peer-review-corpora)** | | |
| FIRSTPASS | 2026 | [FIRSTPASS: A Multi-Domain, Multi-Round Peer Review Dataset Grounded in Real Editorial Outcomes](https://arxiv.org/abs/2608.26129) |
| FMMD | 2026 | [FMMD: A multimodal multidisciplinary dataset of open peer reviews from F1000Research](https://arxiv.org/abs/2602.14285) |
| Paper Copilot | 2025 | [Paper Copilot: Tracking the Evolution of Peer Review in AI Conferences](https://arxiv.org/abs/2510.13201) |
| PeerQA | 2025 | [PeerQA: A Scientific Question Answering Dataset from Peer Reviews](https://arxiv.org/abs/2502.13668) |
| Gen-Review | 2025 | [Gen-Review: A Large-scale Dataset of AI-Generated (and Human-written) Peer Reviews](https://arxiv.org/abs/2510.21192) |
| Re2 | 2025 | [Re2: A Consistency-ensured Dataset for Full-stage Peer Review and Multi-turn Rebuttal Discussions](https://arxiv.org/abs/2505.07920) |
| ORB | 2023 | [The Open Review-Based (ORB) dataset: Towards Automatic Assessment of Scientific Papers and Experiment Proposals in High-Energy Physics](https://arxiv.org/abs/2312.04576) |
| NLPeer | 2022 | [NLPeer: A Unified Resource for the Computational Study of Peer Review](https://arxiv.org/abs/2211.06651) |
| MOPRD | 2022 | [MOPRD: A multidisciplinary open peer review dataset](https://arxiv.org/abs/2212.04972) |
| PeerRead | 2018 | [A Dataset of Peer Reviews (PeerRead): Collection, Insights and NLP Applications](https://arxiv.org/abs/1804.09635) |
| **[🤖 Agentic & Multi-Agent Reviewers](#-agentic--multi-agent-reviewers)** | | |
| — | 2025 | [TreeReview: A Dynamic Tree of Questions Framework for Deep and Efficient LLM-based Scientific Peer Review](https://arxiv.org/abs/2506.07642) |
| Review-CoT | 2025 | [ReviewAgents: Bridging the Gap Between Human and AI-Generated Paper Reviews](https://arxiv.org/abs/2503.08506) |
| ReviewBench | 2025 | [ReviewAgents: Bridging the Gap Between Human and AI-Generated Paper Reviews](https://arxiv.org/abs/2503.08506) |
| **[🎓 Trained Reviewer Models](#-trained-reviewer-models)** | | |
| PaperSound-23K | 2026 | [PaperCritic: Training AI Reviewers to Assess the Soundness of Papers](https://arxiv.org/abs/2611.17834) |
| ActReview-Bench | 2026 | [ActReview: Rebuttal-Guided Training Data and Rubric Rewards for Actionable Peer Review Generation](https://arxiv.org/abs/2609.09076) |
| FirstPass | 2026 | [FirstPass: Grounding AI Scientific Judgment in Multi-Round Editorial Outcomes](https://arxiv.org/abs/2606.20769) |
| RMR-75K | 2026 | [RbtAct: Rebuttal as Supervision for Actionable Review Feedback Generation](https://arxiv.org/abs/2603.09723) |
| EchoReview-16K | 2026 | [EchoReview: Learning Peer Review from the Echoes of Scientific Citations](https://arxiv.org/abs/2602.00733) |
| DeepReview-13K | 2025 | [DeepReview: Improving LLM-based Paper Review with Human-like Deep Thinking Process](https://arxiv.org/abs/2503.08569) |
| PeerRT | 2025 | [REMOR: Automated Peer Review Generation with LLM Reasoning and Multi-Objective Reinforcement Learning](https://arxiv.org/abs/2505.11718) |
| Review-5k | 2024 | [CycleResearcher: Improving Automated Research via Automated Review](https://arxiv.org/abs/2411.00816) |
| Research-14k | 2024 | [CycleResearcher: Improving Automated Research via Automated Review](https://arxiv.org/abs/2411.00816) |
| LimGen | 2024 | [LimGen: Probing the LLMs for Generating Suggestive Limitations of Research Papers](https://arxiv.org/abs/2403.15529) |
| — | 2024 | [Reviewer2: Optimizing Review Generation Through Prompt Generation](https://arxiv.org/abs/2402.10886) |
| ASAP-Review | 2021 | [Can We Automate Scientific Reviewing?](https://arxiv.org/abs/2102.00176) |
| **[📊 Empirical Evaluations of AI Reviewers](#-empirical-evaluations-of-ai-reviewers)** | | |
| ReviewBench | 2026 | [ReviewBench: An Extensible Framework for Benchmarking Human and AI Manuscript Review](https://www.biorxiv.org/content/10.64898/2026.04.17.719279v1) |
| PeerReview Bench | 2026 | [On the limits and opportunities of AI reviewers: Reviewing the reviews of Nature-family papers with 45 expert scientists](https://arxiv.org/abs/2605.20668) |
| CoCoReviewBench | 2026 | [CoCoReviewBench: A Completeness- and Correctness-Oriented Benchmark for AI Reviewers](https://arxiv.org/abs/2605.07905) |
| — | 2026 | [Beyond Imitation: A Framework and Benchmark for LLM-Assisted Peer Review](https://arxiv.org/abs/2610.11087) |
| — | 2026 | [Beyond Final Decisions: A Process-Centric Benchmark for Transparent AI-Assisted Peer Review](https://arxiv.org/abs/2609.05947) |
| — | 2026 | [Benchmarking Agentic Review Systems](https://arxiv.org/abs/2606.19749) |
| PRAIB | 2026 | [PRAIB: Peer Review AI Benchmark of Behaviour of LLM-Assisted Reviewing](https://arxiv.org/abs/2605.29815) |
| PRISM | 2026 | [PRISM: A Multi-Dimensional Benchmark for Evaluating LLM Peer Reviewers](https://arxiv.org/abs/2605.26730) |
| — | 2026 | [LLM-as-a-Reviewer: Benchmarking Their Ability, Divergence, and Prompt Injection Resistance as Paper Reviewers](https://arxiv.org/abs/2605.25415) |
| — | 2026 | [Beyond Rating: A Comprehensive Evaluation and Benchmark for AI Reviews](https://arxiv.org/abs/2604.19502) |
| — | 2026 | [AI-Assisted Peer Review at Scale: The AAAI-26 AI Review Pilot](https://arxiv.org/abs/2604.13940) |
| — | 2025 | [Unveiling the Merits and Defects of LLMs in Automatic Review Generation for Scientific Papers](https://arxiv.org/abs/2509.19326) |
| — | 2025 | [Pre-review to Peer review: Pitfalls of Automating Reviews using Large Language Models](https://arxiv.org/abs/2512.22145) |
| — | 2025 | [Automatic Reviewers Fail to Detect Faulty Reasoning in Research Papers: A New Counterfactual Evaluation Framework](https://arxiv.org/abs/2508.21422) |
| MMReview | 2025 | [MMReview: A Multidisciplinary and Multimodal Benchmark for LLM-Based Peer Review Automation](https://arxiv.org/abs/2508.14146) |
| CLAIMCHECK | 2025 | [CLAIMCHECK: How Grounded are LLM Critiques of Scientific Papers?](https://arxiv.org/abs/2503.21717) |
| RR-MCQ | 2024 | [Is LLM a Reliable Reviewer? A Comprehensive Evaluation of LLM on Automatic Paper Reviewing Tasks](https://aclanthology.org/2024.lrec-main.816/) |
| ReviewCritique | 2024 | [LLMs Assist NLP Researchers: Critique Paper (Meta-)Reviewing](https://arxiv.org/abs/2406.16253) |
| **[💡 Research Judgment & Decision Prediction](#-research-judgment--decision-prediction)** | | |
| TASTE | 2026 | [TASTE: Can AI Models Judge AI Safety Research Proposals?](https://alignment.anthropic.com/2026/taste/) |
| SciTaste-Bench | 2026 | [The Scientific Research Taste Benchmark (SciTaste-Bench): A Multi-Disciplinary Benchmark for Assessing Large Language Models' Judgment of Research Taste in Scientific Papers](https://arxiv.org/abs/2610.28653) |
| NovGauge | 2026 | [NovGauge: A Fine-Grained Benchmark for Diagnosing LLMs' Capability in Paper Novelty Assessment](https://arxiv.org/abs/2609.11234) |
| SoundnessBench | 2026 | [SoundnessBench: Can Your AI Scientist Really Tell Good Research Ideas from Bad Ones?](https://arxiv.org/abs/2605.30329) |
| — | 2026 | [An Axiomatic Benchmark for Evaluation of Scientific Novelty Metrics](https://arxiv.org/abs/2604.15145) |
| NovBench | 2026 | [NovBench: Evaluating Large Language Models on Academic Paper Novelty Assessment](https://arxiv.org/abs/2604.11543) |
| Novelty Reviewer | 2026 | [Novelty Reviewer: A Large-Scale Dataset and Model for Reviewer-Aligned Novelty Assessment](https://arxiv.org/abs/2602.06054) |
| ScholarIdeas | 2025 | [ScholarEval: Research Idea Evaluation Grounded in Literature](https://arxiv.org/abs/2510.16234) |
| **[🚦 Desk Screening & Triage](#-desk-screening--triage)** | | |
| PREREVIEWBENCH | 2026 | [PREREVIEWBENCH: Benchmarking LLMs for Editorial Desk Screening in Scholarly Publishing](https://aclanthology.org/2026.emnlp-main.1869/) |
| **[🧩 Reviewer Assignment](#-reviewer-assignment)** | | |
| OmniReview | 2026 | [OmniReview: A Large-scale Benchmark and LLM-enhanced Framework for Realistic Reviewer Recommendation](https://arxiv.org/abs/2602.08896) |
| LR-bench | 2026 | [RATE: Reviewer Profiling and Annotation-free Training for Expertise Ranking in Peer Review Systems](https://arxiv.org/abs/2601.19637) |
| exHarmony | 2025 | [exHarmony: Authorship and Citations for Benchmarking the Reviewer Assignment Problem](https://arxiv.org/abs/2502.07683) |
| FRONTIER-RevRec | 2025 | [FRONTIER-RevRec: A Large-scale Dataset for Reviewer Recommendation](https://arxiv.org/abs/2510.16597) |
| — | 2023 | [A Gold Standard Dataset for the Reviewer Assignment Problem](https://arxiv.org/abs/2303.16750) |
| **[✅ Review Quality Assessment](#-review-quality-assessment)** | | |
| ReviewFact | 2026 | [PremiseCheck: Efficient Fact-Checking of Human and AI Peer Reviews](https://arxiv.org/abs/2610.21046) |
| — | 2026 | [Peerify: Benchmarking Peer-Review Claim Verification](https://arxiv.org/abs/2609.25046) |
| HalluPeer | 2026 | [HalluPeer: A Taxonomy-driven Benchmark for Detecting Hallucinations in Scientific Peer Reviews](https://arxiv.org/abs/2609.03580) |
| — | 2026 | [TADDLE: A Tool-Augmented Agent for Detecting Deficient LLM-Generated Peer Reviews](https://arxiv.org/abs/2605.26911) |
| Kahneman4Review | 2026 | [Articulate Intuition or Genuine Analysis? Benchmarking Epistemic Reliability in LLM-as-a-Judge Peer Reviews](https://arxiv.org/abs/2607.10511) |
| LazyReviewPlus | 2026 | [Reviewing the Reviewer: LLM-Assisted Reviewer Feedback Generation for Guideline Compliance](https://arxiv.org/abs/2602.10118) |
| RottenReviews | 2025 | [RottenReviews: Benchmarking Review Quality with Human and LLM-Based Judgments](https://doi.org/10.1145/3746252.3761506) |
| RevUtil | 2025 | [The Good, the Bad and the Constructive: Automatically Measuring Peer Review's Utility for Authors](https://arxiv.org/abs/2509.04484) |
| LazyReview | 2025 | [LazyReview A Dataset for Uncovering Lazy Thinking in NLP Peer Reviews](https://arxiv.org/abs/2504.11042) |
| ReviewScore | 2025 | [ReviewScore: Misinformed Peer Review Detection with Large Language Models](https://arxiv.org/abs/2509.21679) |
| — | 2025 | [Identifying Aspects in Peer Reviews](https://arxiv.org/abs/2504.06910) |
| — | 2025 | [Benchmark on Peer Review Toxic Detection: A Challenging Task with a New Dataset](https://arxiv.org/abs/2502.01676) |
| SubstanReview | 2023 | [Automatic Analysis of Substantiation in Scientific Peer Reviews](https://arxiv.org/abs/2311.11967) |
| — | 2020 | [Argument Mining Driven Analysis of Peer-Reviews](https://arxiv.org/abs/2012.07743) |
| **[🔁 Rebuttal, Revision & Discussion](#-rebuttal-revision--discussion)** | | |
| Re3Align | 2026 | [Author-in-the-Loop Response Generation and Evaluation: Integrating Author Expertise and Intent in Responses to Peer Review](https://arxiv.org/abs/2602.11173) |
| ReviewMT | 2024 | [Peer Review as A Multi-Turn and Long-Context Dialogue with Role-Based Interactions](https://arxiv.org/abs/2406.05688) |
| ARIES | 2023 | [ARIES: A Corpus of Scientific Paper Edits Made in Response to Peer Reviews](https://arxiv.org/abs/2306.12587) |
| — | 2023 | [Exploring Jiu-Jitsu Argumentation for Writing Peer Review Rebuttals](https://arxiv.org/abs/2311.03998) |
| DISAPERE | 2021 | [DISAPERE: A Dataset for Discourse Structure in Peer Review Discussions](https://arxiv.org/abs/2110.08520) |
| — | 2020 | [APE: Argument Pair Extraction from Peer Review and Rebuttal via Multi-task Learning](https://aclanthology.org/2020.emnlp-main.569/) |
| — | 2019 | [Does My Rebuttal Matter? Insights from a Major NLP Conference](https://arxiv.org/abs/1903.11367) |
| **[🧮 Meta-Review & Decision Support](#-meta-review--decision-support)** | | |
| Metag | 2026 | [Metag: A dataset to build agentic meta-reviewing capabilities](https://arxiv.org/abs/2608.20488) |
| RevCI | 2026 | [When Reviews Disagree: Fine-Grained Contradiction Analysis in Scientific Peer Reviews](https://arxiv.org/abs/2605.10171) |
| ContraSciView | 2023 | [When Reviewers Lock Horn: Finding Disagreement in Scientific Peer Reviews](https://arxiv.org/abs/2310.18685) |
| ORSUM | 2023 | [Scientific Opinion Summarization: Paper Meta-review Generation Dataset, Methods, and Evaluation](https://arxiv.org/abs/2305.14647) |
| PeerSum | 2022 | [PeerSum: A Peer Review Dataset for Abstractive Multi-document Summarization](https://arxiv.org/abs/2203.01769) |
| MReD | 2021 | [MReD: A Meta-Review Dataset for Structure-Controllable Text Generation](https://arxiv.org/abs/2110.07474) |
| **[🔍 Papers - Manuscript Verification](#-papers---manuscript-verification)** | | |
| OptPaper-20 | 2026 | [Paper2Lean: Agentic Autoformalization of Mathematical Research Papers at Scale](https://arxiv.org/abs/2611.26272) |
| — | 2026 | [Auditing AI peer reviewers: a benchmark on real scientific papers](https://arxiv.org/abs/2611.17052) |
| PaperAudit-Bench | 2026 | [PaperAudit-Bench: Benchmarking Error Detection in Research Papers for Critical Automated Peer Review](https://arxiv.org/abs/2601.19916) |
| SPIRIT-CONSORT-ELM | 2026 | [SPIRIT-CONSORT-ELM: element-level annotated dataset and large language model approach for assessing randomized controlled trial reporting](https://doi.org/10.1038/s41746-026-03318-6) |
| — | 2026 | [How Well Does AI Peer Review Work? A Benchmark Built from 100 Planted Errors](https://arxiv.org/abs/2611.12820) |
| REPRO-Bench | 2025 | [REPRO-Bench: Can Agentic AI Systems Assess the Reproducibility of Social Science Research?](https://arxiv.org/abs/2507.18901) |
| — | 2025 | [Predicting retracted research: a dataset and machine learning approaches](https://doi.org/10.1186/s41073-025-00168-w) |
| FLAWS | 2025 | [FLAWS: A Benchmark for Error Identification and Localization in Scientific Papers](https://arxiv.org/abs/2511.21843) |
| PRISMM-Bench | 2025 | [PRISMM-Bench: A Benchmark of Peer-Review Grounded Multimodal Inconsistencies](https://arxiv.org/abs/2510.16505) |
| LimitGen | 2025 | [Can LLMs Identify Critical Limitations within Scientific Research? A Systematic Evaluation on AI Research Papers](https://arxiv.org/abs/2507.02694) |
| SPOT | 2025 | [When AI Co-Scientists Fail: SPOT-a Benchmark for Automated Verification of Scientific Research](https://arxiv.org/abs/2505.11855) |
| CORE-Bench | 2024 | [CORE-Bench: Fostering the Credibility of Published Research Through a Computational Reproducibility Agent Benchmark](https://arxiv.org/abs/2409.11363) |
| **[💉 Manipulation & Prompt Injection](#-manipulation--prompt-injection)** | | |
| RobustReview | 2026 | [A Missing Piece for Trustworthy AI Reviewers: From Benchmarking Rhetorical Robustness to SciCore Review](https://arxiv.org/abs/2609.39027) |
| — | 2026 | [No Hidden Prompts Needed! You Can Game AI Peer Review with Presentation-Only Revisions](https://arxiv.org/abs/2606.13044) |
| PaperGuard | 2026 | [Does AI Reviewer See the Full Picture? Attacking and Defending Multimodal Peer Review](https://arxiv.org/abs/2606.12716) |
| — | 2025 | [When Reject Turns into Accept: Quantifying the Vulnerability of LLM-Based Scientific Reviewers to Indirect Prompt Injection](https://arxiv.org/abs/2512.10449) |
| **[👀 Prevalence & Detection of AI-Written Reviews](#-prevalence--detection-of-ai-written-reviews)** | | |
| PeerPrism | 2026 | [PeerPrism: Peer Evaluation Expertise vs Review-writing AI](https://arxiv.org/abs/2604.14513) |
| CoCoNUTS | 2025 | [CoCoNUTS: Concentrating on Content while Neglecting Uninformative Textual Styles for AI-Generated Peer Review Detection](https://arxiv.org/abs/2509.04460) |
| — | 2025 | [Is Your Paper Being Reviewed by an LLM? Benchmarking AI Text Detection in Peer Review](https://arxiv.org/abs/2502.19614) |
| ScholarLens | 2025 | [Large Language Models Penetration in Scholarly Writing and Peer Review](https://arxiv.org/abs/2502.11193) |

<!-- DATASET-INDEX:END -->

### 📦 Peer-Review Corpora

_General-purpose collections of papers, reviews and decisions that serve no single task._

#### 🗓️ 2026

- [FIRSTPASS: A Multi-Domain, Multi-Round Peer Review Dataset Grounded in Real Editorial Outcomes](https://arxiv.org/abs/2608.26129) (ICML 2026 AI for Science Workshop)
    `dataset: FIRSTPASS`

- [FMMD: A multimodal multidisciplinary dataset of open peer reviews from F1000Research](https://arxiv.org/abs/2602.14285)
    `dataset: FMMD`

#### 🗓️ 2025

- **[Paper Copilot: Tracking the Evolution of Peer Review in AI Conferences](https://arxiv.org/abs/2510.13201)**
    `dataset: Paper Copilot`
    [[code](https://github.com/papercopilot/paperlists)]

- **[PeerQA: A Scientific Question Answering Dataset from Peer Reviews](https://arxiv.org/abs/2502.13668)** (NAACL 2025)
    `dataset: PeerQA`
    [[code](https://github.com/UKPLab/PeerQA)]

- [Gen-Review: A Large-scale Dataset of AI-Generated (and Human-written) Peer Reviews](https://arxiv.org/abs/2510.21192)
    `dataset: Gen-Review`

- [Re2: A Consistency-ensured Dataset for Full-stage Peer Review and Multi-turn Rebuttal Discussions](https://arxiv.org/abs/2505.07920)
    `dataset: Re2`

#### 🗓️ 2023

- [The Open Review-Based (ORB) dataset: Towards Automatic Assessment of Scientific Papers and Experiment Proposals in High-Energy Physics](https://arxiv.org/abs/2312.04576)
    `dataset: ORB`

#### 🗓️ 2022

- **[NLPeer: A Unified Resource for the Computational Study of Peer Review](https://arxiv.org/abs/2211.06651)** (ACL 2023)
    `dataset: NLPeer`
    [[code](https://github.com/UKPLab/nlpeer)]

- [MOPRD: A multidisciplinary open peer review dataset](https://arxiv.org/abs/2212.04972) (Neural Computing and Applications 2023)
    `dataset: MOPRD`

#### 🗓️ 2018

- **[A Dataset of Peer Reviews (PeerRead): Collection, Insights and NLP Applications](https://arxiv.org/abs/1804.09635)** (NAACL 2018)
    `dataset: PeerRead`
    [[code](https://github.com/allenai/PeerRead)]

---

## 📝 Papers - Review Generation

_Methods that draft referee reports or review comments for a manuscript._

### 🤖 Agentic & Multi-Agent Reviewers

#### 🗓️ 2026

- **[PeerCheck: Enhancing LLM-Generated Academic Reviews Towards Human-Level Quality](https://arxiv.org/abs/2606.20897)**
    [[code](https://github.com/TrustAIRLab/PeerCheck)]

- **[PaperJury: Due-Process Review for Bounded LaTeX Revision](https://arxiv.org/abs/2606.16322)**
    (The PaperJury Paper)
    [[code](https://github.com/Spark-To-Paper-Skills/paperjury)]

- **[DeepReviewer 2.0: A Traceable Agentic System for Auditable Scientific Peer Review](https://arxiv.org/abs/2604.09590)**
    (The DeepReviewer 2.0 Paper)
    [[code](https://github.com/ResearAI/DeepReviewer-v2)]

- **[FactReview: Evidence-Grounded Peer Review with Execution-Based Claim Verification](https://arxiv.org/abs/2604.04074)**
    [[code](https://github.com/DEFENSE-SEU/FactReview)]

- **[Modeling LLM Agent Reviewer Dynamics in Elo-Ranked Review System](https://arxiv.org/abs/2601.08829)**
    [[code](https://github.com/hsiangwei0903/EloReview)]

- [Discuss More, Comment Less: Boosting Automated Research via Multi-Perspective Collaborative Review](https://arxiv.org/abs/2610.24050)

- [RubricReviewer: From Direct Critique to Rubric-Driven Review via Agentic Evidence Synthesis and Human-Aligned Generation](https://arxiv.org/abs/2608.00005) (EMNLP 2026)

- [Towards Automating Scientific Review with Google's Paper Assistant Tool](https://arxiv.org/abs/2606.28277)
    _Describes the agentic system piloted for pre-submission author feedback at STOC, ICML and NeurIPS 2026._

- [ProReviewer: Evidence-Driven Investigation for Scientific Peer Review](https://arxiv.org/abs/2606.13349)

- [E3: Issue-Level Backtesting for Automated Research Critique](https://arxiv.org/abs/2605.27072)

- [ScholarPeer: A Context-Aware Multi-Agent Framework for Automated Peer Review](https://arxiv.org/abs/2601.22638)
    (The ScholarPeer Paper)
    _Search-enabled multi-agent review framework from Google researchers._

- [Multi-Agent LLMs for Generating Research Limitations](https://arxiv.org/abs/2601.11578)

#### 🗓️ 2025

- **[TreeReview: A Dynamic Tree of Questions Framework for Deep and Efficient LLM-based Scientific Peer Review](https://arxiv.org/abs/2506.07642)** (EMNLP 2025)
    `dataset`
    [[code](https://github.com/YuanChang98/tree-review)]

- [AstroReview: An LLM-driven Multi-Agent Framework for Telescope Proposal Peer Review and Refinement](https://arxiv.org/abs/2512.24754)

- [Multimodal Peer Review Simulation with Actionable To-Do Recommendations for Community-Aware Manuscript Revisions](https://arxiv.org/abs/2511.10902) (TheWebConf 2026 Demo)

- [Automatic Paper Reviewing with Heterogeneous Graph Reasoning over LLM-Simulated Reviewer-Author Debates](https://arxiv.org/abs/2511.08317) (AAAI 2026)

- [ReviewerToo: Should AI Join The Program Committee? A Look At The Future of Peer Review](https://arxiv.org/abs/2510.08867)

- [Zero-shot reasoning for simulating scholarly peer-review](https://arxiv.org/abs/2510.02027)
    [[data](https://github.com/khalid-saqr/xPeerd_Evaluation)]
    _Vendor evaluation of the xPeer engine behind xPeerd, including a comparison with human reports on F1000Research manuscripts._

- [AI-Driven Scholarly Peer Review via Persistent Workflow Prompting, Meta-Prompting, and Meta-Reasoning](https://arxiv.org/abs/2505.03332)

- [ReviewAgents: Bridging the Gap Between Human and AI-Generated Paper Reviews](https://arxiv.org/abs/2503.08506)
    `dataset: Review-CoT` `dataset: ReviewBench`
    _Introduces the Review-CoT training set: 142k reviews and meta-reviews of 37,403 papers, restructured by LLMs into summarization, analysis and conclusion stages._

#### 🗓️ 2024

- **[The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292)**
    [[code](https://github.com/SakanaAI/AI-Scientist)]
    _End-to-end AI-scientist system whose automated reviewer component became a common baseline for LLM reviewing._

- **[AgentReview: Exploring Peer Review Dynamics with LLM Agents](https://arxiv.org/abs/2406.12708)** (EMNLP 2024)
    [[code](https://github.com/Ahren09/AgentReview)]
    _LLM-agent simulation of the peer-review process, used to study reviewer, author and area-chair dynamics._

- **[MARG: Multi-Agent Review Generation for Scientific Papers](https://arxiv.org/abs/2401.04259)**
    [[code](https://github.com/allenai/marg-reviewer)]

- [Generative Adversarial Reviews: When LLMs Become the Critic](https://arxiv.org/abs/2412.10415)

- [AI-Driven Review Systems: Evaluating LLMs in Scalable and Bias-Aware Academic Reviews](https://arxiv.org/abs/2408.10365)

- [Automated Focused Feedback Generation for Scientific Writing Assistance](https://arxiv.org/abs/2405.20477) (Findings of ACL 2024)
    (The SWIF2T Paper)

### 🎓 Trained Reviewer Models

#### 🗓️ 2026

- [PaperCritic: Training AI Reviewers to Assess the Soundness of Papers](https://arxiv.org/abs/2611.17834)
    `dataset: PaperSound-23K`

- [ActReview: Rebuttal-Guided Training Data and Rubric Rewards for Actionable Peer Review Generation](https://arxiv.org/abs/2609.09076)
    `dataset: ActReview-Bench`

- [InternReviewer & InternAdvocate: Objective Reward and Evaluation for Agentic Reinforcement Learning in Peer Review and Rebuttal](https://arxiv.org/abs/2608.28612)

- [FirstPass: Grounding AI Scientific Judgment in Multi-Round Editorial Outcomes](https://arxiv.org/abs/2606.20769) (ICML 2026 AI for Science Workshop)
    `dataset: FirstPass`

- [EGTR-Review: Efficient Evidence-Grounded Scientific Peer Review Generation via Multi-Agent Teacher Distillation](https://arxiv.org/abs/2606.06025)

- [REM-CTX: Automated Peer Review via Reinforcement Learning with Auxiliary Context](https://arxiv.org/abs/2604.00248)

- [RbtAct: Rebuttal as Supervision for Actionable Review Feedback Generation](https://arxiv.org/abs/2603.09723)
    `dataset: RMR-75K`

- [EchoReview: Learning Peer Review from the Echoes of Scientific Citations](https://arxiv.org/abs/2602.00733)
    `dataset: EchoReview-16K`

#### 🗓️ 2025

- **[DeepReview: Improving LLM-based Paper Review with Human-like Deep Thinking Process](https://arxiv.org/abs/2503.08569)** (ACL 2025)
    (The DeepReviewer Paper)
    `dataset: DeepReview-13K`
    [[code](https://github.com/zhu-minjun/Researcher)]
    [[published](https://aclanthology.org/2025.acl-long.1420/)]
    _Trains on DeepReview-13K, a synthetic dataset of 13,378 ICLR 2024–2025 samples with LLM-generated reasoning chains and automated quality control._

- [ReviewRL: Towards Automated Scientific Review with RL](https://arxiv.org/abs/2508.10308)

- [REMOR: Automated Peer Review Generation with LLM Reasoning and Multi-Objective Reinforcement Learning](https://arxiv.org/abs/2505.11718)
    `dataset: PeerRT`

#### 🗓️ 2024

- **[OpenReviewer: A Specialized Large Language Model for Generating Critical Scientific Paper Reviews](https://arxiv.org/abs/2412.11948)** (NAACL 2025 Demo)
    [[code](https://github.com/maxidl/openreviewer)]

- **[CycleResearcher: Improving Automated Research via Automated Review](https://arxiv.org/abs/2411.00816)** (ICLR 2025)
    `dataset: Review-5k` `dataset: Research-14k`
    [[code](https://github.com/zhu-minjun/Researcher)]

- **[Automated Peer Reviewing in Paper SEA: Standardization, Evaluation, and Analysis](https://arxiv.org/abs/2407.12857)** (Findings of EMNLP 2024)
    [[code](https://github.com/ecnu-sea/SEA)]

- **[LimGen: Probing the LLMs for Generating Suggestive Limitations of Research Papers](https://arxiv.org/abs/2403.15529)**
    `dataset: LimGen`
    [[code](https://github.com/arbmf/LimGen)]

- **[Reviewer2: Optimizing Review Generation Through Prompt Generation](https://arxiv.org/abs/2402.10886)**
    `dataset`
    [[code](https://github.com/ZhaolinGao/Reviewer2)]

#### 🗓️ 2021

- **[Can We Automate Scientific Reviewing?](https://arxiv.org/abs/2102.00176)** (JAIR 2022)
    (The ReviewAdvisor Paper)
    `dataset: ASAP-Review`
    [[code](https://github.com/neulab/ReviewAdvisor)]
    [[published](https://doi.org/10.1613/jair.1.12862)]

#### 🗓️ 2020

- **[ReviewRobot: Explainable Paper Review Generation based on Knowledge Synthesis](https://arxiv.org/abs/2010.06119)**
    [[code](https://github.com/EagleW/ReviewRobot)]

---

## 🔬 Papers - Evaluation & Human-AI Collaboration

_How good AI reviews are, how people use them, and whether models can judge research quality. Results rarely transfer across study designs: an offline benchmark, a blinded expert comparison and a randomized field study answer different questions._

### 📊 Empirical Evaluations of AI Reviewers

#### 🗓️ 2026

- **[ReviewBench: An Extensible Framework for Benchmarking Human and AI Manuscript Review](https://www.biorxiv.org/content/10.64898/2026.04.17.719279v1)** (bioRxiv)
    `dataset: ReviewBench`
    [[code](https://github.com/researchbites/reviewbench)]
    _Vendor evaluation by the Reviewer3 team: open framework comparing 145,021 human and AI review comments from ICLR 2025, Nature Human Behaviour and eLife._

- **[Can AI Review Improve Paper Drafting? An Empirical Study on 20 Computer Architecture Submissions](https://arxiv.org/abs/2606.01013)**
    [[code](https://github.com/UnaryLab/ai-paper-review)]

- **[On the limits and opportunities of AI reviewers: Reviewing the reviews of Nature-family papers with 45 expert scientists](https://arxiv.org/abs/2605.20668)**
    `dataset: PeerReview Bench`
    [[code](https://github.com/prometheus-eval/cmu-paper-reviewer)]
    [[data](https://huggingface.co/datasets/prometheus-eval/peerreview-bench)]
    _Blinded expert comparison: 45 domain scientists spent 469 hours rating 2,960 individual criticisms from AI and human reviews of 82 Nature-family papers._

- **[CoCoReviewBench: A Completeness- and Correctness-Oriented Benchmark for AI Reviewers](https://arxiv.org/abs/2605.07905)** (ICML 2026)
    `dataset: CoCoReviewBench`
    [[code](https://github.com/hexuandeng/CoCoReviewBench)]

- [AI Article Reviews Dominate Human Peer Reviews at Their Best: Evidence and Policy Choices](https://gking.harvard.edu/peerless/) (working paper)
    _Working paper, not yet peer reviewed. Offline paired comparison: journal editors preferred the AI review in 26 of 30 decided pairs and an AI judge in 132 of 132. Measures preference between review texts, not editorial decision quality._

- [AI as a peer reviewer: a blinded comparative study of LLM-generated and human reviews in a cardiology journal](https://doi.org/10.1093/ehjimp/qyag097) (European Heart Journal - Imaging Methods and Practice 2026)
    _Blinded expert comparison on 40 manuscripts: concordance with the editorial decision was 67.5% for AI reviews and 71.9% for human consensus (P = 0.74)._

- [All Accept, No Reject: Evaluating LLMs as "Peer" Reviewers](https://doi.org/10.1145/3772318.3791300) (CHI 2026)
    _Most of six OpenAI models approved over 98% of papers against a human benchmark of about 67%._

- [Artificial Intelligence Cannot Replace Peer Reviewers but May Help Editors Triage: A Comparative Analysis of a Large Language Model and Human Reviewer Recommendations at the American Journal of Sports Medicine](https://doi.org/10.1177/03635465261463006) (American Journal of Sports Medicine 2026)
    _On 54 submissions, a locally deployed LLM showed only slight, nonsignificant agreement with final decisions._

- [Current capabilities of large language models as peer reviewers for manuscripts submitted to ophthalmology-related journals](https://doi.org/10.1097/md.0000000000048147) (Medicine 2026)
    _Across 300 manuscripts, human reviewers rejected 73.3%, against 2% for both LLMs tested._

- [Evaluating AI Reviewers' Ability to Assess Soundness for Deployment in the TMLR Journal](https://www.cs.cmu.edu/~nihars/preprints/TMLR_AI_reviewer_evals.pdf) (preprint)
    _Pre-deployment evaluation of four AI reviewers, used to select the system for TMLR's AI soundness review._

- [Evaluation of Large Language Models for Peer Review in Transplantation Research: Algorithm Validation Study](https://doi.org/10.2196/84322) (JMIR AI 2026)

- [Large language models for peer review in biotechnology](https://doi.org/10.1016/j.nbt.2026.03.007) (New Biotechnology 2026)
    _On 763 preprints and 12 grant proposals, three LLMs gave structured but more lenient reviews than humans._

- [Peer review in the age of artificial intelligence: a comparative study of human and AI-generated review reports](https://doi.org/10.1093/postmj/qgag005) (Postgraduate Medical Journal 2026)
    _Across 398 reports on 119 BMJ Open articles, human reviews were more detailed and thematically diverse._

- [Can AI Reviewers See Your Efforts to Improve Your Paper? A Large-Scale Study of Paper Revision Trajectories](https://arxiv.org/abs/2611.02244)

- [Major Revision, Minor Accountability: LLMs as Reviewers of Published Articles in Top-Tier Journals](https://arxiv.org/abs/2610.31414)

- [Beyond Imitation: A Framework and Benchmark for LLM-Assisted Peer Review](https://arxiv.org/abs/2610.11087)
    `dataset`

- [Beyond Final Decisions: A Process-Centric Benchmark for Transparent AI-Assisted Peer Review](https://arxiv.org/abs/2609.05947)
    `dataset`

- [More Than Mimicking Reviewers: Evaluating LLMs for Pre-Submission Peer Review](https://arxiv.org/abs/2609.05788)

- [Beyond Human-Likeness: Mapping the Scientific Critique Profiles of LLMs and Human Reviewers](https://arxiv.org/abs/2609.01895)

- [Evaluating the Impact of Reviewer Guideline Design on LLM-Based Automated Peer Review](https://arxiv.org/abs/2607.22553) (Findings of ACL 2026)

- [Does Multi-Agent Debate Improve AI Feedback on Research Papers?](https://arxiv.org/abs/2607.14713)
    _Pre-registered, identity-masked experiment in which authors of 44 economics meta-analyses ranked a single-pass report against two multi-agent debate tools._

- [Benchmarking Agentic Review Systems](https://arxiv.org/abs/2606.19749)
    `dataset`
    _Developer-led offline benchmark (by the OpenAIReview team) comparing OpenAIReview, coarse and a zero-shot baseline across six models, with Reviewer3 as a fixed system; measures ranking against proxy outcomes and recall on planted errors._

- [PRAIB: Peer Review AI Benchmark of Behaviour of LLM-Assisted Reviewing](https://arxiv.org/abs/2605.29815)
    `dataset: PRAIB`

- [PRISM: A Multi-Dimensional Benchmark for Evaluating LLM Peer Reviewers](https://arxiv.org/abs/2605.26730)
    `dataset: PRISM`
    _Scores reviews on depth, novelty assessment, flaw identification and constructiveness using argument mining and retrieval-augmented verification._

- [LLM-as-a-Reviewer: Benchmarking Their Ability, Divergence, and Prompt Injection Resistance as Paper Reviewers](https://arxiv.org/abs/2605.25415)
    `dataset`

- [Jagged AI in Scientific Peer Review: Evidence from POMP Data Analysis](https://arxiv.org/abs/2605.07855)

- [Beyond Rating: A Comprehensive Evaluation and Benchmark for AI Reviews](https://arxiv.org/abs/2604.19502)
    `dataset`

- [AI-Assisted Peer Review at Scale: The AAAI-26 AI Review Pilot](https://arxiv.org/abs/2604.13940)
    `dataset`
    _Field deployment, organiser-reported: each of 22,977 AAAI-26 main-track submissions that entered full review received one labelled AI review alongside human reviews._

#### 🗓️ 2025

- **[Unveiling the Merits and Defects of LLMs in Automatic Review Generation for Scientific Papers](https://arxiv.org/abs/2509.19326)**
    `dataset`
    [[code](https://github.com/RichardLRC/Peer-Review)]

- [How Artificial Intelligence Differs From Humans in Peer Review](https://doi.org/10.1016/j.joms.2025.03.015) (Journal of Oral and Maxillofacial Surgery 2025)
    _On 22 manuscripts, humans rejected 68.2% and AI models 0-9.1%._

- [Quality and Comprehensiveness of Peer Reviews of Journal Submissions Produced by Large Language Models vs Humans](https://peerreviewcongress.org/abstract/quality-and-comprehensiveness-of-peer-reviews-of-journal-submissions-produced-by-large-language-models-vs-humans/) (Peer Review Congress 2025 abstract)
    _Preliminary BMJ data on 35 reviews of 5 submissions._

- [Pre-review to Peer review: Pitfalls of Automating Reviews using Large Language Models](https://arxiv.org/abs/2512.22145)
    `dataset`

- [Exploring the use of AI authors and reviewers at Agents4Science](https://arxiv.org/abs/2511.15534)
    _Organisers' report on a venue that required AI agents as first authors and first-round reviewers._

- [Automatic Reviewers Fail to Detect Faulty Reasoning in Research Papers: A New Counterfactual Evaluation Framework](https://arxiv.org/abs/2508.21422) (TACL 2026)
    `dataset`

- [MMReview: A Multidisciplinary and Multimodal Benchmark for LLM-Based Peer Review Automation](https://arxiv.org/abs/2508.14146)
    `dataset: MMReview`

- [Can Large Language Models Be Trusted Paper Reviewers? A Feasibility Study](https://arxiv.org/abs/2506.17311)

- [CLAIMCHECK: How Grounded are LLM Critiques of Scientific Papers?](https://arxiv.org/abs/2503.21717) (Findings of EMNLP 2025)
    `dataset: CLAIMCHECK`
    [[data](https://github.com/JHU-CLSP/CLAIMCHECK)]
    [[published](https://aclanthology.org/2025.findings-emnlp.1185/)]
    _Expert-annotated weaknesses from reviews of NeurIPS 2023–2024 submissions, linked to the paper claims they dispute and labelled for validity, objectivity and type._

- [Mind the Blind Spots: A Focus-Level Evaluation Framework for LLM Reviews](https://arxiv.org/abs/2502.17086)

- [ReviewEval: An Evaluation Framework for AI-Generated Reviews](https://arxiv.org/abs/2502.11736)

#### 🗓️ 2024

- [Human-in-the-Loop AI Reviewing: Feasibility, Opportunities, and Risks](https://doi.org/10.17705/1jais.00867) (Journal of the Association for Information Systems 2024)

- [Is LLM a Reliable Reviewer? A Comprehensive Evaluation of LLM on Automatic Paper Reviewing Tasks](https://aclanthology.org/2024.lrec-main.816/) (LREC-COLING 2024)
    `dataset: RR-MCQ`

- [LLMs Assist NLP Researchers: Critique Paper (Meta-)Reviewing](https://arxiv.org/abs/2406.16253) (EMNLP 2024)
    `dataset: ReviewCritique`
    [[data](https://github.com/jiangshdd/ReviewCritique)]
    [[published](https://doi.org/10.18653/v1/2024.emnlp-main.292)]
    _Sentence-level deficiency labels with expert explanations: 11,376 segments from 380 human reviews of 100 NLP papers, plus 1,611 segments from 60 LLM-generated reviews._

#### 🗓️ 2023

- **[Can large language models provide useful feedback on research papers? A large-scale empirical analysis](https://arxiv.org/abs/2310.01783)** (NEJM AI 2024)
    [[code](https://github.com/Weixin-Liang/LLM-scientific-feedback)]
    [[published](https://doi.org/10.1056/aioa2400196)]
    _Measures overlap of feedback points and researcher-reported usefulness: GPT-4 comments overlapped with human reviewers' (30.85% on Nature-family papers, 39.23% on ICLR) about as much as two reviewers overlap._

- [Unveiling the Sentinels: Assessing AI Performance in Cybersecurity Peer Review](https://arxiv.org/abs/2309.05457)

- [GPT4 is Slightly Helpful for Peer-Review Assistance: A Pilot Study](https://arxiv.org/abs/2307.05492)

- [ReviewerGPT? An Exploratory Study on Using Large Language Models for Paper Reviewing](https://arxiv.org/abs/2306.00622)

### 🤝 Human-AI Collaboration & Attitudes

#### 🗓️ 2026

- [AI in the gatekeeper's chair: elite researchers' perceptions of AI-assisted feedback in journal peer review](https://doi.org/10.1080/02602938.2026.2691499) (Assessment & Evaluation in Higher Education 2026)

- [Attitudes and perceptions toward the use of artificial intelligence chatbots for peer review in medical journals: a large-scale, international cross-sectional survey](https://doi.org/10.1186/s41073-026-00256-5) (Research Integrity and Peer Review 2026)
    _Of 1,077 medical-journal reviewers, 86.2% knew AI chatbots but 70.3% did not use them for review; 80.3% feared algorithmic bias._

- [From AI Reviewers to Evidence Assistants: Quantifying the Human-AI Responsibility Boundary in Peer Review](https://aclanthology.org/2026.emnlp-main.1296/) (EMNLP 2026)

- [If You Really Want to Know How AI Is Changing Peer Review Talk to Early Career Researchers](https://doi.org/10.1002/leap.2082) (Learned Publishing 2026)

- [Learning Checklists to Reduce Lottery Effects in Scientific Peer Review](https://arxiv.org/abs/2610.28666)

- [Use and Effects of LLMs in Peer Review: A Randomized Experiment and Survey at ICML 2026](https://arxiv.org/abs/2609.19420)
    _Randomized field study of reviewer-policy assignment in an eligible subset: near-zero estimated effects on scores and decisions; in the post-survey, 22.5% of no-LLM-policy respondents reported using an LLM._

- [ReVoicer: Conversational Voice Annotation for Human-Centered, LLM-Assisted Peer Review](https://arxiv.org/abs/2608.00299)

- [Towards an Interactive Evidence-RAG Peer-Review Workspace for the Journal of Digital History](https://arxiv.org/abs/2606.25837)

- [The State of Peer Review in Empirical Software Engineering: A Community Survey on Review Load, Quality, and GenAI Use](https://arxiv.org/abs/2606.04716)

- [Human-AI Collaboration in Science at Scale: A Global Large-scale Randomized Field Experiment](https://arxiv.org/abs/2605.24180)
    _Randomized field experiment covering more than 31,000 arXiv preprints: authors sent LLM-generated feedback were more likely to revise, a 12.55% relative increase over the baseline revision rate._

- [Authors' Response to AI-Based Reviews: A Mixed-Methods Pilot Study](https://arxiv.org/abs/2605.16623)

- [What happens when reviewers receive AI feedback in their reviews?](https://arxiv.org/abs/2602.13817) (CHI 2026)
    [[published](https://doi.org/10.1145/3772318.3791431)]
    _Surveys and interviews with ICLR 2025 reviewers who received AI feedback on their reviews._

#### 🗓️ 2025

- **[Can LLM feedback enhance review quality? A randomized study of 20K reviews at ICLR 2025](https://arxiv.org/abs/2504.09737)** (Nature Machine Intelligence 2026)
    [[code](https://github.com/zou-group/review_feedback_agent)]
    [[published](https://www.nature.com/articles/s42256-026-01188-x)]
    _Randomized field study at ICLR 2025: optional LLM feedback on 20,000+ reviews; 27% of reviewers who received feedback updated their reviews._

- [AI and Peer Review 2025: Insights from the global reviewer community](https://ioppublishing.org/ai-and-peer-review-2025-results/) (IOP Publishing report)
    _Publisher survey: 32% of reviewers had used AI tools in reviewing._

- [Attitudes and perceptions of biomedical journal editors in chief towards the use of artificial intelligence chatbots in the scholarly publishing process: a cross-sectional survey](https://doi.org/10.1186/s41073-025-00178-8) (Research Integrity and Peer Review 2025)

- [Exploring the Impact of Generative AI on Peer Review: Insights from Journal Reviewers](https://doi.org/10.1007/s10805-025-09604-4) (Journal of Academic Ethics 2025)

- [Understanding and Supporting Peer Review Using AI-reframed Positive Summary](https://arxiv.org/abs/2503.10264)

#### 🗓️ 2024

- [MetaWriter: Exploring the Potential and Perils of AI Writing Support in Scientific Peer Review](https://doi.org/10.1145/3637371) (CSCW 2024)
    _Within-subject study with 32 participants of an LLM meta-review writing assistant._

- [Streamlining the review process: AI-generated annotations in research manuscripts](https://arxiv.org/abs/2412.00281)

- [Usefulness of LLMs as an Author Checklist Assistant for Scientific Papers: NeurIPS'24 Experiment](https://arxiv.org/abs/2411.03417)
    _NeurIPS 2024 experiment with an LLM checklist verifier used on 234 submissions; also documents how authors could game it._

- [STRICTA: Structured Reasoning in Critical Text Assessment for Peer Review and Beyond](https://arxiv.org/abs/2409.05367) (ACL 2025)

- [ReviewFlow: Intelligent Scaffolding to Support Academic Peer Reviewing](https://arxiv.org/abs/2402.03530)

### 💡 Research Judgment & Decision Prediction

#### 🗓️ 2026

- **[Do AI Scientists Know What's New?](https://arxiv.org/abs/2610.36511)**
    [[code](https://github.com/emmatliu/claimnov)]

- **[PaperScorer: How Predictable Is Paper Acceptance?](https://arxiv.org/abs/2610.31791)** (NeurIPS 2026)
    [[code](https://github.com/zlab-princeton/PaperScorer)]

- **[MemoNoveltyAgent: A Historical Research Memory-Aware Agent Workflow for Paper Novelty Assessment](https://arxiv.org/abs/2603.20884)** (Findings of EMNLP 2026)
    [[code](https://github.com/SStan1/MemoNoveltyAgent)]

- [Can small and reasoning large language models score journal articles for research quality and do averaging and few-shot help?](https://doi.org/10.1007/s11192-026-05585-2) (Scientometrics 2026)

- [Generative AI bias against scientific novelty: a cautionary tale from a small-sample evaluation of research proposals](https://doi.org/10.1007/s11192-026-05792-x) (Scientometrics 2026)

- [In Which Fields Do ChatGPT Scores Align More Closely with Research Quality than Do Citation Rates?](https://doi.org/10.1515/jdis-2026-0058) (Journal of Data and Information Science 2026)

- [TASTE: Can AI Models Judge AI Safety Research Proposals?](https://alignment.anthropic.com/2026/taste/) (Anthropic Alignment Science Blog 2026)
    `dataset: TASTE`
    _92 pairwise comparisons of AI-safety research proposals scored against the preferences of experienced researchers; Anthropic reports 77% estimated researcher agreement with its benchmark labels._

- [Which abstract stylistic features fool ChatGPT research evaluations?](https://doi.org/10.1007/s11192-026-05756-1) (Scientometrics 2026)

- [The Scientific Research Taste Benchmark (SciTaste-Bench): A Multi-Disciplinary Benchmark for Assessing Large Language Models' Judgment of Research Taste in Scientific Papers](https://arxiv.org/abs/2610.28653)
    `dataset: SciTaste-Bench`
    _Six-discipline benchmark of 300 papers scored on a seven-dimension index, testing LLM judgment of a paper's scientific value._

- [Old Ideas, Novel Problems: The Instability of LLM-Based Novelty Evaluation](https://arxiv.org/abs/2610.02022)

- [Scoring Grant Applications with Large Language Models](https://arxiv.org/abs/2609.25327)

- [NovGauge: A Fine-Grained Benchmark for Diagnosing LLMs' Capability in Paper Novelty Assessment](https://arxiv.org/abs/2609.11234)
    `dataset: NovGauge`

- [Guiding LLM Peer Reviewers: The Impact of Score Anchors on Review Evidence and Accuracy](https://arxiv.org/abs/2609.01905)
    _Tests whether supplying a reference score changes the evidence LLM reviewers present, on 98 REF-style assessed outputs with specialist reports._

- [Is ChatGPT as reliable as individual reviewers assessing the quality of published journal articles from PDFs or titles and abstracts?](https://arxiv.org/abs/2607.25965)
    _Compares ChatGPT quality scores from PDFs and from titles and abstracts with individual expert reviewers on UK REF-style departmental ratings._

- [ReviewGuard: Aligning LLM-Assisted Peer Review with Long-Term Scientific Impact](https://arxiv.org/abs/2606.24892)

- [Intelligence Is Not the Bottleneck: Validating an LLM First-Pass Manuscript Score Against Peer-Review Outcomes](https://arxiv.org/abs/2606.15887)

- [SoundnessBench: Can Your AI Scientist Really Tell Good Research Ideas from Bad Ones?](https://arxiv.org/abs/2605.30329)
    `dataset: SoundnessBench`

- [Large language models for post-publication research evaluation: Evidence from expert recommendations and citation indicators](https://arxiv.org/abs/2604.16387) (JASIST 2026)
    [[published](https://doi.org/10.1002/asi.70139)]

- [An Axiomatic Benchmark for Evaluation of Scientific Novelty Metrics](https://arxiv.org/abs/2604.15145)
    `dataset`

- [Decoupling Scores and Text: The Politeness Principle in Peer Review](https://arxiv.org/abs/2604.14162)

- [NovBench: Evaluating Large Language Models on Academic Paper Novelty Assessment](https://arxiv.org/abs/2604.11543)
    `dataset: NovBench`

- [Can Large Language Models Evaluate Grant Proposal Quality? Revisiting the Wennerås and Wold Peer Review Data](https://arxiv.org/abs/2603.14565) (Journal of Data and Information Science 2026)
    [[published](https://doi.org/10.1515/jdis-2026-0048)]
    _Best LLM rank correlation with expert grant scores was 0.33, about half the correlation between human reviewers._

- [AI Can Learn Scientific Taste](https://arxiv.org/abs/2603.14473)
    _Trains a judge model on community feedback such as citations; the learned judgment generalises to future-year papers._

- [Novelty Reviewer: A Large-Scale Dataset and Model for Reviewer-Aligned Novelty Assessment](https://arxiv.org/abs/2602.06054)
    `dataset: Novelty Reviewer`

- [Large Language Models for Departmental Expert Review Quality Scores](https://arxiv.org/abs/2601.18945)

- [OpenNovelty: An LLM-powered Agentic System for Verifiable Scholarly Novelty Assessment](https://arxiv.org/abs/2601.01576)

#### 🗓️ 2025

- **[GraphMind: Interactive Novelty Assessment System for Accelerating Scientific Discovery](https://arxiv.org/abs/2510.15706)**
    [[code](https://github.com/oyarsa/graphmind)]

- **[SC4ANM: Identifying Optimal Section Combinations for Automated Novelty Prediction in Academic Papers](https://arxiv.org/abs/2505.16330)** (Expert Systems with Applications 2025)
    [[code](https://github.com/njust-winchy/SC4ANM)]

- [Estimating the quality of published medical research with ChatGPT](https://doi.org/10.1016/j.ipm.2025.104123) (Information Processing & Management 2025)

- [Implicit and explicit research quality score probabilities from ChatGPT](https://doi.org/10.1162/qss.a.393) (Quantitative Science Studies 2025)

- [ScholarEval: Research Idea Evaluation Grounded in Literature](https://arxiv.org/abs/2510.16234)
    `dataset: ScholarIdeas`

- [Beyond "Not Novel Enough": Enriching Scholarly Critique with LLM-Assisted Feedback](https://arxiv.org/abs/2508.10795)

- [Automated Novelty Evaluation of Academic Paper: A Collaborative Approach Integrating Human and Large Language Model Knowledge](https://arxiv.org/abs/2507.11330)

- [From Replication to Redesign: Exploring Pairwise Comparisons for LLM-Based Peer Review](https://arxiv.org/abs/2506.11343)

#### 🗓️ 2024

- [Research evaluation with ChatGPT: Is it age, country, length, or field biased?](https://arxiv.org/abs/2411.09768) (Scientometrics 2025)
    [[published](https://doi.org/10.1007/s11192-025-05393-0)]

- [Evaluating the Predictive Capacity of ChatGPT for Academic Peer Review Outcomes Across Multiple Platforms](https://arxiv.org/abs/2411.09763) (Scientometrics 2025)
    [[published](https://doi.org/10.1007/s11192-025-05287-1)]

- [In which fields can ChatGPT detect journal article quality? An evaluation of REF2021 results](https://arxiv.org/abs/2409.16695) (Trends in Information Management 2025)

- [Evaluating Research Quality with Large Language Models: An Analysis of ChatGPT's Effectiveness with Different Settings and Inputs](https://arxiv.org/abs/2408.06752) (Journal of Data and Information Science 2025)
    [[published](https://doi.org/10.2478/jdis-2025-0011)]

- [Can ChatGPT evaluate research quality?](https://arxiv.org/abs/2402.05519) (Journal of Data and Information Science 2024)

#### 🗓️ 2021

- [AI-assisted peer review](https://doi.org/10.1057/s41599-020-00703-8) (Humanities and Social Sciences Communications 2021)
    _Pre-LLM study training a model on 3,300 conference papers to predict review scores, with discussion of bias replication._

---

## 📋 Papers - Editorial Workflow

_Methods for screening submissions, matching reviewers, checking review quality, supporting rebuttals and drafting meta-reviews. A tool that checks a **review** belongs here; a tool that checks a **manuscript** belongs under [Manuscript Verification](#-papers---manuscript-verification)._

### 🚦 Desk Screening & Triage

#### 🗓️ 2026

- [PREREVIEWBENCH: Benchmarking LLMs for Editorial Desk Screening in Scholarly Publishing](https://aclanthology.org/2026.emnlp-main.1869/) (EMNLP 2026)
    `dataset: PREREVIEWBENCH`
    _7,292 paper-journal instances across four scientific areas for triage decision, editorial judgment and transfer-journal recommendation._

- [Multi-Agent Screening: What Agreement and Acceptance Cannot Tell You](https://arxiv.org/abs/2611.12705) †
    _Shows what agreement, acceptance and overlap among AI screening agents can and cannot establish about missed items; recall needs a sample of rejected items. Maintainer-affiliated._

- [Local AI pre-screening for human triple-blind peer review in health sciences](https://arxiv.org/abs/2608.14625)

- [AAAI-26 Dual Submissions: Novel Challenges](https://arxiv.org/abs/2607.11918)

#### 🗓️ 2024

- [AI-assisted prescreening of biomedical research proposals: ethical considerations and the pilot case of "la Caixa" Foundation](https://doi.org/10.1017/dap.2024.41) (Data & Policy 2024)

### 🧩 Reviewer Assignment

#### 🗓️ 2026

- [LLM-based Defense Against Adversarial Abstracts in ML/AI Conference Reviewer Assignments](https://aclanthology.org/2026.nlpaics-1.12/) (NLPAICS 2026)

- [Traditional statistical representations outperform generative AI in identifying expert peer reviewers](https://arxiv.org/abs/2605.18752)

- [Beyond Paper-to-Paper: Structured Profiling and Rubric Scoring for Paper-Reviewer Matching](https://arxiv.org/abs/2604.05866)

- [OmniReview: A Large-scale Benchmark and LLM-enhanced Framework for Realistic Reviewer Recommendation](https://arxiv.org/abs/2602.08896)
    `dataset: OmniReview`

- [RATE: Reviewer Profiling and Annotation-free Training for Expertise Ranking in Peer Review Systems](https://arxiv.org/abs/2601.19637)
    `dataset: LR-bench`

#### 🗓️ 2025

- **[exHarmony: Authorship and Citations for Benchmarking the Reviewer Assignment Problem](https://arxiv.org/abs/2502.07683)** (ECIR 2025)
    `dataset: exHarmony`
    [[code](https://github.com/Reviewerly-Inc/exHarmony)]
    [[data](https://huggingface.co/datasets/Reviewerly/exHarmony)]

- [AI in peer review: can artificial intelligence be an ally in reducing gender and geographical gaps in peer review? A randomized trial](https://doi.org/10.1186/s41073-025-00182-y) (Research Integrity and Peer Review 2025)
    _GPT-4o suggested mainly male, high-income-country reviewers unless diversity was explicitly prompted._

- [FRONTIER-RevRec: A Large-scale Dataset for Reviewer Recommendation](https://arxiv.org/abs/2510.16597)
    `dataset: FRONTIER-RevRec`

#### 🗓️ 2024

- [Vulnerability of Text-Matching in ML/AI Conference Reviewer Assignments to Collusions](https://arxiv.org/abs/2412.06606)

- [Group Fairness in Peer Review](https://arxiv.org/abs/2410.03474) (NeurIPS 2023)

#### 🗓️ 2023

- **[Chain-of-Factors Paper-Reviewer Matching](https://arxiv.org/abs/2310.14483)** (WWW 2025)
    [[code](https://github.com/yuz9yuz/CoF)]

- **[A Gold Standard Dataset for the Reviewer Assignment Problem](https://arxiv.org/abs/2303.16750)**
    `dataset`
    [[code](https://github.com/niharshah/goldstandard-reviewer-paper-match)]

- [Counterfactual Evaluation of Peer-Review Assignment Policies](https://arxiv.org/abs/2305.17339)

- [Reviewer assignment problem: A scoping review](https://arxiv.org/abs/2305.07887)

- [No more Reviewer #2: Subverting Automatic Paper-Reviewer Assignment using Adversarial Learning](https://arxiv.org/abs/2303.14443)

#### 🗓️ 2022

- [Reviewer assignment algorithms for peer review automation: A survey](https://doi.org/10.1016/j.ipm.2022.103028) (Information Processing & Management 2022)

- [Matching Papers and Reviewers at Large Conferences](https://arxiv.org/abs/2202.12273)

#### 🗓️ 2018

- [PeerReview4All: Fair and Accurate Reviewer Assignment in Peer Review](https://arxiv.org/abs/1806.06237)

#### 🗓️ 2013

- [The Toronto Paper Matching System: An Automated Paper-Reviewer Assignment System](https://www.cs.toronto.edu/~zemel/documents/tpms.pdf)
    _The classic deployed reference point for automated paper-reviewer matching._

### ✅ Review Quality Assessment

#### 🗓️ 2026

- **[PremiseCheck: Efficient Fact-Checking of Human and AI Peer Reviews](https://arxiv.org/abs/2610.21046)**
    `dataset: ReviewFact`
    [[code](https://github.com/OpenLAIR/PremiseCheck)]
    _Introduces the ReviewFact benchmark of factual errors in human and AI review comments._

- **[Peerify: Benchmarking Peer-Review Claim Verification](https://arxiv.org/abs/2609.25046)** (EMNLP 2026 Industry)
    `dataset`
    [[code](https://github.com/Reviewerly-Inc/Peerify)]

- **[Judging a Review by its Cover: A Reliability Analysis of LLM-based Peer Review Evaluation Metrics](https://arxiv.org/abs/2609.23264)** (CIKM 2026)
    [[code](https://github.com/Reviewerly-Inc/llm_judge_reliability_analysis)]

- **[HalluPeer: A Taxonomy-driven Benchmark for Detecting Hallucinations in Scientific Peer Reviews](https://arxiv.org/abs/2609.03580)** (Findings of EMNLP 2026)
    `dataset: HalluPeer`
    [[code](https://github.com/Lin-TzuLing/HalluPeer)]

- **[TADDLE: A Tool-Augmented Agent for Detecting Deficient LLM-Generated Peer Reviews](https://arxiv.org/abs/2605.26911)**
    `dataset`
    [[code](https://github.com/AquariusAQ/TADDLE)]

- **[Peerispect: Claim Verification in Scientific Peer Reviews](https://arxiv.org/abs/2604.17667)** (SIGIR 2026 Demo)
    [[code](https://github.com/Reviewerly-Inc/Peerispect)]
    _Extracts check-worthy claims from reviews and verifies them against the manuscript as supported, partially supported, contradicted or undetermined._

- [Can large language models assess the quality of peer review? An empirical study](https://doi.org/10.1007/s11192-026-05622-0) (Scientometrics 2026)

- [ReviewMap: Mapping Evaluative Acts and Automation Boundaries in Peer-Review Comments](https://arxiv.org/abs/2611.07489)
    _Labels 17,654 comments from 500 ICLR 2026 submissions as assessment or calibration by three-model LLM consensus, validated by five humans on 470 development comments._

- [Articulate Intuition or Genuine Analysis? Benchmarking Epistemic Reliability in LLM-as-a-Judge Peer Reviews](https://arxiv.org/abs/2607.10511)
    `dataset: Kahneman4Review`

- [PeeriScope: A Multi-Faceted Framework for Evaluating Peer Review Quality](https://arxiv.org/abs/2604.24071) (TheWebConf 2026 Demo)
    [[docs](https://github.com/Reviewerly-Inc/Peeriscope)]

- [Reviewing the Reviewer: LLM-Assisted Reviewer Feedback Generation for Guideline Compliance](https://arxiv.org/abs/2602.10118) (EMNLP 2026)
    `dataset: LazyReviewPlus`

- [WarrantScore: Modeling Warrants between Claims and Evidence for Substantiation Evaluation in Peer Reviews](https://arxiv.org/abs/2601.17377)

- [Is Peer Review Really in Decline? Analyzing Review Quality across Venues and Time](https://arxiv.org/abs/2601.15172) (EMNLP 2026)

#### 🗓️ 2025

- **[RottenReviews: Benchmarking Review Quality with Human and LLM-Based Judgments](https://doi.org/10.1145/3746252.3761506)** (CIKM 2025)
    `dataset: RottenReviews`
    [[code](https://github.com/Reviewerly-Inc/RottenReviews)]
    [[data](https://huggingface.co/datasets/Reviewerly/RottenReviews)]
    _Benchmark of 15,000+ submissions from four venues with reviewer profiles; 700+ paper-review pairs are expert-annotated on 13 review-quality dimensions._

- **[ReviewGuard: Enhancing Deficient Peer Review Detection via LLM-Driven Data Augmentation](https://arxiv.org/abs/2510.16549)**
    [[code](https://github.com/haoxuan-unt2024/ReviewGuard)]

- **[The Good, the Bad and the Constructive: Automatically Measuring Peer Review's Utility for Authors](https://arxiv.org/abs/2509.04484)** (EMNLP 2025)
    `dataset: RevUtil`
    [[code](https://github.com/bodasadallah/RevUtil)]
    [[published](https://aclanthology.org/2025.emnlp-main.1476/)]
    _1,430 weakness comments scored 1–5 by three annotators each on actionability, grounding & specificity, verifiability and helpfulness, plus 10k synthetically labelled comments with rationales._

- **[LazyReview A Dataset for Uncovering Lazy Thinking in NLP Peer Reviews](https://arxiv.org/abs/2504.11042)** (ACL 2025)
    `dataset: LazyReview`
    [[code](https://github.com/UKPLab/acl2025-lazy-review)]

- [A supervised machine learning approach for assessing grant peer review reports](https://doi.org/10.1162/qss.a.23) (Quantitative Science Studies 2025)

- [ReviewScore: Misinformed Peer Review Detection with Large Language Models](https://arxiv.org/abs/2509.21679)
    `dataset: ReviewScore`

- [Identifying Aspects in Peer Reviews](https://arxiv.org/abs/2504.06910)
    `dataset`

- [Benchmark on Peer Review Toxic Detection: A Challenging Task with a New Dataset](https://arxiv.org/abs/2502.01676)
    `dataset`

#### 🗓️ 2023

- **[Automatic Analysis of Substantiation in Scientific Peer Reviews](https://arxiv.org/abs/2311.11967)** (Findings of EMNLP 2023)
    `dataset: SubstanReview`
    [[code](https://github.com/YanzhuGuo/SubstanReview)]

- [Relationship between journal impact factor and the thoroughness and helpfulness of peer reviews](https://doi.org/10.1371/journal.pbio.3002238) (PLOS Biology 2023)

#### 🗓️ 2020

- [Argument Mining Driven Analysis of Peer-Reviews](https://arxiv.org/abs/2012.07743)
    `dataset`

### 🔁 Rebuttal, Revision & Discussion

#### 🗓️ 2026

- **[DRPG (Decompose, Retrieve, Plan, Generate): An Agentic Framework for Academic Rebuttal](https://arxiv.org/abs/2601.18081)**
    [[code](https://github.com/ulab-uiuc/DRPG-RebuttalAgent)]

- **[Paper2Rebuttal: A Multi-Agent Framework for Transparent Author Response Assistance](https://arxiv.org/abs/2601.14171)** (ACL 2026)
    [[code](https://github.com/AutoLab-SAI-SJTU/Paper2Rebuttal)]

- [AutoSupervision: Closing the Feedback Loop in Scientific Workflows with Grounded Revision Verification](https://arxiv.org/abs/2607.27845)

- [Rebuttals Move Peer-Review Scores, but Initial-Review Structure Bounds the Movement](https://arxiv.org/abs/2606.22166)

- [Defend: Automated Rebuttals for Peer Review with Minimal Author Guidance](https://arxiv.org/abs/2603.27360)

- [APRES: An Agentic Paper Revision and Evaluation System](https://arxiv.org/abs/2603.03142)

- [Commitment Checklist: Auditing Author Commitments in Peer Review](https://arxiv.org/abs/2603.00003)

- [Author-in-the-Loop Response Generation and Evaluation: Integrating Author Expertise and Intent in Responses to Peer Review](https://arxiv.org/abs/2602.11173) (ACL 2026)
    `dataset: Re3Align`

#### 🗓️ 2025

- **[Insights from the ICLR Peer Review and Rebuttal Process](https://arxiv.org/abs/2511.15462)**
    [[code](https://github.com/papercopilot/iclr-insights)]

#### 🗓️ 2024

- **[Peer Review as A Multi-Turn and Long-Context Dialogue with Role-Based Interactions](https://arxiv.org/abs/2406.05688)**
    `dataset: ReviewMT`
    [[code](https://github.com/chengtan9907/ReviewMT)]

#### 🗓️ 2023

- **[ARIES: A Corpus of Scientific Paper Edits Made in Response to Peer Reviews](https://arxiv.org/abs/2306.12587)** (ACL 2024)
    `dataset: ARIES`
    [[code](https://github.com/allenai/aries)]
    [[published](https://aclanthology.org/2024.acl-long.377/)]

- [Exploring Jiu-Jitsu Argumentation for Writing Peer Review Rebuttals](https://arxiv.org/abs/2311.03998) (EMNLP 2023)
    `dataset`

- [What makes a successful rebuttal in computer science conferences? : A perspective on social interaction](https://arxiv.org/abs/2307.03371) (Journal of Informetrics 2023)

#### 🗓️ 2021

- **[DISAPERE: A Dataset for Discourse Structure in Peer Review Discussions](https://arxiv.org/abs/2110.08520)**
    `dataset: DISAPERE`
    [[code](https://github.com/nnkennard/DISAPERE)]

#### 🗓️ 2020

- [APE: Argument Pair Extraction from Peer Review and Rebuttal via Multi-task Learning](https://aclanthology.org/2020.emnlp-main.569/) (EMNLP 2020)
    `dataset`

#### 🗓️ 2019

- [Does My Rebuttal Matter? Insights from a Major NLP Conference](https://arxiv.org/abs/1903.11367) (NAACL 2019)
    `dataset`

### 🧮 Meta-Review & Decision Support

#### 🗓️ 2026

- **[When Evidence Conflicts: Reliability-aware Meta-review Generation](https://arxiv.org/abs/2609.24028)**
    [[code](https://github.com/Wangxz729/reliability-aware-meta-review)]

- **[Metag: A dataset to build agentic meta-reviewing capabilities](https://arxiv.org/abs/2608.20488)**
    `dataset: Metag`
    [[code](https://github.com/microsoft/Metag-dataset)]

- [When Reviews Disagree: Fine-Grained Contradiction Analysis in Scientific Peer Reviews](https://arxiv.org/abs/2605.10171) (ACL 2026)
    `dataset: RevCI`

#### 🗓️ 2025

- **[Decision-Making with Deliberation: Meta-reviewing as a Document-grounded Dialogue](https://arxiv.org/abs/2508.05283)** (EACL 2026)
    [[code](https://github.com/UKPLab/eacl2026-meta-review-as-dialog)]

- [Bridging Social Psychology and LLM Reasoning: Conflict-Aware Meta-Review Generation via Cognitive Alignment](https://arxiv.org/abs/2503.13879)

#### 🗓️ 2024

- [Deep Transfer Learning Based Peer Review Aggregation and Meta-review Generation for Scientific Articles](https://arxiv.org/abs/2410.04202)

- [PeerArg: Argumentative Peer Review with LLMs](https://arxiv.org/abs/2409.16813)

- [A Sentiment Consolidation Framework for Meta-Review Generation](https://arxiv.org/abs/2402.18005)

- [LLMs as Meta-Reviewers' Assistants: A Case Study](https://arxiv.org/abs/2402.15589) (NAACL 2025)

#### 🗓️ 2023

- [When Reviewers Lock Horn: Finding Disagreement in Scientific Peer Reviews](https://arxiv.org/abs/2310.18685)
    `dataset: ContraSciView`

- [Scientific Opinion Summarization: Paper Meta-review Generation Dataset, Methods, and Evaluation](https://arxiv.org/abs/2305.14647)
    `dataset: ORSUM`

#### 🗓️ 2022

- **[PeerSum: A Peer Review Dataset for Abstractive Multi-document Summarization](https://arxiv.org/abs/2203.01769)**
    `dataset: PeerSum`
    [[code](https://github.com/oaimli/PeerSum)]

#### 🗓️ 2021

- **[MReD: A Meta-Review Dataset for Structure-Controllable Text Generation](https://arxiv.org/abs/2110.07474)** (ACL 2022)
    `dataset: MReD`
    [[code](https://github.com/Shen-Chenhui/MReD)]

---

## 🔍 Papers - Manuscript Verification

_Checking what a manuscript claims: errors, proofs, statistics, citations, code, reporting checklists and reproducibility — including verification of AI-generated research._

#### 🗓️ 2026

- **[Paper2Lean: Agentic Autoformalization of Mathematical Research Papers at Scale](https://arxiv.org/abs/2611.26272)**
    `dataset: OptPaper-20`
    [[code](https://github.com/TTony2019/OptPaper)]

- **[Auditing AI peer reviewers: a benchmark on real scientific papers](https://arxiv.org/abs/2611.17052)** (NeurIPS 2026)
    `dataset`
    [[code](https://github.com/inigozubeldia/skepthical-benchmark)]
    _357 errors injected into 30 arXiv preprints in astrophysics and machine learning; evaluates twelve AI review systems._

- **[PaperFormalizer: Author-in-the-Loop Autoformalization of Research Papers in Lean](https://arxiv.org/abs/2610.31810)**
    [[code](https://github.com/Jiyuan-Tan/PaperFormalizer)]
    _Lean-based agentic pipeline that audits a paper's statements and formalizes its proofs, pausing to ask the author when a statement is ambiguous._

- **[Do Methods Support the Claims? Intra-Paper Verification for Peer Review](https://arxiv.org/abs/2607.26066)**
    [[code](https://github.com/Ranjitha2493/intra-paper-claim-verification)]

- **[Phantom References: Hallucinated Citations That Survive Peer Review at Top-Tier Conferences](https://arxiv.org/abs/2607.00738)**
    [[code](https://github.com/markrussinovich/refchecker)]
    _Audits hallucinated citations in papers accepted at top-tier conferences; releases the RefChecker tool._

- **[ARA: Agentic Reproducibility Assessment For Scalable Support Of Scientific Peer-Review](https://arxiv.org/abs/2605.02651)**
    [[code](https://github.com/AndresLaverdeMarin/agentic_reproducibility_assessment)]

- **[PaperAudit-Bench: Benchmarking Error Detection in Research Papers for Critical Automated Peer Review](https://arxiv.org/abs/2601.19916)** (EMNLP 2026)
    `dataset: PaperAudit-Bench`
    [[code](https://github.com/TU2021/PaperAudit)]

- [Evaluation of possibly fabricated references in 500,000 science, engineering, and computing papers](https://doi.org/10.1073/pnas.2623869123) (PNAS 2026)
    _Reports the share of papers with possibly fabricated references rising from 1 in 1,600 in 2023 to 1 in 435 in early 2026._

- [Large language models detect methodological errors that human peer review misses in clinical trials](https://doi.org/10.64898/2026.10.25.26366455) (medRxiv)
    _Preprint: fifteen LLMs detected 53-96% of major errors, against a 27% mean for human reviewers in an earlier experiment._

- [Machine learning based screening of potential paper mill publications in cancer research: methodological and cross sectional study](https://doi.org/10.1136/bmj-2025-087581) (BMJ 2026)

- [SPIRIT-CONSORT-ELM: element-level annotated dataset and large language model approach for assessing randomized controlled trial reporting](https://doi.org/10.1038/s41746-026-03318-6) (npj Digital Medicine 2026)
    `dataset: SPIRIT-CONSORT-ELM`

- [How Well Does AI Peer Review Work? A Benchmark Built from 100 Planted Errors](https://arxiv.org/abs/2611.12820)
    `dataset`

- [One-Sided Verification Under Limited Expert Review](https://arxiv.org/abs/2610.18089)
    _Decouples error proposal from error validation to filter invalid AI-generated solutions under a bound on falsely rejecting valid ones._

- [Review the Code, Not the Story: A Vision and Protocol for Code-First Peer Review](https://arxiv.org/abs/2606.07683)

- [CheckSupport: A Local LLM-Powered Tool for Automated Manuscript Submission Checklist Selection and Completion](https://arxiv.org/abs/2605.16377)

- [HalluCiteChecker: A Lightweight Toolkit for Hallucinated Citation Detection and Verification in the Era of AI Scientists](https://arxiv.org/abs/2604.26835)

- [Grounded autonomous scrutiny at scale: emergent critique from reproduction of published computational physics papers](https://arxiv.org/abs/2604.12198) (ICML 2026 AI for Science Workshop)

- [Agreement Between Large Language Models, Human Reviewers, and Authors in Evaluating STROBE Checklists for Observational Studies in Rheumatology](https://arxiv.org/abs/2603.19303)

- [Supporting Artifact Evaluation with LLMs: A Study with Published Security Research Papers](https://arxiv.org/abs/2603.06862)

- [The Story is Not the Science: Execution-Grounded Evaluation of Mechanistic Interpretability Research](https://arxiv.org/abs/2602.18458)
    _Argues for execution-grounded evaluation of research artefacts rather than paper-centric review, with agents that inspect code and results._

- [Compound Deception in Elite Peer Review: A Failure Mode Taxonomy of 100 Fabricated Citations at NeurIPS 2025](https://arxiv.org/abs/2602.05930)

#### 🗓️ 2025

- **[REPRO-Bench: Can Agentic AI Systems Assess the Reproducibility of Social Science Research?](https://arxiv.org/abs/2507.18901)** (Findings of ACL 2025)
    `dataset: REPRO-Bench`
    [[code](https://github.com/uiuc-kang-lab/REPRO-Bench)]

- [AutoReporter: development of an artificial intelligence tool for automated assessment of research reporting guideline adherence](https://doi.org/10.1093/jamia/ocaf223) (JAMIA 2025)

- [GPT for RCTs? Using AI to determine adherence to clinical trial reporting guidelines](https://doi.org/10.1136/bmjopen-2024-088735) (BMJ Open 2025)

- [Predicting retracted research: a dataset and machine learning approaches](https://doi.org/10.1186/s41073-025-00168-w) (Research Integrity and Peer Review 2025)
    `dataset`

- [To Err Is Human: Systematic Quantification of Errors in Published AI Papers via LLM Analysis](https://arxiv.org/abs/2512.05925)

- [FLAWS: A Benchmark for Error Identification and Localization in Scientific Papers](https://arxiv.org/abs/2511.21843)
    `dataset: FLAWS`

- [PRISMM-Bench: A Benchmark of Peer-Review Grounded Multimodal Inconsistencies](https://arxiv.org/abs/2510.16505) (ICLR 2026)
    `dataset: PRISMM-Bench`

- [The More You Automate, the Less You See: Hidden Pitfalls of AI Scientist Systems](https://arxiv.org/abs/2509.08713) (PNAS 2026)
    [[published](https://doi.org/10.1073/pnas.2610214123)]
    _Controlled experiments on two open-source AI-scientist systems expose benchmark, leakage, metric and selection pitfalls that are invisible in the final manuscript._

- [Can LLMs Identify Critical Limitations within Scientific Research? A Systematic Evaluation on AI Research Papers](https://arxiv.org/abs/2507.02694) (ACL 2025)
    `dataset: LimitGen`

- [Reviewing Scientific Papers for Critical Problems With Reasoning LLMs: Baseline Approaches and Automatic Evaluation](https://arxiv.org/abs/2505.23824) (NeurIPS 2025 AI for Science Workshop)

- [When AI Co-Scientists Fail: SPOT-a Benchmark for Automated Verification of Scientific Research](https://arxiv.org/abs/2505.11855)
    `dataset: SPOT`
    _Errors drawn from published papers associated with errata or retractions._

#### 🗓️ 2024

- **[CORE-Bench: Fostering the Credibility of Published Research Through a Computational Reproducibility Agent Benchmark](https://arxiv.org/abs/2409.11363)**
    `dataset: CORE-Bench`
    [[code](https://github.com/siegelz/core-bench)]

- [Implementing Statcheck During Peer Review Is Related to a Steep Decline in Statistical-Reporting Inconsistencies](https://doi.org/10.1177/25152459241258945) (Advances in Methods and Practices in Psychological Science 2024)
    _Observational comparison of journals that did and did not run statcheck during peer review._

#### 🗓️ 2021

- [Tortured phrases: A dubious writing style emerging in science. Evidence of critical issues affecting established journals](https://arxiv.org/abs/2107.06751)

---

## 🚨 Papers - Risks, Bias & Integrity

_Detection studies estimate AI involvement under specific assumptions: corpus-level prevalence estimates are more robust than per-review classifications, and an individual flag needs corroboration._

### 🎭 Bias & Reliability

#### 🗓️ 2026

- **[AI Reviews Are Biased Towards the Appendix](https://arxiv.org/abs/2611.17811)**
    [[code](https://github.com/cincynlp/review_appendix)]
    _Across 2,000 papers, GPT and Claude models draw about half or more of their review weaknesses from the appendix, against 8.4% for human reviewers._

- [Author metadata affects Large Language Model scores in scientific peer review](https://doi.org/10.1007/s44163-026-02268-y) (Discover Artificial Intelligence 2026)
    _Counterfactual audit: 80 arXiv manuscripts with varied author profiles (identity, institution prestige, bibliometrics) rated by six LLM evaluators._

- [Bias and Reliability of AI-Based Peer Review: A Comparative Study of ChatGPT and Claude Evaluating Scientific Abstracts](https://doi.org/10.1007/s11606-026-10806-8) (Journal of General Internal Medicine 2026)
    _Found no consistent gender or geographic bias and high reproducibility, within a restricted score range._

- [Disclosure Bias in AI Reviewers](https://arxiv.org/abs/2611.30410)

- [Same Papers, Different Verdicts: Tracing Version Drift in LLM Peer Review](https://arxiv.org/abs/2611.20608)

- [Same Text, Different Filename: Are LLM Judges Biased?](https://arxiv.org/abs/2611.01829)
    _Finds that renaming a file changes how frontier LLM judges rate the same document, in the context of journals adopting AI technical checks._

- [Style over Substance? Linguistic Bias in LLM-based Peer Review](https://arxiv.org/abs/2610.35254)

- [Can We Believe AI Peer Review?](https://arxiv.org/abs/2610.19339)

- [Breaking the Illusion of Review Reliability under Static Evaluation: SCOPE Fuzzing for LLM-based Scientific Reviewers](https://arxiv.org/abs/2609.37097)

- [Do LLMs Favor LLMs? Quantifying Interaction Effects in Peer Review](https://arxiv.org/abs/2601.20920) (FAccT 2026)
    [[published](https://doi.org/10.1145/3805689.3806505)]

#### 🗓️ 2025

- [AI-AI bias: Large language models favor communications generated by large language models](https://doi.org/10.1073/pnas.2415697122) (PNAS 2025)

- [LLM-REVal: Can We Trust LLM Reviewers Yet?](https://arxiv.org/abs/2510.12367)

- [Prestige over merit: An adapted audit of LLM bias in peer review](https://arxiv.org/abs/2509.15122)

- [Justice in Judgment: Unveiling (Hidden) Bias in LLM-assisted Peer Reviews](https://arxiv.org/abs/2509.13400) (Findings of ACL 2026)
    [[published](https://doi.org/10.18653/v1/2026.findings-acl.14)]

- [When Your Reviewer is an LLM: Biases, Divergence, and Prompt Injection Risks in Peer Review](https://arxiv.org/abs/2509.09912)

- [Aspect-Guided Multi-Level Perturbation Analysis of Large Language Models in Automated Peer Review](https://arxiv.org/abs/2502.12510)

- [Can AI Solve the Peer Review Crisis? A Large Scale Cross Model Experiment of LLMs' Performance and Biases in Evaluating over 1000 Economics Papers](https://arxiv.org/abs/2502.00070) (Economica 2026)
    [[published](https://doi.org/10.1111/ecca.70076)]
    _Two pre-registered experiments on 1,220 economics papers and four LLMs: ratings track journal rank, but three of four LLMs favour prominent authors and elite institutions._

#### 🗓️ 2024

- [Affiliation Bias in Peer Review of Abstracts by a Large Language Model](https://doi.org/10.1001/jama.2023.24641) (JAMA 2024)

### 💉 Manipulation & Prompt Injection

#### 🗓️ 2026

- **[Review Arcade: On the Human Alignment and Gameability of LLM Reviews](https://arxiv.org/abs/2605.28897)** (Findings of EACL 2027)
    [[code](https://github.com/uhh-hcds/reviewarcade)]

- [Exploiting large language models in peer review: indirect prompt injection attacks and integrity probes](https://doi.org/10.1007/s11192-026-05695-x) (Scientometrics 2026)

- [Frontier Language Models and Optical Character Recognition Preprocessing Against Invisible Text Injection in AI Peer Review](https://doi.org/10.1001/jamanetworkopen.2026.17356) (JAMA Network Open 2026)

- [Invisible Text Injection and Peer Review by AI Models](https://doi.org/10.1001/jamanetworkopen.2025.52099) (JAMA Network Open 2026)
    _Hidden white text raised acceptance recommendations from 0% to nearly 100% across three commercial LLMs._

- [Susceptibility of large language models to hidden nudge injection during simulated medical peer review: a quasi-experimental study](https://doi.org/10.1186/s41073-026-00225-y) (Research Integrity and Peer Review 2026)
    _Hidden nudges changed recommendations in 84.4% of cases across four models, and in 76.8% after a warning prompt._

- [A Missing Piece for Trustworthy AI Reviewers: From Benchmarking Rhetorical Robustness to SciCore Review](https://arxiv.org/abs/2609.39027) (NeurIPS 2026 AI-Native Academia Workshop)
    `dataset: RobustReview`

- [How Can Rhetoric Reward-Hack AI Reviewers? Dissecting Rhetorical Sensitivity in AI-Based Peer Review](https://arxiv.org/abs/2608.08975)
    _4,200 rewritten manuscripts from 120 ICLR 2026 submissions; evidence framing and novelty stance shift LLM-reviewer assessments most._

- [No Hidden Prompts Needed! You Can Game AI Peer Review with Presentation-Only Revisions](https://arxiv.org/abs/2606.13044)
    `dataset`

- [Does AI Reviewer See the Full Picture? Attacking and Defending Multimodal Peer Review](https://arxiv.org/abs/2606.12716) (ICML 2026)
    `dataset: PaperGuard`

- [Gaming AI-Assisted Peer Reviews Poses New Risks to the Scientific Community](https://arxiv.org/abs/2606.10159)

- [SafeReview: Defending LLM-based Review Systems Against Adversarial Hidden Prompts](https://arxiv.org/abs/2604.26506)

- [Paraphrasing Adversarial Attack on LLM-as-a-Reviewer](https://arxiv.org/abs/2601.06884)

#### 🗓️ 2025

- [Multilingual Hidden Prompt Injection Attacks on LLM-Based Academic Reviewing](https://arxiv.org/abs/2512.23684)

- [When Reject Turns into Accept: Quantifying the Vulnerability of LLM-Based Scientific Reviewers to Indirect Prompt Injection](https://arxiv.org/abs/2512.10449)
    `dataset`

- ["Give a Positive Review Only": An Early Investigation Into In-Paper Prompt Injection Attacks and Defenses for AI Reviewers](https://arxiv.org/abs/2511.01287) (Findings of EMNLP 2026)

- [BadScientist: Can a Research Agent Write Convincing but Unsound Papers that Fool LLM Reviewers?](https://arxiv.org/abs/2510.18003)

- [Prompt Injection Attacks on LLM Generated Reviews of Scientific Publications](https://arxiv.org/abs/2509.10248)

- [Misleading Large Language Models used (or misused) in Scientific Peer-Reviewing via Hidden Prompt-Injection Attacks](https://arxiv.org/abs/2508.20863)

- [Hidden Prompts in Manuscripts Exploit AI-Assisted Peer Review](https://arxiv.org/abs/2507.06185) (Communications of the ACM 2026)
    [[published](https://doi.org/10.1145/3779116)]

- [Breaking the Reviewer: Assessing the Vulnerability of Large Language Models in Automated Peer Review Under Textual Adversarial Attacks](https://arxiv.org/abs/2506.11113)

#### 🗓️ 2024

- [Are We There Yet? Revealing the Risks of Utilizing Large Language Models in Scholarly Peer Review](https://arxiv.org/abs/2412.01708)

### 👀 Prevalence & Detection of AI-Written Reviews

#### 🗓️ 2026

- **[PeerPrism: Peer Evaluation Expertise vs Review-writing AI](https://arxiv.org/abs/2604.14513)** (SIGIR 2026)
    `dataset: PeerPrism`
    [[code](https://github.com/Reviewerly-Inc/PeerPrism)]

- [PeerReveal: Learning to Generalize in AI Peer Review Detection](https://arxiv.org/abs/2611.33555)

- [How Much Were You Told? Measuring External Information in Peer Reviews](https://arxiv.org/abs/2609.28041)

- [Sem-Detect: Semantic Level Detection of AI Generated Peer-Reviews](https://arxiv.org/abs/2605.21713)

- [IntraGuard: Committee-Side Defenses Against Review Outsourcing to Commercial Chatbots](https://arxiv.org/abs/2605.05271)

- [Impact of large language models on peer review opinions from a fine-grained perspective: Evidence from top conference proceedings in AI](https://arxiv.org/abs/2604.19578) (Scientometrics 2026)
    [[published](https://doi.org/10.1007/s11192-026-05645-7)]

- [Policies Permitting LLM Use for Polishing Peer Reviews Are Currently Not Enforceable](https://arxiv.org/abs/2603.20450) (ICML 2026)
    _Argues that policies allowing LLMs only for polishing cannot currently be enforced, using a dataset of reviews with graded levels of AI assistance._

- [Detecting AI-Generated Content in Academic Peer Reviews](https://arxiv.org/abs/2602.00319)

#### 🗓️ 2025

- **[CoCoNUTS: Concentrating on Content while Neglecting Uninformative Textual Styles for AI-Generated Peer Review Detection](https://arxiv.org/abs/2509.04460)** (ACL 2026)
    `dataset: CoCoNUTS`
    [[code](https://github.com/icip-cas/CoCoNUTS)]
    [[published](https://doi.org/10.18653/v1/2026.acl-long.1240)]

- [Personal experience with AI-generated peer reviews: a case study](https://doi.org/10.1186/s41073-025-00161-3) (Research Integrity and Peer Review 2025)

- [Quantifying and Assessing the Use of Generative AI by Authors and Reviewers in the Cancer Research Field](https://peerreviewcongress.org/abstract/quantifying-and-assessing-the-use-of-generative-ai-by-authors-and-reviewers-in-the-cancer-research-field/) (Peer Review Congress 2025 abstract)
    _Detector-based estimate across 10 AACR journals in 2024: AI text in 23% of abstracts and 4.8% of reviewer comments._

- [The Feasibility of Topic-Based Watermarking on Academic Peer Reviews](https://arxiv.org/abs/2505.21636) (Findings of IJCNLP-AACL 2025)

- [Detecting LLM-Generated Peer Reviews](https://arxiv.org/abs/2503.15772) (PLOS ONE 2025)
    [[published](https://doi.org/10.1371/journal.pone.0331871)]
    _Embeds watermark instructions in manuscripts through indirect prompt injection and tests reviews for them with controlled error rates._

- [Is Your Paper Being Reviewed by an LLM? Benchmarking AI Text Detection in Peer Review](https://arxiv.org/abs/2502.19614) (ICLR 2026)
    `dataset`

- [Large Language Models Penetration in Scholarly Writing and Peer Review](https://arxiv.org/abs/2502.11193)
    `dataset: ScholarLens`

#### 🗓️ 2024

- ['Quis custodiet ipsos custodes?' Who will watch the watchmen? On Detecting AI-generated peer-reviews](https://arxiv.org/abs/2410.09770) (EMNLP 2024)
    [[published](https://doi.org/10.18653/v1/2024.emnlp-main.1262)]

- [Is Your Paper Being Reviewed by an LLM? Investigating AI Text Detectability in Peer Review](https://arxiv.org/abs/2410.03019)

- [The AI Review Lottery: Widespread AI-Assisted Peer Reviews Boost Paper Scores and Acceptance Rates](https://arxiv.org/abs/2405.02150) (CSCW 2025)
    [[published](https://doi.org/10.1145/3757667)]
    _Detector-based observational analysis: among matched near-threshold ICLR 2024 submissions, receiving a review classified as AI-assisted was associated with a 4.9 percentage-point higher acceptance rate._

- [Monitoring AI-Modified Content at Scale: A Case Study on the Impact of ChatGPT on AI Conference Peer Reviews](https://arxiv.org/abs/2403.07183) (ICML 2024)
    [[published](https://proceedings.mlr.press/v235/liang24b.html)]
    _Corpus-level estimate that 6.5-16.9% of review text at ICLR 2024, NeurIPS 2023, CoRL 2023 and EMNLP 2023 was substantially LLM-modified._

### 🌀 Systemic Effects

#### 🗓️ 2026

- **[Do Reviewers Still Reward Lexical Complexity? A Frozen-Rater Study of Preference Drift in 124K ICLR Reviews](https://arxiv.org/abs/2609.08475)**
    [[code](https://github.com/Biajin-PKU/frozen-rater-drift)]

- [Twice-Told Critiques: Claim-Level Homogenization of Peer Review in the LLM Era](https://arxiv.org/abs/2611.26286)

- [When Reviews Gate Access: Collusion, Sabotage and the Scale of Peer Review in the AI Submission Surge](https://arxiv.org/abs/2611.19054)

- [Winning Reviews, Losing Discovery? The Co-Evolutionary Game of AI Research and Peer Review](https://arxiv.org/abs/2611.10791)

- [When AI Reviews Train AI Reviewers: Scientific-Judgment Collapse and Mitigation](https://arxiv.org/abs/2609.20942)

- [Buying the Right to Monitor:Editorial Design in AI-Assisted Peer Review](https://arxiv.org/abs/2604.23645)

- [Are we still able to recognize pearls? Machine-driven peer review and the risk to creativity: An explainable RAG-XAI detection framework with markers extraction](https://arxiv.org/abs/2604.07964)

---

## 📜 Policies & Guidelines

_Current and recent policies on what reviewers may do with AI, by venue and edition. Policies change often: each entry gives its edition or the date it was last checked, and the linked policy is authoritative on confidentiality, permitted tasks and disclosure._

### Conferences

- [ICML 2027 LLM Policy](https://icml.cc/Conferences/2027/LLM-Policy) (2027 edition)
    [[announcement](https://blog.icml.cc/2026/11/24/new-peer-review-policies-for-icml-2027/)]
    _Privacy-compliant LLMs may answer clarifying questions, help find related work and polish a reviewer's own text; paper summaries, evaluative judgments and review outlines are prohibited._

- [ICML 2026 Policy for LLM use in reviewing](https://icml.cc/Conferences/2026/LLM-Policy) (2026 edition)
    _Policy A bans all LLM use; Policy B allows privacy-compliant LLMs for understanding papers and polishing reviews._

- [ICLR 2027 policy on LLM use for reviews and meta-reviews](https://iclr.cc/Conferences/2027/AIPolicyForReviewers) (2027 edition)
    _Reviewers must disclose AI use; if an LLM generates or edits any part of a review or meta-review, they must provide their original self-written assessment and any LLM interactions._

- [Policies on LLM Usage at ICLR 2026](https://blog.iclr.cc/2025/08/26/policies-on-large-language-model-usage-at-iclr-2026/) (2025-08-26)
    _Requires disclosure of LLM use by authors and reviewers; hidden prompt injection is treated as collusion._

- [NeurIPS 2026 Main Track Handbook](https://neurips.cc/Conferences/2026/MainTrackHandbook) (2026 edition)
    _Reviewers may use only the sanctioned LLM inside OpenReview, and only on papers where it is allowed._

- [NeurIPS 2025 Policy on the Use of LLMs](https://neurips.cc/Conferences/2025/LLM) (2025 edition)
    _Reviewers must not share submissions with any LLM._

- [AAAI-27 Main Technical Track Call](https://aaai.org/conference/aaai/aaai-27/main-technical-track-call/) (2027 edition)
    _Continues the labelled AI supplementary first-stage review; prompt injection in submissions is punishable._

- [CVPR 2027 Reviewer Guidelines](https://cvpr.thecvf.com/Conferences/2027/ReviewerGuidelines) (2027 edition)
    [[2026 edition](https://cvpr.thecvf.com/Conferences/2026/ReviewerGuidelines)]
    _Only the official optional LLM assistant in OpenReview may be given paper or review content. Other LLMs are prohibited, except for background research or short-phrase clarity checks that share no such content, and LLM-based grammar checkers._

- [ACL Rolling Review Reviewer Guidelines](https://aclrollingreview.org/reviewerguidelines) (updated for the 2026-10 cycle)
    _AI may paraphrase a review but not draft it; no uploads to non-private tools; reviewers should report hidden prompts._

### Publishers & Journals

- [Elsevier: Generative AI policies for journals](https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals) (updated 2026-06)
    [[blog](https://www.elsevier.com/connect/using-ai-in-peer-review-with-confidence)]
    _Reviewers must not upload a submitted manuscript, or any information from it, into any AI tool, private ones included. Private AI tools may support report language, structure or background literature search; use must be disclosed in the report, except basic spelling, grammar and punctuation checks._

- [Nature Portfolio: Artificial Intelligence editorial policy](https://www.nature.com/nature-portfolio/editorial-policies/ai) (checked 2026-11)
    _Asks peer reviewers not to upload manuscripts into generative AI tools and to declare any AI support._

- [Wiley: AI guidelines for researchers, editors and reviewers](https://newsroom.wiley.com/press-releases/press-release-details/2025/New-Wiley-Guidelines-Give-Researchers-Clear-Path-Forward-in-Responsible-AI-Use/default.aspx) (2025-10-28)
    _Prohibits uploading unpublished manuscripts to AI tools._

- [Taylor & Francis: AI Policy](https://taylorandfrancis.com/our-policies/ai-policy/) (checked 2026-11)
    _Reviewers must not use AI to generate review reports, or upload unpublished manuscripts or proposals — including associated files, images or information — into generative AI tools; improving review language is allowed._

- [JAMA Network: Guidance for Authors, Peer Reviewers, and Editors on Use of AI, Language Models, and Chatbots](https://jamanetwork.com/journals/jama/fullarticle/2807956) (2023-07-27)
    _Reviewers may not enter manuscript or review text into chatbots; permitted use must be disclosed._

- [American Physical Society: Appropriate Use of AI Tools](https://journals.aps.org/authors/appropriate-use-ai-tools) (checked 2026-11)
    [[announcement](https://www.aps.org/about/news/2026/06/releases-updated-ai-policy-journals)]
    _Reviewers may use AI to assist their own assessment under confidentiality and tool-terms conditions; drafting or editing beyond light edits must be disclosed to the editor._

- [Frontiers: AIRA Review Guide reviewer guidelines](https://www.frontiersin.org/guidelines/aira-review-guide-reviewers) (checked 2026-11)
    _Reviewers may query the in-platform assistant about a manuscript; use must be declared and output not pasted into reports._

### Funders

- [NIH: Use of Generative AI Technologies Is Prohibited for the NIH Peer Review Process (NOT-OD-23-149)](https://grants.nih.gov/grants/guide/notice-files/NOT-OD-23-149.html) (2023-06-23)
    _Bars reviewers from using generative AI to analyse applications or formulate critiques._

- [NSF: Use of Generative AI Technology in the NSF Merit Review Process](https://www.nsf.gov/news/notice-to-the-research-community-on-ai) (2023-12-14)
    _Reviewers may not upload proposal or review content to non-approved generative AI tools._

- [ERC: limits on AI use in grant evaluation](https://erc.europa.eu/news-events/news/erc-clarifies-limits-ai-use-grant-evaluation) (2026-03-24)
    _Reviewers cannot use AI to summarise, judge or draft; language polishing is allowed without proposal content._

- [UKRI: Use of generative AI in application preparation and assessment](https://www.ukri.org/publications/generative-artificial-intelligence-in-application-and-assessment-policy/use-of-generative-artificial-intelligence-in-application-preparation-and-assessment/) (2024-09-23)
    _Assessors may use generative AI only for language refinement and must never enter application content._

### Cross-Publisher Bodies

- [ICMJE Recommendations: Use of AI by Reviewers](https://www.icmje.org/recommendations/browse/artificial-intelligence/ai-use-by-reviewers.html) (2026-01 update)
    [[announcement](https://icmje.acponline.org/news-and-editorials/updated_recommendations_jan2026.html)]
    _Reviewers must follow the journal's AI policy or ask permission first, keep the manuscript confidential, disclose AI use, and check that AI output is appropriate and valid._

- [WAME: Chatbots, Generative AI, and Scholarly Manuscripts](https://www.wame.org/pdf/Chatbots-Generative-AI-and-Scholarly-Manuscripts.pdf) (revised 2023-05-31)
    _Recommendations from the World Association of Medical Editors on chatbot use in scholarly publishing._

- [COPE: Artificial intelligence (AI) in decision making](https://publicationethics.org/guidance/discussion-document/artificial-intelligence-ai-decision-making) (discussion document)
    _Ethics discussion of AI tools in editorial decision making._

- [EASE: Recommendations on the Use of AI in Scholarly Communication](https://ease.org.uk/2024/09/recommendations-on-the-use-of-ai-in-scholarly-communication/) (2024-09)
    _Journals should state whether reviewers may use AI._

### Studies of Policies

- [Artificial Intelligence (AI) guidance for authors, peer reviewers, and editors: A content analysis of journal policies](https://doi.org/10.1080/08989621.2026.2632083) (Accountability in Research 2026)
    _64% of sampled journals gave no AI guidance for reviewers or editors._

- [Responsible use of large language models in manuscript authorship, peer review, and editorial processes: a Delphi consensus among editors-in-chief of anaesthesia and pain medicine journals (RULE-AP)](https://doi.org/10.1016/j.bja.2026.01.029) (British Journal of Anaesthesia 2026)
    _Editors' consensus that LLMs must not be used for editorial decisions or peer-review reports._

- [A Cross-Disciplinary Analysis of AI Policies in Academic Peer Review](https://doi.org/10.1002/leap.2035) (Learned Publishing 2025)
    _Analyses the AI policies of 439 high- and 363 middle-impact-factor journals; humanities and social sciences are more lenient._

- [Use of Artificial Intelligence in Peer Review Among Top 100 Medical Journals](https://doi.org/10.1001/jamanetworkopen.2024.48609) (JAMA Network Open 2024)
    _78 of 100 journals had guidance; 59% of those prohibited AI in peer review and 91% banned manuscript uploads._

---

## 🔭 Peer Review Foundations

_Selected meta-research on human peer review that AI-review work builds on and is measured against: consistency, review-quality measurement, incentives, and bias._

#### 🗓️ 2026

- [The Review Lottery: Benchmarking an Observational Estimator of Peer-Review Noise (ICLR 2017-2025)](https://arxiv.org/abs/2610.06591)

- [Demanding peer review is associated with higher impact in published science](https://arxiv.org/abs/2604.14047)

#### 🗓️ 2024

- [The ICML 2023 Ranking Experiment: Examining Author Self-Assessment in ML/AI Peer Review](https://arxiv.org/abs/2408.13430)

#### 🗓️ 2023

- [Peer Reviews of Peer Reviews: A Randomized Controlled Trial and Other Experiments](https://arxiv.org/abs/2311.09497) (PLOS ONE 2025)
    [[published](https://doi.org/10.1371/journal.pone.0320444)]
    _NeurIPS 2022 randomized trial: artificially lengthened reviews are rated as higher quality, documenting biases in how reviews themselves are judged._

- [Has the Machine Learning Review Process Become More Arbitrary as the Field Has Grown? The NeurIPS 2021 Consistency Experiment](https://arxiv.org/abs/2306.03262)

#### 🗓️ 2022

- [Nobel and novice: Author prominence affects peer review](https://doi.org/10.1073/pnas.2205779119) (PNAS 2022)
    _The same paper was rejected far less often under a Nobel laureate's name than under a novice's._

- [How do Authors' Perceptions of their Papers Compare with Co-authors' Perceptions and Peer-review Decisions?](https://arxiv.org/abs/2211.12966)

#### 🗓️ 2021

- **[Inconsistency in Conference Peer Review: Revisiting the 2014 NeurIPS Experiment](https://arxiv.org/abs/2109.09774)**
    [[code](https://github.com/lawrennd/neurips2014)]

- [A billion-dollar donation: estimating the cost of researchers' time spent on peer review](https://doi.org/10.1186/s41073-021-00118-2) (Research Integrity and Peer Review 2021)

- [You Are the Best Reviewer of Your Own Papers: An Owner-Assisted Scoring Mechanism](https://arxiv.org/abs/2110.14802)

- [What Have We Learned from OpenReview?](https://arxiv.org/abs/2103.05885)

#### 🗓️ 2020

- [Are Referees and Editors in Economics Gender Neutral?](https://academic.oup.com/qje/article-abstract/135/1/269/5614978) (Quarterly Journal of Economics 2020)

- [A Large Scale Randomized Controlled Trial on Herding in Peer-Review Discussions](https://arxiv.org/abs/2011.15083)

- [Prior and Prejudice: The Novice Reviewers' Bias against Resubmissions in Conference Peer Review](https://arxiv.org/abs/2011.14646)

#### 🗓️ 2018

- [Low agreement among reviewers evaluating the same NIH grant applications](https://doi.org/10.1073/pnas.1714379115) (PNAS 2018)

#### 🗓️ 2017

- [Reviewer bias in single- versus double-blind peer review](https://doi.org/10.1073/pnas.1707323114) (PNAS 2017)
    _WSDM 2017 experiment: single-blind reviewers favoured famous authors and top institutions._

#### 🗓️ 2014

- [The NIPS experiment](https://blog.mrtz.org/2014/12/15/the-nips-experiment.html) (blog post)
    _Contemporaneous account of the 2014 experiment that sent a tenth of submissions to two independent committees._

- [What Policies Increase Prosocial Behavior? An Experiment with Referees at the Journal of Public Economics](https://doi.org/10.1257/jep.28.3.169) (Journal of Economic Perspectives 2014)
    _Randomized experiment with referees: shorter deadlines and cash incentives cut turnaround times._

#### 🗓️ 2010

- [A Reliability-Generalization Study of Journal Peer Reviews: A Multilevel Meta-Analysis of Inter-Rater Reliability and Its Determinants](https://doi.org/10.1371/journal.pone.0014331) (PLOS ONE 2010)
    _Meta-analysis of 48 studies finding low inter-rater reliability in journal peer review._

#### 🗓️ 2008

- [What errors do peer reviewers detect, and does training improve their ability to detect them?](https://pmc.ncbi.nlm.nih.gov/articles/PMC2586872/) (Journal of the Royal Society of Medicine 2008)
    _Human baseline for planted-error studies._

#### 🗓️ 2004

- [Effects of training on quality of peer review: randomised controlled trial](https://doi.org/10.1136/bmj.38023.700775.ae) (BMJ 2004)

#### 🗓️ 2002

- [Author Perception of Peer Review: Impact of Review Quality and Acceptance on Satisfaction](https://doi.org/10.1001/jama.287.21.2790) (JAMA 2002)
    _Survey of corresponding authors relating satisfaction with peer review to acceptance and to editor-rated review quality._

#### 🗓️ 1999

- [Development of the Review Quality Instrument (RQI) for Assessing Peer Reviews of Manuscripts](https://pubmed.ncbi.nlm.nih.gov/10391655/) (Journal of Clinical Epidemiology 1999)
    _The instrument many medical peer-review trials used to score review quality._

#### 🗓️ 1997

- [Nepotism and sexism in peer-review](https://www.nature.com/articles/387341a0) (Nature 1997)

#### 🗓️ 1982

- [Peer-review practices of psychological journals: The fate of published articles, submitted again](https://doi.org/10.1017/s0140525x00011183) (Behavioral and Brain Sciences 1982)

---

## 👥 Workshops & Events

#### 🗓️ 2026

- [NeurIPS 2026](https://neurips.cc/Conferences/2026): [Workshop on AI-Native Academia: Authorship, Peer Review, and Conference Governance under AI](https://ai-native-academia.github.io/)
- [NeurIPS 2026](https://neurips.cc/Conferences/2026): [Workshop on AI for Meta-Science: Scaling and Organizing Science in the Age of AI Scientists](https://ai4metascience.org)
- [XSci Open Review Competition (XORC) 2026](https://xsci.com/xorc-2026/introduction) †
  [[rules](https://xsci.com/xorc-2026/full-rules)]
  _Entries 2026-09-25 to 2026-11-30: entered preprints receive AI review and a selection receives funded expert review. Maintainer-affiliated._
- [IJCNLP-AACL 2026: Fourth Workshop on Artificial Intelligence for Scientific Publications (WASP)](https://ui.adsabs.harvard.edu/WIESP/2026/)
- [FORRT AI in Metascience Online Conference](https://forrt.org/ai-metascience/)
- [Peer Review Week 2026: "Peer Review Capacity: Volume, Speed and Quality"](https://scholarlykitchen.sspnet.org/2026/04/20/can-peer-review-keep-up-announcing-the-theme-for-peer-review-week-2026/)
- [EASE Summer Symposium satellite event: The Quality of AI Peer Review Reports](https://ease.org.uk/event/summer-symposium-satellite-event-the-quality-of-ai-peer-review-reports/)

#### 🗓️ 2025

- [Agents4Science 2025: Open Conference of AI Agents for Science](https://agents4science.stanford.edu)
  [[paper](https://arxiv.org/abs/2511.15534)]
- [10th International Congress on Peer Review and Scientific Publication](https://peerreviewcongress.org/)
- [Peer Review Week 2025: "Rethinking Peer Review in the AI Era"](https://scholarlykitchen.sspnet.org/2025/06/10/rethinking-peer-review-in-the-ai-era-announcing-the-theme-for-peer-review-week-2025/)
- [ACL 2025: Fifth Workshop on Scholarly Document Processing (SDP)](https://aclanthology.org/volumes/2025.sdp-1/)

---

## 📑 Citation

To cite this collection, use the metadata in [`CITATION.cff`](CITATION.cff) (GitHub's "Cite this repository" button), or:

```bibtex
@misc{zhang2026awesomeai4review,
        author = {Zhang, Dell},
        title = {Awesome {AI4Review}: Curated Systems, Benchmarks, and Papers on {AI} for Scholarly Peer Review},
        year = {2026},
        howpublished = {\url{https://github.com/OxSci-AI/awesome-ai4review}}
}
```

---

<!-- Star History: uncomment this block once the repository has stars and the weekly
     "Star-history chart" workflow has committed the two SVGs under assets/.

## Star History

<a href="https://github.com/OxSci-AI/awesome-ai4review/stargazers"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/star-history-dark.svg">
  <img alt="Star history chart of OxSci-AI/awesome-ai4review" src="assets/star-history-light.svg">
</picture></a>

<sub>Regenerated weekly by [a scheduled workflow](.github/workflows/star-history.yml).</sub>

---
-->

<div align="center">

Maintained by [XSci](https://xsci.com/).

</div>

<div align="center" style="margin-top: 10px;">
    <a href="https://xsci.com/"><img src="assets/xsci.png" alt="XSci Logo" width="180px" /></a>
</div>

<p align="right"><a href="#readme-top">↑ Back to top</a></p>

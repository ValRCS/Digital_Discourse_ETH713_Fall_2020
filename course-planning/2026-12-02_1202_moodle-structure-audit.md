# DE0823 Digital Discourse Studies — Moodle structure audit

- **Baseline:** 2026-12-02, 12:02 EET (Europe/Riga, UTC+02:00; time of source extract)
- **Academic year:** 2026/2027
- **Current course code:** DE0823
- **Legacy code:** ETH713 (retained in repository name)
- **Status:** As-is inventory and preliminary modernization findings; not an approved revised syllabus.
- **Source:** Lecturer-supplied Moodle/ORTUS section and activity inventory, 2 December 2026.

## 1. Course organization

The course has two complementary components:

| Component | Lecturer | Current Moodle topics |
| --- | --- | --- |
| Theoretical, methodological and critical discourse studies | Dr. Tatjana Menise | I–VIII |
| Python and computational discourse analysis | Valdis Saulespurens | 9–15 |

The technical component begins on 28 October 2026. Preserve seven principal technical lectures plus an eighth project-oriented unit, consistent with the direction of the interactive materials. The eighth technical unit does not yet have a separate section in the supplied Moodle inventory.

The first component supplies the theoretical and research-methodological foundation; the second develops computational skills for acquiring, processing, analyzing and interpreting digital discourse.

## 2. General Moodle section

| Resource/activity | Purpose or current state |
| --- | --- |
| JOIN 2nd Part Weeks 9–14 | Microsoft Teams joining instructions; range does not include Topic 15 |
| General — DE0823_Digital_Discourse_O365G | Teams environment; students request admission using their edu.rtu.lv account. The supplied instructions distinguish institutional participation from external-account viewing. |
| NEW THIS YEAR: Interactive learning pages by topic | [Interactive course website](https://valrcs.github.io/Digital_Discourse_ETH713_Fall_2020/) |
| Presentations based on non-participatory observation of discursive practices | Assignment, visible groups |
| GitHub Code repository for 2nd part | [Course repository](https://github.com/ValRCS/Digital_Discourse_ETH713_Fall_2020) |
| Final Paper | Assignment, visible groups |

### Assessment dates

All dates are from the supplied Moodle extract; times are presumed Riga local time.

| Assignment | Opens | Deadline |
| --- | --- | --- |
| Presentations based on non-participatory observation of discursive practices | 2026-10-10 00:00 | 2026-10-21 23:59 |
| Final Paper | 2026-12-20 00:00 | 2027-01-10 23:59 |

No changes to assignment dates, requirements or assessment policy are proposed here.

## 3. Part I — Dr. Tatjana Menise

The original Moodle numbering and dates are preserved, including the nonchronological ordering of VI and VII.

| Topic | Date (2026) | Title | Listed resources |
| --- | --- | --- | --- |
| I | 2 Sep | Introduction: DA and Its Classic Methods | Trappes-Lomax (2004), DA; Lecture I 2026 |
| II | 9 Sep | Communication and Digitalisation | Androutsopoulos (2011), From Variation to Heteroglossia; Lecture II 2026 |
| III | 16 Sep | Methodological Tips and Final Project | Methodological Tips and Final Project 2026 |
| IV | 23 Sep | Critical Discourse Analysis | Van Dijk CDA (2015); Lecture IV; Vaandering and Reimer (2021), Relational Critical Discourse Analysis |
| V | 30 Sep | Information Warfare | Transmedia and Islamic State; Platform Governance and Global Geopolitics; V Information Warfare 2026 |
| VI | 14 Oct | Multimodal DA | Lemke (2012), Focal Questions; Johansson (2019), Digital and Written Quotations in a News Text; VIII. MMDA; Binns (2026), a media-materialist method for interpreting generative AI images |
| VII | 7 Oct | Presentations | Student presentations |
| VIII | 21 Oct | Presentations | Student presentations; Final Project Guidelines |

The inclusion of a 2026 reading about generative AI images offers a possible conceptual bridge to the technical component. This audit does not propose changes to the colleague's teaching materials.

## 4. Part II — Technical component

### 4.1. Numbering and mapping

Technical week numbers are relative to the Python component, not overall academic weeks. The table maps the supplied Moodle sections to the intended eight-unit technical progression; it does not assert that every current interactive page has identical scope or title.

| Technical week | Moodle topic | Current Moodle title | Proposed canonical working title |
| --- | --- | --- | --- |
| 1 | 9 | Introduction to Python based Jupyter Notebooks | Python and Jupyter Notebooks |
| 2 | 10 | Basics of Python in Jupyter Notebooks | Python Programming Fundamentals |
| 3 | 11 | Processing Words | Computational Text Processing |
| 4 | 12 | JSON, web APIs | JSON and Web APIs |
| 5 | 13 | Web Scraping Resources | Web Scraping |
| 6 | 14 | Data Analysis with Pandas | Data Analysis with Pandas |
| 7 | 15 | Future of Digital Discourse Analysis | AI, Machine Learning and Digital Discourse Analysis |
| 8 | Proposed 16, not currently separate | — | Computational Discourse Analysis Project |

**Scheduling caution:** Topic 9 explicitly states 28 October. Topic 12 explicitly assigns a recording for 11 November 2026. The prior teaching discussion places word counting before JSON APIs and web scraping on 25 November, with a holiday interruption on 18 November. The exact dates and delivery modes of the remaining topics require reconciliation with the actual teaching calendar; do not infer a one-to-one mapping from topic numbers to Wednesdays.

### 4.2. Week 1 / Topic 9 — Introduction to Python-based Jupyter Notebooks

- How Computers and Python Work — file and presentation.
- QUIZ — Python Jupyter Notebooks.
- Survey about speed of this lecture.
- Week 9 — 2022 — Live VIDEO lecture.

Purpose: computational literacy, Python execution and notebook workflow.

### 4.3. Week 2 / Topic 10 — Python fundamentals

- Google Colab — Jupyter Notebooks in Python Introduction (Moodle page).
- QUIZ — Python basics.
- Survey about speed of this lecture.
- Python learning resources (Moodle page).
- 11 October 2021 — LIVE Video Recording.
- 9 November 2022 — VIDEO — Python Basics, string methods.

Supplementary references as listed: Python Tutorial (original Moodle label refers to Python 3.10.0), Python for Everybody, Automate the Boring Stuff with Python, Python Cheatsheet, Real Python Jupyter Notebook Introduction and Anaconda Individual Edition.

Purpose: acquire enough Python programming competence to work with textual data.

### 4.4. Week 3 / Topic 11 — Processing words

- [Google Colab — Counting Words, 2026 notebook](https://colab.research.google.com/github/ValRCS/Digital_Discourse_ETH713_Fall_2020/blob/main/TextProcessing/CountingWords_2026.ipynb).
- QUIZ — Counting Words.
- Survey about speed of this lecture.
- Python data, loops and ifs VIDEOS (Moodle page).
- Counting Words — VIDEO for 17 November 2021 lecture.
- 16 November 2022 — VIDEO — Reading Writing Files, Cleaning Text, Word Frequencies.

Purpose: transition from programming fundamentals to practical text cleaning, tokenization and word-frequency analysis. Moodle already explicitly links the updated 2026 counting-words notebook.

### 4.5. Week 4 / Topic 12 — JSON and web APIs

- 23 November 2022 — VIDEO — JSON API data retrieval and analysis, explicitly assigned for 11 November 2026.
- JSON APIs — interactive Google Colab notebook.
- Survey about speed of this lecture.
- QUIZ — JSON.
- 25 November 2020 — Older JSON live video (hidden from students).
- 24 November 2021 — LIVE Video (hidden from students).

Purpose: structured data representation, API retrieval and conversion to Python data structures. Recent notebook modernization emphasizes JSON text versus Python objects, parsing, serialization, deserialization and type correspondence.

### 4.6. Week 5 / Topic 13 — Web scraping

- Survey about speed of this lecture.
- QUIZ — Web Scraping.
- Web Scraping — Google Colab.
- Web Scraping — Apartments — Google Colab.
- Web Scraping Apartments — 2 December 2020 (Moodle page).
- 30 November 2022 — VIDEO — Web Scraping.

Purpose: collecting web data without relying exclusively on structured APIs. The interactive material development has included HTML/CSS refreshers, selectors, Beautiful Soup and optional material on JavaScript-driven sites and Selenium.

### 4.7. Week 6 / Topic 14 — Data analysis with Pandas

- Pandas Getting Started Tutorials.
- Google Colab — How news organizations report climate change.
- European Open Data Portal.
- Google Dataset Search.
- Kaggle Datasets.
- Data Journalism Notebooks.
- Survey about speed of this lecture.
- QUIZ — Pandas for Data Analysis.
- 7 December 2022 — VIDEO — Pandas Data Analysis Journalism on Climate Change.

Purpose: tabular data, filtering, aggregation, exploratory analysis and interpretation in a domain-relevant data journalism context.

### 4.8. Week 7 / Topic 15 — Future of Digital Discourse Analysis

- Google Colab — OpenAI — sentiment analysis.
- Open AI.
- Machine Learning Cheat Sheet.
- Survey about speed of this lecture.
- QUIZ — Machine Learning Basics.
- 14 December 2022 — VIDEO — Trends, ML, OpenAI, Sentiment Analysis.

Purpose: introduce ML, NLP and automated analysis of discourse. This is the highest-priority conceptual modernization area: the listed materials originated around the early widespread adoption of LLMs. The revised unit should retain foundational ML and sentiment analysis while developing contemporary AI-assisted research methods.

### 4.9. Week 8 — Course project (intended)

No separate Moodle topic is present in the source inventory. Project guidance currently appears in the general Final Paper assignment, Topic III methodology materials and Topic VIII Final Project Guidelines. The interactive materials provide a basis for a dedicated eighth technical unit.

Purpose: integrate skills from the preceding seven technical units in an independent research workflow, rather than introduce another major technology. A project unit should complement, not replace or unilaterally change, the formal Final Paper requirements.

## 5. Assessment and feedback inventory

The supplied technical sections list seven Moodle quizzes and seven lecture-speed surveys, one of each for Topics 9–15.

| Week | Quiz |
| --- | --- |
| 1 | Python Jupyter Notebooks |
| 2 | Python basics |
| 3 | Counting Words |
| 4 | JSON |
| 5 | Web Scraping |
| 6 | Pandas for Data Analysis |
| 7 | Machine Learning Basics |
| 8 | None separately listed |

Preserve the consistent formative-assessment and feedback structure. Review question banks for currency, accuracy and alignment with learning objectives in a later pass. The source does not establish grading weights or whether particular quizzes are summative.

## 6. Pedagogical progression

1. Computational literacy — computers, Python and notebooks.
2. Programming fundamentals — data types, control flow and strings.
3. Text processing — cleaning, tokenization and frequencies.
4. Structured data acquisition — JSON and web APIs.
5. Web data acquisition — HTML and scraping.
6. Exploratory data analysis — Pandas and quantitative interpretation.
7. AI-assisted analysis — ML, NLP, sentiment analysis and LLMs.
8. Research integration — course project.

The broad progression is pedagogically sound and should be retained. Modernize the technical delivery, not the entire course architecture.

## 7. Preliminary structural audit

| Issue | Priority | Finding |
| --- | --- | --- |
| AI and LLM coverage | High | Topic 15 references 2022-era material; update methods, examples, dependencies and assessment. |
| Interactive page integration | High | General website link exists; individual topic-level links are not evident in the extract. |
| Dedicated project unit | High | No separate technical Week 8 section; align with existing interactive project material. |
| Notebook version management | High | Updated and historical materials coexist; identify recommended current notebooks explicitly. |
| Numbering | Medium | Overall topic numbers and technical week numbers need an explicit crosswalk. |
| Recordings | Medium | Recordings from 2020–2022 remain prominent; retain useful historical material with clear labels, replace where warranted. |
| Quizzes | Medium | Review question banks against current content; preserve the one-per-topic structure. |
| External references | Medium | Review old Python version labels, resource names and links. |
| Teams banner | Low | Weeks 9–14 label is inconsistent with Topic 15; verify intended range. |
| Humanities ordering | Low | VI and VII are out of chronological order; consult the responsible lecturer before changing. |

## 8. Proposed platform responsibilities

| Platform | Primary responsibility |
| --- | --- |
| Moodle / ORTUS | Official course organization, schedules, instructions, assessments, submissions and feedback |
| GitHub Pages | Primary technical pedagogical resource: explanations, interactive visualizations, exercises, references and optional deeper sections |
| Google Colab / Jupyter | Executable demonstrations, practical work and reproducible experiments |
| GitHub repository | Version-controlled source, notebooks, code, datasets and development history |
| Microsoft Teams | Live teaching, discussion and recordings |

Avoid duplicating full technical content in Moodle. Maintain stable topic-level links to the interactive pages and recommended notebooks. Keep legacy resources as supplementary or archived materials when pedagogically useful.

## 9. Modernization direction

### Preserve

- The division of teaching responsibilities and existing theoretical foundations.
- Seven main technical lectures and a coherent project-oriented eighth unit.
- Progressive computational competence and domain-relevant examples.
- Existing Moodle assessment and feedback organization, subject to content review.

### Modernize

- Notebook content, dependencies, references and recording labels.
- Integration of interactive pages into each Moodle topic.
- AI, NLP and ML coverage, including contemporary LLM-based methods.
- Alignment among learning outcomes, interactive exercises, practical notebooks and quizzes.

### Introduce or strengthen

- A dedicated technical project section and explicit cross-platform topic mapping.
- Optional deeper sections for independent study.
- Modern AI-assisted analysis notebooks with reproducible examples and clear handling of API credentials (never publish credentials).
- Methodological validation, research ethics, limitations, privacy and reproducibility.
- Comparison of classical methods with LLM-assisted analysis rather than presenting LLMs as a universal replacement.

## 10. Follow-up work

- [ ] Inspect each interactive lesson and record its actual title, scope, URL and objectives against Moodle.
- [ ] Inventory recommended current notebooks and identify legacy versions; verify links and executable workflows.
- [ ] Reconcile the actual lecture schedule and topic numbering.
- [ ] Prioritize redesign of the AI/ML unit and its practical notebook(s).
- [ ] Align the eighth unit with existing Final Project Guidelines and Final Paper requirements.
- [ ] Review quiz questions, surveys, documentation links and recording relevance.
- [ ] Prepare topic-by-topic Moodle update text and links without duplicating complete interactive materials.

## 11. Scope and provenance

This is a dated baseline derived from the lecturer's supplied Moodle inventory, with preliminary pedagogical recommendations. It is not a live Moodle audit, a fresh verification of all repository lesson contents, or an official syllabus amendment. The underlying Moodle resources, question banks, link targets and exact schedule have not been independently verified. Proposed titles and Topic 16 are explicitly provisional. Direct authenticated Moodle activity links and unnecessary internal access details are omitted from this public repository planning document. No student records are included.

The document is stored outside the GitHub Pages publishing directory so it is not part of the student-facing site navigation. As the repository is public, this planning record is still publicly accessible through GitHub.

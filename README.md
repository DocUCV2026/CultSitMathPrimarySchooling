# Supplementary Repository

**Culturally Situated Mathematics Education in Primary Schooling: A Systematic Bibliometric Mapping (2017–2026)**

Velásquez-Pintado, M. N., & Hernández-Fernández, B. — Universidad César Vallejo, Perú.

This repository contains all data, scripts, and analysis outputs required to reproduce the systematic bibliometric mapping reported in the manuscript. The structure follows the PRISMA 2020 pipeline sequentially, so each step can be verified independently.

---

## Repository Structure

```
repository/
├── README.md
├── 01_search_strategy/          Search design and saturation testing
├── 02_raw_exports/              Original database exports (unmodified)
├── 03_deduplication/            Merge scripts and deduplication report
├── 04_screening/                LLM-assisted screening process
├── 05_analysis/                 Bibliometric analysis (all tools)
│   ├── bibliometrix/            R scripts and Bibliometrix outputs
│   ├── vosviewer/               VOSviewer map and network files
│   ├── citespace/               CiteSpace burst and cluster outputs
│   └── spectroscopy/            Reference Publication Year Spectroscopy
├── 06_thematic_synthesis/       LLM triangulated inductive analysis
└── 07_figures/                  All figures used in the manuscript
```

---

## Pipeline Overview

### Step 1 — Search Strategy (`01_search_strategy/`)

Tripartite Boolean intersection across three conceptual blocks:
- **Block 1**: Disciplinary domain (~37,000 initial hits)
- **Block 2**: Primary-level population (~4,400 hits)
- **Block 3**: Pedagogical constructs — RME, ethnomathematics, CRP (~1,400 hits)

Sensitivity analysis confirmed theoretical saturation: adding peripheral synonyms ("context-based learning", "place-based education", "challenge-based learning") increased retrieval from 564 to only 567 records (+0.5%).

| File | Description |
|------|-------------|
| `recoleccion.txt` | Full iterative search string development with hit counts |
| `propuestaRevision.txt` | Original review proposal and protocol |
| `estrategia.txt` | Search strategy analysis and saturation justification |
| `strategySearch.png` | Flowchart: Boolean blocks + saturation testing |

### Step 2 — Raw Database Exports (`02_raw_exports/`)

Original, unmodified exports from three databases. No date restriction; language limited to English.

| File | Source | Records |
|------|--------|---------|
| `scopus.ris` | Scopus | 367 |
| `wos.ris` | Web of Science | 50 |
| `eric1.nbib` + `eric2.nbib` | ERIC | 253 |
| **Total** | | **670** |

### Step 3 — Deduplication (`03_deduplication/`)

Two-phase deduplication: DOI matching (31 duplicates) + title-fuzzy similarity at 0.90 threshold (21 duplicates) = 52 removed. Result: 610 unique records with 100% core-field completeness.

| File | Description |
|------|-------------|
| `merge_sources.py` | Python script for parsing, quality filtering, and deduplication |
| `requirements.txt` | Python dependencies |
| `dedup_report.txt` | Full deduplication report with overlap statistics |
| `consolidado_merged.csv` | Output: 610 unique records (input to screening) |

### Step 4 — LLM-Assisted Screening (`04_screening/`)

Two-stage screening: (1) broad thematic relevance (610 abstracts), (2) PICO criteria evaluation (379 abstracts evaluated, 188 excluded with documented justification). Final corpus: 62 empirical articles.

| File | Description |
|------|-------------|
| `review_design_report.md` | Full screening protocol and decisions |
| `review_design_results.json` | Machine-readable screening outcomes |
| `coverage_selection.csv` | Article-level inclusion/exclusion decisions with justifications |
| `cache/` | Raw LLM screening responses (batch-level, for audit) |

### Step 5 — Bibliometric Analysis (`05_analysis/`)

Multi-software triangulation using four complementary tools.

#### 5a. Bibliometrix R (`bibliometrix/`)
| File | Description |
|------|-------------|
| `bibliometrix_analysis.R` | Complete R script: descriptive indicators, Lotka's/Bradford's Laws, thematic maps, Sankey diagrams |
| `bibliometrix_export.bib` | BibTeX export used as Bibliometrix input |
| `figures/` | All Bibliometrix-generated figures (PDF) |

#### 5b. VOSviewer (`vosviewer/`)
Map and network specification files for all analyses. Each analysis produces a `*_map.txt` (node attributes: id, label, coordinates, cluster, weights) and a `*_network.txt` (edge list with link strengths).

| Analysis | Items | Links | Clusters |
|----------|-------|-------|----------|
| Keyword co-occurrence | 61 | 198 | 5 |
| Author co-citation | 11 | 7 | 5 |
| Journal co-citation | 135 | 398 | 37 |
| Bibliographic coupling (documents) | 39 | 39 | 16 |
| Bibliographic coupling (countries) | 16 | 24 | 6 |
| Co-authorship (authors) | 165 | 286 | 44 |
| Co-authorship (countries) | 16 | 8 | 9 |
| Co-authorship (institutions) | 51 | 118 | 44 |

Additional files: `thesaurus_keywords.txt` (keyword harmonization), `corpus.txt` (VOSviewer input), `scores.txt` (publication year and citation scores).

#### 5c. CiteSpace (`citespace/`)
| File | Description |
|------|-------------|
| `citespace_data.json` | Full CiteSpace analysis data |
| `citespace_report.md` | Narrative report with modularity/silhouette metrics |
| `burst_keywords.png` | Keyword burst detection (Kleinberg algorithm) |
| `burst_journals.png` | Journal burst detection |
| `burst_references.png` | Reference burst detection |
| `cluster_network_light.png` | Co-citation cluster visualization |
| `cluster_timeline_network.png` | Timeline view of research fronts |

#### 5d. Reference Spectroscopy (`spectroscopy/`)
RPYS applied to 1,174 cited references (1953–2025).

| File | Description |
|------|-------------|
| `rpys_enhanced.png` | Deviation analysis visualization |
| `concept_lifecycle.png` | Concept emergence, peak, and decay |
| `concept_evolution_heatmap.png` | Temporal concept evolution |

### Step 6 — Thematic Synthesis (`06_thematic_synthesis/`)

Dual-model LLM inductive coding (DeepSeek-Chat V3 and Claude Sonnet 4.6) with grounding verification and triangulation.

| File | Description |
|------|-------------|
| `triangulation/` | Inter-model convergence analysis (Jaccard indices, structural alignment) |
| `inductive/` | Individual model coding outputs and grounding scores |

Grounding verification: DeepSeek-Chat 99% (1 flag/61 abstracts); Claude Sonnet 4.6 90% (9 flags).

### Step 7 — Figures (`07_figures/`)

All figures appearing in the manuscript, organized by analysis source.

---

## Key Metrics Summary

| Metric | Value |
|--------|-------|
| Records retrieved (3 databases) | 670 |
| Unique records after deduplication | 610 |
| Final included articles | 62 |
| Inclusion ratio | 10.2% |
| Unique authors | 191 |
| Countries represented | 16 |
| Sources (journals/proceedings) | 46 |
| Total citations | 583 |
| Corpus $h$-index | 12 |
| Unique author keywords | 331 |

---

## Software Versions

| Tool | Version | Purpose |
|------|---------|---------|
| Bibliometrix R | 4.x | Descriptive indicators, thematic mapping |
| VOSviewer | 1.6.20 | Network visualization, co-occurrence analysis |
| CiteSpace | 6.x | Burst detection, co-citation clustering |
| Python | 3.9+ | Data processing, deduplication, enrichment |
| DeepSeek-Chat | V3 | Inductive thematic coding (Model A) |
| Claude Sonnet | 4.6 | Inductive thematic coding (Model B) |

---

## Reproducibility Notes

1. **Search replication**: Execute the Boolean strings in `01_search_strategy/recoleccion.txt` against Scopus, WoS, and ERIC. Results may vary slightly due to database updates post-retrieval date.
2. **Deduplication**: Run `python 03_deduplication/merge_sources.py` with raw exports as input.
3. **Bibliometrix**: Source `05_analysis/bibliometrix/bibliometrix_analysis.R` in R with `bibliometrix_export.bib` as input.
4. **VOSviewer**: Import `corpus.txt` and `thesaurus_keywords.txt` into VOSviewer; map/network files reproduce all reported visualizations.
5. **CiteSpace**: Import `bibliometrix_export.bib`; parameters documented in `citespace_report.md`.

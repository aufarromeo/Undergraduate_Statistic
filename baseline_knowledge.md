# Project Baseline Knowledge Handover

This document summarizes the current status of the Quarto Statistics, Econometrics, and Machine Learning Handbook (`_quarto.yml`), the structural standards enforced across all 198 chapter files, the reference-mapping pipeline, and the verified build checks.

---

## 1. Project Overview & Architectural Guidelines
The project is a 5-part, 35-chapter **Quarto Book** (`type: book`, output directory `docs/`) bridging mathematical theory, manual worked calculations, and dual-language code in **R** and **Python**.

### Formatting & Design Constraints
* **Math-First Approach:** Every subchapter begins with theoretical intuition and formal LaTeX derivations/proofs before introducing software implementations.
* **Step-by-Step Manual Numerical Calculations:** Subchapters include explicit worked calculations evaluated by hand to verify formulas.
* **Interchangeable Language Tabs:** Side-by-side R (native `|>` pipes) and Python executable chunks inside:
  ```markdown
  ::: {.panel-tabset group="language"}
  ## R
  ```{r}
  # R Code
  ```
  ## Python
  ```{python}
  # Python Code
  ```
  :::
  ```
* **Environment Configuration:** Subchapters initialize the shared `andat` Conda environment once at the top via a hidden R chunk:
  ```r
  #| echo: false
  #| warning: false
  #| output: false
  library(reticulate)
  reticulate::use_condaenv('andat')
  ```
* **Unified Book Hierarchy:** Individual chapter `.qmd` files omit per-file YAML frontmatter and start directly with a single `# Title` H1 heading so `_quarto.yml` controls numbering and HTML/PDF rendering cleanly.
* **References:** Subchapters conclude with a `## References` section matching verified entries in `reference_catalog.md` and `book_structure_master.md`, consolidated in `references.qmd` and `references.bib`.

---

## 2. Current Project Status
* **Completeness:** All **198 chapter `.qmd` files** (spanning Chapters 01–35) plus `index.qmd`, `intro.qmd`, and `references.qmd` are linked cleanly in `_quarto.yml` (201 total render inputs, zero missing paths, zero unlinked `.qmd` files, zero legacy stubs).
* **Structural & Code Consistency:** Every chapter file has been verified to have zero conflicting YAML frontmatter, exactly one `# H1` heading, executable `{r}`/`{python}` fences, native `|>` pipes, balanced `:::` divs and `$$` display math blocks, and canonical `## References` sections.
* **Content Depth:** Thin intros and subchapters across Chapters 02, 03, 13, 21, 34, and 35 were expanded with full derivations, step-by-step manual numerical examples, and synchronized R/Python code.

---

## 3. Key Files in the Workspace
* [`_quarto.yml`](_quarto.yml): Master Quarto book configuration linking all 201 `.qmd` files (`index.qmd`, `intro.qmd`, Chapters 01–35, `references.qmd`) and `cover.png`.
* [`index.qmd`](index.qmd) & [`intro.qmd`](intro.qmd): Preface, pedagogical guide, full 35-chapter curriculum overview, software setup instructions, and author bio.
* [`references.qmd`](references.qmd) & [`references.bib`](references.bib): Master bibliography organized by Parts I–V alongside BibTeX records.
* [`book_structure_master.md`](book_structure_master.md): Master chapter/subchapter/reference mapping blueprint.
* [`reference_catalog.md`](reference_catalog.md): Centralized catalog extracted from the 54 reference textbook PDFs.
* [`task.md`](task.md) & [`memory.md`](memory.md): Checklist and detailed memory checkpoint of completed phases.

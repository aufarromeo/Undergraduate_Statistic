# Chapter Generation Command Reminder

Before writing or generating any chapter, strictly follow this checklist to ensure consistency and quality across the entire book:

## 1. Reference Check
- [ ] Check `book_structure_master.md` to identify the correct PDF or web reference assigned to the chapter.
- [ ] If a PDF is assigned, briefly review its table of contents or relevant sections to align the math and notation with the book.

## 2. Mathematical Foundation First
- [ ] Begin each `.qmd` file with the theoretical intuition and the raw mathematics (formulas).
- [ ] Explain *why* the method works before showing how to calculate it.
- [ ] Introduce manual, step-by-step calculations where appropriate to prove the math works.

## 3. R and Python Interchangeability
- [ ] Use `::: {.panel-tabset group="language"}` to create side-by-side R and Python implementations.
- [ ] R code should utilize standard packages (e.g., base R, `dplyr`, `survey`, `lme4`).
- [ ] Python code should utilize standard packages (e.g., `numpy`, `pandas`, `scipy`, `statsmodels`).
- [ ] Both R and Python chunks should solve the *exact same problem* or simulation so the reader can compare the outputs directly.

## 4. Environment Setup
- [ ] Ensure all `.qmd` files start with the `reticulate` conda environment setup so they compile correctly:
  ```r
  #| echo: false
  #| warning: false
  #| output: false
  library(reticulate)
  reticulate::use_condaenv('andat')
  ```

## 5. References Section
- [ ] Every subchapter must end with a `## References` section citing the specific books/links used.
- [ ] Do not assume references—pull them directly from the mapping in `book_structure_master.md`.

## 6. Update Tracking
- [ ] Update `task.md` to mark the subchapter as `[x]` upon completion.
- [ ] Ensure `_quarto.yml` contains the exact filepath of the newly created `.qmd` file.

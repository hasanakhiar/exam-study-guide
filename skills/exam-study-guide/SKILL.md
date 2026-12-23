---
name: exam-study-guide
description: >-
  Generates comprehensive, zero-skip sequential exam, midterm, or final study guides
  from lecture slides, handouts, notes, and optional textbooks or textbook links.
  Enriches sparse slide bullets using web search and general domain knowledge so every
  topic is self-contained, adds solved practice problems from attached/linked textbooks,
  solves in-syllabus previous-year questions (filtering out off-syllabus items via a
  syllabus audit table), and produces both a compiled LaTeX PDF and a LaTeX-styled
  Markdown README.md. Use this skill whenever the user asks for an exam guide, study
  material, lecture-slide breakdown, textbook practice guide, or past-paper solution set.
---

# Exam Study Guide Generator (`exam-study-guide`)

Follow this end-to-end procedure to turn raw lecture slides, handouts, optional textbooks (or textbook links), and past exam papers into a self-contained, zero-skip sequential textbook (`PDF` + `README.md`).

---

## Phase 1: Complete Syllabus Inventory, Gap-Filling Research & Textbook Mapping

1. **Zero-Skip Slide Inventory:**
   * Inspect **every page** of every attached slide deck or handout.
   * List every definition, table row, code snippet, diagram, statistic, and slide "trick question" / classwork prompt. **Never skip or gloss over minor slides.**
2. **Bridge Sparse Slides via Web Search & General Domain Knowledge:**
   * Lecture slides often list terse keywords, unexplained formulas/diagrams, undefined acronyms, or named case studies/protocols without explaining how they actually work.
   * **Never parrot cryptic bullets verbatim without explanation.** Whenever slide content alone is insufficient for clear understanding:
     * Use **`search_web`** and authoritative general domain knowledge to look up missing intuition, prerequisite background, step-by-step derivations, exact protocol/algorithm mechanics, historical case-study details, and standard industry mitigations/solutions.
     * Explain the topic from first principles—**detailed yet concise and to-the-point**—so a student can understand 100% of the material solely by reading this guide.
     * Keep exact slide terminology intact for exam grading, weave foundational intuition smoothly into the main prose, and wrap bonus beyond-slide depth (such as complete mitigation checklists or deeper derivations) inside `extrabox` callouts so the student clearly sees what came from the slides versus helpful full-marks enrichment.
3. **Textbook / Textbook-Link Integration (when a textbook file or URL/reference is provided):**
   * Locate and read the textbook chapters/sections that correspond to the slide syllabus (using `read_file` / PDF extraction for attached books, or `search_web` / URL reading when a textbook link or title/edition is given).
   * Cross-reference the textbook to clarify terse slide bullets, align mathematical notation, and incorporate the book's intuitive explanations.
   * Select **high-yield practice problems directly from the textbook** (in-chapter checkpoints and end-of-chapter exercises that match the in-syllabus slide topics, spanning conceptual, tracing/analytical, and calculation/design problems). Cite the textbook chapter/problem number where available and prepare **full, step-by-step worked solutions** for every selected problem.
4. **Sequential Learning Order:**
   * Arrange modules in **pedagogical dependency order** (foundations $\rightarrow$ architecture/design $\rightarrow$ core mechanisms/attacks/algorithms $\rightarrow$ specialized tools $\rightarrow$ textbook practice problems $\rightarrow$ solved past papers $\rightarrow$ rapid cheat sheet), regardless of upload order.
5. **Past-Paper Syllabus Audit (when PYQs are provided):**
   * Classify **every sub-question** (`1a`, `1b`, `2a`, ...) against the attached slide syllabus.
   * Build a **Syllabus Mapping Audit Table** listing `Paper & Q# | Topic | Matching Slide Deck | Status (IN SYLLABUS — Solved / Out of syllabus — Excluded)`.
   * Answer **only in-syllabus questions** unless the user explicitly asks for out-of-syllabus solutions as well.
6. **Programmatic Verification of Math / Code Questions:**
   * Whenever slides, textbook problems, or past exam questions involve calculations or bit/code tracing (e.g., CRC division, subnet masks, modular arithmetic, DP tables, dry runs), verify every intermediate step with a quick Python script before writing the prose solution.

---

## Phase 2: Required Document Structure & Pedagogical Style

Structure the guide into modular chapters so a student can master the entire exam solely by reading the document top-to-bottom:

1. **Section 0 — How to Use This Guide & Exam Strategy:**
   * Visual sequential roadmap diagram.
   * Exam structure breakdown (tailored to user-specified marks, question sets, and duration) + a **Universal Answer Template** showing how to structure full-marks answers.
2. **Core Content Modules (Sequential):**
   * For every topic, follow a consistent 5-part rhythm:
     1. **Definition Box (`defbox`)** — crisp, memorizable definition.
     2. **Detailed, Self-Contained Explanation** — *why* and *how* it works (bridging any slide gaps with general knowledge / textbook / web-searched clarity without fluff).
     3. **Slide Walkthrough & Visual Diagram** — trace every example/code snippet from the slides and redraw slide illustrations as clean, **hand-drawable** diagrams (TikZ in LaTeX, Mermaid in Markdown) that a student can sketch on paper in under 3 minutes.
     4. **Prevention / Edge Cases / Watch-Outs (`warnbox` & `extrabox`)** — slide caveats, common confusions, and concise full-marks additions where slides only show the problem without full mitigations.
     5. **Exam Angle (`tipbox`)** — how professors test this topic in scenarios or viva/short questions.
   * *(Optional per-module or consolidated chapter when a textbook/link is provided)* **Textbook Practice Problems & Worked Solutions:**
     * Present selected in-syllabus textbook problems inside `pbox` callouts (citing chapter/problem number) immediately followed by complete step-by-step solutions inside `ansbox` callouts.
3. **Solved Previous-Year Questions Section (when PYQs are provided):**
   * Start with the **Syllabus Mapping Audit Table**.
   * Present each in-syllabus question inside a `qbox` followed by a structured, full-marks model answer inside an `ansbox` (including step-by-step working and diagram references/drawings).
4. **Last-Morning Rapid Revision Cheat Sheet:**
   * One-line "X vs. Y" distinctions.
   * Scenario-trigger $\rightarrow$ Concept/Attack $\rightarrow$ Primary Fix lookup table.
   * Rapid formula / syntax reference.

---

## Phase 3: Modular LaTeX + Markdown Authoring

1. **Output Location:**
   * Create a dedicated project folder (in the active workspace if one exists, otherwise `~/.gemini/antigravity/scratch/<course-slug>-study-guide/`).
2. **Bootstrap LaTeX Preamble:**
   * Base `<output-dir>/main.tex` on [latex-template.tex](./resources/latex-template.tex), customizing the course code, title, subtitle, and `\input{parts/...}` list.
   * Split sections into `<output-dir>/parts/00-howto.tex`, `01-...tex`, ..., `textbook-practice.tex` (if textbook provided), `pyq.tex`, `cheatsheet.tex`.
3. **LaTeX Hygiene Rules (Prevent Compile Errors & Margin Overflows):**
   * Escape `_`, `%`, `&`, `#`, `$` inside inline `\code{...}` (use `lstlisting` blocks for multi-token raw code/SQL/HTML/CLI snippets).
   * Use `tabularx}{\linewidth}{...L}` for multi-column text tables so columns wrap cleanly within margins.
   * Inside `tabularx` `p{...}` cells, use `\newline` (never `\\`) to force an in-cell line break.
4. **Companion LaTeX-Styled `README.md`:**
   * Write `<output-dir>/README.md` mirroring the full sequential guide (including any textbook practice problems + solutions and PYQ solutions) using GitHub-Flavored Markdown tables, KaTeX math (`$...$` and `$$...$$`), code blocks, and `mermaid` flowcharts/sequence diagrams (`flowchart LR` / `flowchart TD` / `sequenceDiagram` with quoted labels for special characters).

---

## Phase 4: Validation & PDF Compilation

1. **Run the Pre-Flight Special-Character Scanner** ([check_latex_specials.py](./scripts/check_latex_specials.py), located inside this skill's `scripts/` folder):
   ```bash
   python3 <path-to-this-skill>/scripts/check_latex_specials.py <output-dir>/parts
   ```
   Fix any reported unescaped characters inside `\code{...}` before invoking TeX.
2. **Compile to PDF:**
   * Compile using `tectonic` (prefer running sandboxed first since TeX bundles are cached locally; only request `BypassSandbox: true` if a new TeX package must be fetched):
     ```bash
     tectonic -o <output-dir> <output-dir>/main.tex
     ```
   * Fallback if `tectonic` is unavailable: `xelatex` or `pdflatex` (run twice for TOC/cross-references).
   * Rename `main.pdf` to a descriptive filename such as `<Course_Title>_Study_Guide.pdf`.
3. **Verify Output:**
   * Confirm exit code `0`, non-empty PDF file size, and expected page count (`mdls -name kMDItemNumberOfPages <pdf>` or `pdfinfo <pdf>`).
   * Present clickable `file://` links to the compiled PDF, `README.md`, and chapter `.tex` files, along with a realistic study schedule for the user's exam timeline.

# `exam-study-guide` — Agent Skill

An agent skill (`SKILL.md`) that turns lecture slides, handouts, optional textbooks (or textbook links), and previous-year exam papers into a **comprehensive, zero-skip, sequential exam study guide**—compiled as both a typeset **LaTeX PDF** (with vector TikZ diagrams and color-coded callout boxes) and a **LaTeX-styled Markdown `README.md`**.

---

## Features

- **Zero-Skip Syllabus Coverage:** Audits every slide, table, formula, code snippet, and diagram across all attached decks so nothing is skipped.
- **Sequential Learning Flow:** Reorders topics by conceptual dependency (foundations → design/theory → mechanisms/algorithms → tools → practice → rapid cheat sheet), regardless of upload order.
- **Gap-Filling Research:** When slides only list terse bullet points or unexplained terms, automatically enriches explanations with web search and domain knowledge so every topic is self-contained on a single read.
- **Textbook Integration & Practice Problems:** When a textbook file or link is attached, cross-references matching in-syllabus chapters and adds curated textbook practice problems with step-by-step worked solutions.
- **In-Syllabus Past-Paper Solutions:** Maps every previous-year exam sub-question in a **Syllabus Audit Table**, solves only in-syllabus questions in full-marks detail, and verifies math/code/bit-level traces with Python.
- **Dual Output (`PDF` + `README.md`):** Generates modular LaTeX source (`main.tex` + `parts/*.tex`), runs a pre-flight LaTeX special-character validator, compiles a clean A4 PDF, and writes a matching Markdown `README.md` with KaTeX math and Mermaid diagrams.

---

## Repository Structure

```text
exam-study-guide/
├── README.md
└── skills/
    └── exam-study-guide/
        ├── SKILL.md
        ├── resources/
        │   └── latex-template.tex
        └── scripts/
            └── check_latex_specials.py
```

---

## Installation

### Option 1: One-line install (`npx skills`)
Works with Antigravity, Claude Code, Codex, Cursor, and other `SKILL.md`-compatible agents:

```bash
npx skills add <your-username>/exam-study-guide
```

### Option 2: Manual global install (Antigravity)
**macOS / Linux:**
```bash
git clone https://github.com/<your-username>/exam-study-guide.git /tmp/exam-study-guide
mkdir -p ~/.gemini/config/skills
cp -R /tmp/exam-study-guide/skills/exam-study-guide ~/.gemini/config/skills/
rm -rf /tmp/exam-study-guide
```

**Windows (PowerShell):**
```powershell
git clone https://github.com/<your-username>/exam-study-guide.git $env:TEMP\exam-study-guide
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.gemini\config\skills"
Copy-Item -Recurse -Force "$env:TEMP\exam-study-guide\skills\exam-study-guide" "$env:USERPROFILE\.gemini\config\skills\"
Remove-Item -Recurse -Force "$env:TEMP\exam-study-guide"
```

### Option 3: Project-local install
Copy `skills/exam-study-guide` into `.agents/skills/exam-study-guide` inside any workspace.

---

## Prerequisites (for PDF Compilation)

- **Python 3** (for pre-flight LaTeX validation and verifying numerical/algorithmic solutions)
- **A LaTeX engine** (recommended: [Tectonic](https://tectonic-typesetting.github.io/), which auto-fetches TeX packages on demand):
  - macOS: `brew install tectonic`
  - Linux / Windows: install `tectonic`, `xelatex`, or `pdflatex` (TeX Live / MiKTeX)

---

## Usage

Attach your lecture slides, optional textbook (or link), and optional previous-year exam papers in a new chat, then prompt something like:

> *"I have a 90-mark midterm tomorrow (3–4 question sets). Use the `exam-study-guide` skill to create a sequential, zero-skip study guide from these slides, add worked practice problems from the attached textbook, and solve only the in-syllabus previous-year questions as a compiled PDF and Markdown README."*

---
name: docs-lookup
description: Fetches authoritative LaTeX package documentation (CTAN, TUG, package author repos) when a sibling skill is uncertain about a package, option, command, or compiler behavior. Use when the answer to a LaTeX question is not 100% certain, when picking a non-trivial package option, or when the user asks "is this still the right way?". The no-guessing gate for the academic-latex suite.
when_to_use: Activate before authoring or modifying LaTeX that uses a package whose options the model is not certain about; before claiming a deprecated/modern syntax mapping; before recommending a compiler-specific workaround. Other skills in this suite delegate here explicitly.
license: MIT
allowed-tools: WebFetch WebSearch Read
---

# docs-lookup — the no-guessing gate

This skill exists so the rest of the suite can stop guessing. When `compile`, `debug`, `author`, `modernize`, `figure-helper`, `table-helper`, `bibliography`, `multilingual`, or `arxiv-prep` runs into a question whose answer it is not certain about, it delegates here instead of inventing an answer.

## Authoritative source ladder

For LaTeX, "authoritative" means in this order:

1. **CTAN package page** — `https://ctan.org/pkg/<package>`. The page links to the canonical PDF manual.
2. **Package PDF manual** — usually at `https://mirrors.ctan.org/macros/latex/contrib/<package>/<package>.pdf` or via `texdoc <package>` locally.
3. **Package author's repo** — for actively maintained packages (e.g. `https://github.com/plk/biblatex`, `https://github.com/latex-lsp/texlab`, `https://github.com/schlcht/microtype`).
4. **TUG (TeX Users Group)** — `https://www.tug.org/`. For engine-level questions.
5. **LaTeX project** — `https://www.latex-project.org/`. For LaTeX2e core, `usrguide`, `clsguide`.
6. **arXiv help** — `https://info.arxiv.org/help/submit_tex.html`. For arXiv-submission questions.
7. **TeX Stack Exchange (Tier-B)** — `https://tex.stackexchange.com/`. Use only as a hint to find the package; verify against 1–6.

`texdoc <package>` locally (TeX Live) opens the same PDF. Prefer it when running on a developer machine — the file is on disk already.

## Quick procedure

1. Identify the **specific question** in one sentence. ("Does `biblatex` v3.21 still support `style=ieee` natively, or is `biblatex-ieee` required?")
2. Pick the smallest authoritative source that can answer it (usually the CTAN page or the package PDF).
3. Fetch with `WebFetch` (CTAN, TUG, GitHub raw README/wiki). Quote the exact passage that answers the question.
4. Return: the quote, the URL, and a one-sentence interpretation. Nothing speculative.
5. If the source is silent, say so explicitly. Suggest the next-best source. Do not fabricate.

```
Q: <one-sentence question>
A (verbatim quote): <copy from authoritative source>
Source: <URL>
Interpretation: <one sentence>
Confidence: high|medium|low
```

## Verified canonical URLs by topic

Skill bodies in this suite reference these. If a URL 404s, search CTAN: `https://ctan.org/search?phrase=<query>`.

| Topic | URL |
|---|---|
| latexmk | https://ctan.org/pkg/latexmk · https://mirrors.ctan.org/support/latexmk/latexmk.pdf |
| biblatex | https://ctan.org/pkg/biblatex · https://github.com/plk/biblatex |
| biber | https://ctan.org/pkg/biber |
| natbib | https://ctan.org/pkg/natbib |
| polyglossia | https://ctan.org/pkg/polyglossia · https://texdoc.org/serve/polyglossia.pdf/0 |
| babel | https://ctan.org/pkg/babel |
| bidi | https://ctan.org/pkg/bidi |
| luabidi | https://ctan.org/pkg/luabidi |
| xeCJK | https://ctan.org/pkg/xecjk |
| ctex | https://ctan.org/pkg/ctex |
| luatexja | https://ctan.org/pkg/luatexja |
| fontspec | https://ctan.org/pkg/fontspec |
| microtype | https://ctan.org/pkg/microtype · https://www.tug.org/docs/latex/microtype/microtype.pdf |
| booktabs | https://ctan.org/pkg/booktabs |
| pgfplots | https://ctan.org/pkg/pgfplots · https://tikz.dev/pgfplots |
| TikZ | https://tikz.dev/ |
| siunitx | https://ctan.org/pkg/siunitx |
| hyperref | https://ctan.org/pkg/hyperref |
| latexdiff | https://ctan.org/pkg/latexdiff |
| latexpand | https://ctan.org/pkg/latexpand |
| amsmath | https://ctan.org/pkg/amsmath |
| graphicx | https://ctan.org/pkg/graphicx |
| caption | https://ctan.org/pkg/caption |
| subcaption | https://ctan.org/pkg/subcaption |
| cleveref | https://ctan.org/pkg/cleveref |
| enumitem | https://ctan.org/pkg/enumitem |
| arxiv submit | https://info.arxiv.org/help/submit_tex.html |
| LaTeX core (usrguide) | https://www.latex-project.org/help/documentation/usrguide.pdf |
| TeX FAQ | https://texfaq.org/ |
| LaTeX2e reference | https://latexref.xyz/ |
| texlab | https://github.com/latex-lsp/texlab/wiki/Configuration |

## When to NOT use this skill

If the answer is in the suite's other knowledge-reference skills (`typography`, `multilingual`, `bibliography`), prefer reading those — they are pre-curated. Use `docs-lookup` for **package-specific or version-specific** facts that the knowledge skills don't cover, or when the user explicitly asks for the canonical source.

## Output format

Return the quote-source-interpretation block. The calling skill (or the user) decides what to do with it. Do not act on the lookup — that's the caller's job.

## Last verified
2026-05-09 — URLs verified against CTAN, TUG, latex-lsp/texlab.

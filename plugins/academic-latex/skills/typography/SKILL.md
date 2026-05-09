---
name: typography
description: Knowledge reference for academic LaTeX typography — microtype, math layout, headings, captions, line/page breaking, hyphenation, widows/orphans, fonts, and engine-specific gotchas. Use when authoring or reviewing a .tex and deciding which package/option to apply for visual quality, when a paper's typography looks "off", or when a sibling skill needs the canonical answer for a typographic choice.
when_to_use: Activate when the user mentions typography, line/page breaks, microtype, hyphenation, widows/orphans, math display, captions, font choice, or asks "how do I make this look better?". Loaded by /academic-latex:author for style decisions.
license: MIT
user-invocable: true
---

# typography — academic LaTeX style reference

A single-page reference. Each rule cites the package or canonical source.

## microtype (core typographic polish)

Always load it. Even when its features are partly disabled by the engine.

```latex
\usepackage{microtype}
```

| Engine | Features active | Source |
|---|---|---|
| pdflatex | protrusion, expansion, ligature toggling, kerning, interword spacing — all of them | https://www.tug.org/docs/latex/microtype/microtype.pdf |
| lualatex | protrusion, expansion, ligature toggling | same |
| xelatex | protrusion only (≥ v0.9997) | same |

Rule: load microtype after `hyperref` (older guidance to load before is outdated). Source: microtype PDF §10 (`Loading order`).

For thesis-grade tuning:

```latex
\usepackage[
  protrusion=true, expansion=true, factor=1100,
  stretch=10, shrink=10, final
]{microtype}
```

`final` overrides class `draft` mode (otherwise microtype turns off).

## Math display

- **Use `amsmath`.** `align`/`align*` for multi-line equations. `equation`/`equation*` for single. Never `eqnarray` — its column spacing is wrong.
- **Inline**: `\(...\)` over `$...$` (catches more errors).
- **Display**: `\[...\]` over `$$...$$` (plain TeX `$$` skips `\everydisplay`, breaking amsmath features).
- **Operators**: `\sin`, `\log`, `\max`, `\arg\max` — never roman text in math (`\text{arg max}` is wrong; use `\operatorname{arg\,max}` or load `\DeclareMathOperator{\argmax}{arg\,max}` once).
- **Spacing**: `\,` (thin), `\:` (medium), `\;` (thick), `\!` (negative). For "d" in differentials: `\mathrm{d}x`. For unit spacing: use `siunitx` (`\SI{3.5}{\meter\per\second}`).
- **Numbering**: prefer `equation` numbering; for sub-equations: `subequations` env from `amsmath`.

Source: `https://ctan.org/pkg/amsmath` and amsldoc PDF.

## Headings and sectioning

- Default classes (`article`, `report`, `book`) sectioning is fine for most journals. Don't redefine `\section` formatting unless the journal requires it — most journals provide their own class.
- Use `\paragraph{}` and `\subparagraph{}` sparingly. They are unnumbered runs-in.
- For unconventional formatting, use `titlesec` — but check the journal class first.
- `tocloft` for fine-grained ToC formatting; usually overkill.

## Captions

```latex
\usepackage{caption}                  % core caption control
\usepackage{subcaption}               % for subfigures (newer than subfig)
\captionsetup{font=small, labelfont=bf, format=plain}
```

Convention: caption **above** tables, **below** figures. Most journal classes already enforce this.

For long captions in floats, separate the short version (in ToC/listoftables) from the full caption: `\caption[short]{long full description.}`.

Source: `https://ctan.org/pkg/caption`.

## Cross-references — cleveref

`cleveref` produces "Figure 3" / "Figures 3, 4 and 5" automatically based on label-prefix conventions:

```latex
\usepackage[capitalize, noabbrev]{cleveref}
```

Load `cleveref` AFTER `hyperref`. Use `\Cref{label}` (capitalized for sentence start) and `\cref{label}` (lowercase mid-sentence). Multiple: `\Cref{a,b,c}`.

## Line and page breaking

- **Widows and orphans**: set `\widowpenalty=10000` and `\clubpenalty=10000` in the preamble for journal-grade output. (Default: 150 — too tolerant.)
- **Bad lines**: `\sloppy` and `\fussy`. Default is fussy. Use `\begin{sloppypar}...\end{sloppypar}` for one bad paragraph instead of global `\sloppy`.
- **Hyphenation hints**: `hy\-phen\-ate` to allow specific breaks; `\hyphenation{long-word an-other-word}` in preamble for global.
- **Microtype protrusion** alone fixes ~80% of overfull boxes.

## Floats placement

- Use `[t]` (top of page) and `[b]` (bottom) explicitly. `[h]` ("here") is a hint, often ignored. `[!]` overrides float-counter limits.
- Don't use `\begin{figure}[H]` (`H` from `float` package) unless absolutely necessary — it hurts page balance.
- For float-heavy documents, increase `\topfraction`, `\bottomfraction`, `\textfraction` cautiously.

## Fonts (modern engines)

```latex
% LuaLaTeX/XeLaTeX:
\usepackage{fontspec}
\setmainfont{TeX Gyre Pagella}            % free, widely available, Palatino-like
\setsansfont{TeX Gyre Heros}              % Helvetica-like
\setmonofont{TeX Gyre Cursor}             % Courier-like

% Or for Computer Modern in Unicode:
\setmainfont{Latin Modern Roman}
```

For pdflatex (T1 8-bit world):
```latex
\usepackage{lmodern}                       % Latin Modern as default
% or
\usepackage{newtxtext, newtxmath}          % Times-like, with proper math
% or
\usepackage{mathpazo}                      % Palatino + matching math
```

Stick with one consistent family per document. Source: `https://tug.org/FontCatalogue/`.

## SI units

```latex
\usepackage{siunitx}
\sisetup{detect-all}                      % match surrounding font
% Use:
\SI{3.5}{\meter\per\second\squared}
\num{1.234e-5}
\ang{30}
```

Source: `https://ctan.org/pkg/siunitx`.

## Lists

```latex
\usepackage{enumitem}
\begin{itemize}[leftmargin=*, itemsep=2pt, topsep=4pt]
  \item ...
\end{itemize}
```

Source: `https://ctan.org/pkg/enumitem`.

## hyperref hygiene

```latex
\usepackage[hidelinks, breaklinks=true, bookmarksnumbered=true, pdfusetitle]{hyperref}
```

- `hidelinks`: no colored boxes/underlines (most journal classes set this).
- `breaklinks`: long URLs break across lines.
- `pdfusetitle`: sets PDF metadata from `\title`/`\author`.

Load after most packages, before `cleveref`. See `https://ctan.org/pkg/hyperref` for the famously long option list.

## When in doubt

Defer to the journal's official class file. If it sets `\captionsetup` or redefines `\section`, do not override. The class is the authority for that publication.

For package-specific fine points not covered here, invoke `/academic-latex:docs-lookup`.

## Last verified
2026-05-09 — TUG, CTAN, microtype PDF, amsldoc.

# academic-latex

Academic LaTeX authoring, compilation, debugging, and verification for Claude Code. 14 coordinated skills + a shipped texlab LSP config. Cross-compiler (LuaLaTeX / XeLaTeX / pdfLaTeX). Documentation-grounded — when uncertain about a package option, skills delegate to `/academic-latex:docs-lookup` rather than guess.

## Install

This plugin lives in the [misc-CC-Plugins](https://github.com/SeidSmatti/misc-CC-Plugins) marketplace:

```shell
/plugin marketplace add SeidSmatti/misc-CC-Plugins
/plugin install academic-latex@misc-cc-plugins
```

For local testing without GitHub:

```shell
/plugin marketplace add /path/to/misc-CC-Plugins
/plugin install academic-latex@misc-cc-plugins
```

## Skills

| Skill | Job |
|---|---|
| `/academic-latex:compile` | Compile across pdflatex/xelatex/lualatex with auto-detect. |
| `/academic-latex:debug` | Parse `.log`, classify errors, propose fixes. |
| `/academic-latex:author` | Write/edit academic `.tex`. Applies typography defaults. |
| `/academic-latex:typography` | Knowledge reference: microtype, math, captions, widows/orphans. |
| `/academic-latex:multilingual` | babel/polyglossia + Latin / RTL / CJK / Indic. |
| `/academic-latex:bibliography` | biblatex+biber AND natbib+bibtex. |
| `/academic-latex:docs-lookup` | The "no-guessing" gate. Fetches authoritative package docs. |
| `/academic-latex:verify-visual` | Compile → render → analyze → fix loop, when verification is asked. |
| `/academic-latex:template` | Article / thesis / beamer / journal scaffolds. |
| `/academic-latex:lsp-setup` | Configure texlab LSP. |
| `/academic-latex:modernize` | Port deprecated commands (`\bf`→`\textbf`, eqnarray→align). |
| `/academic-latex:figure-helper` | TikZ + PGFPlots from a description. |
| `/academic-latex:table-helper` | booktabs tables from CSV / data. |
| `/academic-latex:arxiv-prep` | Flatten + bundle for arXiv submission. |

## texlab LSP

The plugin ships an `.lsp.json` configuring `texlab` with sensible defaults. **Install texlab separately** — `brew install texlab`, `pacman -S texlab`, `apt install texlab`, or `cargo install --git https://github.com/latex-lsp/texlab --locked`. See `/academic-latex:lsp-setup` for tuning.

## How "no guessing" works

`compile`, `debug`, `author`, `modernize`, `figure-helper`, `table-helper`, `bibliography`, `multilingual`, and `arxiv-prep` carry an explicit guard: when uncertain about a package option, they invoke `/academic-latex:docs-lookup` with the specific question. `docs-lookup` fetches the canonical CTAN/TUG/package-author source and returns a verbatim quote with citation — that's the only reference the calling skill is allowed to act on for the uncertain claim.

## License

MIT. See `LICENSE`.

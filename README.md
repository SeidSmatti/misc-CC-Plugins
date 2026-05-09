# misc-CC-Plugins

Miscellaneous Claude Code plugins by [@SeidSmatti](https://github.com/SeidSmatti). 

## Install

Add the marketplace, then install any plugin from it:

```shell
/plugin marketplace add SeidSmatti/misc-CC-Plugins
/plugin install <plugin-name>@misc-cc-plugins
```

For local testing without GitHub:

```shell
/plugin marketplace add /absolute/path/to/this/repo
/plugin install <plugin-name>@misc-cc-plugins
```

After installing, the plugin's skills appear under `/<plugin-name>:<skill>` (e.g. `/academic-latex:compile`).

## Plugins

<!-- PLUGINS-START -->
### `academic-latex` — v1.0.0
Academic LaTeX suite : compile, debug, author, verify, multilingual, bibliography, typography, LSP, modernize, TikZ, tables, arXiv prep. Cross-compiler (LuaLaTeX/XeLaTeX/pdfLaTeX). Documentation-grounded: when uncertain, skills delegate to /academic-latex:docs-lookup rather than guess.
*Keywords:* latex, tex, academic, bibtex, biblatex, polyglossia, babel, texlab, arxiv, tikz
*Install:* `/plugin install academic-latex@misc-cc-plugins`
<!-- PLUGINS-END -->

## Updating

To pull new plugins or version bumps after the marketplace is added:

```shell
/plugin marketplace update misc-cc-plugins
```

## Repository layout

```
.
├── .claude-plugin/
│   └── marketplace.json              # catalog (this is what Claude Code reads)
├── plugins/
│   └── <plugin-name>/                # one directory per plugin (flat plugin layout)
│       ├── .claude-plugin/plugin.json
│       ├── skills/<skill-name>/SKILL.md
│       └── ...
├── LICENSE                           # marketplace license (MIT)
├── .gitignore
└── README.md
```

Plugins are published into this repo by an external skill-build workflow — do not edit `plugins/` or `marketplace.json` by hand.

## License

Each plugin carries its own license (see `plugins/<name>/LICENSE`). The marketplace catalog itself is MIT — see `LICENSE`.

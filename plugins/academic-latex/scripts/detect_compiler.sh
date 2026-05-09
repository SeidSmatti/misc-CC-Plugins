#!/usr/bin/env bash
# detect_compiler.sh — pick the right LaTeX engine for a document.
# Usage: detect_compiler.sh <main.tex>
# Prints one of: pdflatex | xelatex | lualatex
# Source: latex-project.org, ctan.org/pkg/fontspec, ctan.org/pkg/polyglossia.
#
# Decision precedence (deterministic):
#   1. Magic comment "% !TEX program = ..."          -> use it verbatim
#   2. LuaLaTeX-only signals                          -> lualatex
#   3. XeLaTeX-only signals                           -> xelatex
#   4. Modern Unicode signals (engine-ambiguous)      -> lualatex (preferred)
#   5. Class-implied engines                          -> per class default
#   6. Default                                        -> pdflatex
#
# We scan the main file plus 1 level of \input{}/\include{} so a clean signal
# in a chapter file isn't missed.

set -euo pipefail

MAIN="${1:?usage: detect_compiler.sh <main.tex>}"
[ -f "$MAIN" ] || { echo "pdflatex"; exit 0; }

# Build the corpus to scan: main file + first-level \input/\include targets in same dir.
DIR="$(dirname -- "$MAIN")"
CORPUS=("$MAIN")
while read -r inc; do
  # Strip braces, .tex extension, and prepend dir if relative.
  base="${inc%.tex}"
  cand="$DIR/$base.tex"
  [ -f "$cand" ] && CORPUS+=("$cand")
done < <(grep -hE '^\s*\\(input|include)\{[^}]+\}' "$MAIN" 2>/dev/null \
            | sed -E 's/.*\\(input|include)\{([^}]+)\}.*/\2/')

scan() { grep -hE "$1" "${CORPUS[@]}" 2>/dev/null | head -1; }

# 1. Magic comment in the main file (only the first 5 lines, per convention).
MAGIC=$(head -5 "$MAIN" | grep -iE '^\s*%\s*!TEX\s+program\s*=' | head -1 \
        | sed -E 's/.*=\s*//; s/\s+$//' | tr 'A-Z' 'a-z')
case "$MAGIC" in
  lualatex)  echo "lualatex"; exit 0 ;;
  xelatex)   echo "xelatex";  exit 0 ;;
  pdflatex)  echo "pdflatex"; exit 0 ;;
esac

# 2. LuaLaTeX-only signals.
if scan '\\directlua|\\luadirect|\\usepackage\{luacode\}|\\usepackage\{luatexja\}|\\usepackage\{luatexja-fontspec\}' >/dev/null; then
  echo "lualatex"; exit 0
fi

# 3. XeLaTeX-only signals (xeCJK, ctex default, bidi).
if scan '\\usepackage\{xeCJK\}|\\usepackage\{bidi\}' >/dev/null; then
  echo "xelatex"; exit 0
fi

# `ctex` defaults to xetex unless [lua] option is present.
if scan '\\documentclass(\[[^]]*\])?\{ctexart|ctexrep|ctexbook\}|\\usepackage(\[[^]]*\])?\{ctex\}' >/dev/null; then
  if scan '\\(documentclass|usepackage)\[[^]]*lua[^]]*\]\{(ctexart|ctexrep|ctexbook|ctex)\}' >/dev/null; then
    echo "lualatex"; exit 0
  fi
  echo "xelatex"; exit 0
fi

# 4. Modern Unicode signals — fontspec/polyglossia/luabidi/setmainfont -> prefer lualatex.
if scan '\\usepackage\{fontspec\}|\\usepackage\{polyglossia\}|\\usepackage\{luabidi\}|\\setmainfont|\\setsansfont|\\setmonofont|\\newfontfamily|\\newfontface' >/dev/null; then
  echo "lualatex"; exit 0
fi

# 5. Default.
echo "pdflatex"

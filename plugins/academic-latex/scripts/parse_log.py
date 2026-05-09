#!/usr/bin/env python3
"""parse_log.py — extract the first actionable error from a LaTeX .log file.

Usage: parse_log.py <main.log>
Output: structured single-error report (path, line, class, message, context).

Sources: https://texfaq.org, https://latexref.xyz.
Designed to feed /academic-latex:debug — keep it deterministic and small.
"""
from __future__ import annotations
import re
import sys
from pathlib import Path

# Ordered patterns: first match wins. Each entry: (class, regex_for_first_line).
ERROR_CLASSES: list[tuple[str, re.Pattern[str]]] = [
    ("missing-file",    re.compile(r"^! LaTeX Error: File `([^']+)' not found")),
    ("missing-file",    re.compile(r"^! I can't find file `([^']+)'")),
    ("undefined-cs",    re.compile(r"^! Undefined control sequence")),
    ("math-mode",       re.compile(r"^! Missing \$ inserted")),
    ("runaway",         re.compile(r"^Runaway argument\?")),
    ("env-mismatch",    re.compile(r"^! LaTeX Error: \\begin\{[^}]+\} on input line \d+ ended by \\end\{[^}]+\}")),
    ("package-error",   re.compile(r"^! Package (\S+) Error:")),
    ("class-error",     re.compile(r"^! LaTeX Error:")),
    ("tex-capacity",    re.compile(r"^! TeX capacity exceeded")),
    ("emergency-stop",  re.compile(r"^! Emergency stop")),
    ("generic-error",   re.compile(r"^! ")),
]

WARN_PATTERNS = [
    ("undefined-ref",  re.compile(r"^LaTeX Warning: Reference `[^']+' on page \d+ undefined")),
    ("undefined-ref",  re.compile(r"^LaTeX Warning: Reference `[^']+' undefined")),
    ("undefined-cite", re.compile(r"^LaTeX Warning: Citation `[^']+' on page \d+ undefined")),
    ("undefined-cite", re.compile(r"^LaTeX Warning: Citation `[^']+' undefined")),
    ("overfull",       re.compile(r"^Overfull \\hbox \(([0-9.]+)pt too wide\)")),
    ("overfull-vbox",  re.compile(r"^Overfull \\vbox")),
    ("underfull",      re.compile(r"^Underfull \\hbox")),
]

# Format used when latex is run with -file-line-error: "path:NNN: message".
FILE_LINE_ERR = re.compile(r"^([^:\n]+):(\d+):\s*(.*)$")
LINE_HINT     = re.compile(r"^l\.(\d+)\s+(.*)$")


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2

    log = Path(argv[1])
    if not log.exists():
        print(f"log file not found: {log}", file=sys.stderr)
        return 2

    # latex .log is mostly ASCII but can contain stray bytes from font names etc.
    text = log.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()

    error = find_first_error(lines)
    if error is None:
        warns = collect_warnings(lines)
        if warns:
            print_report({
                "class": "warnings-only",
                "summary": "compile produced warnings but no fatal error",
                "warnings": warns[:20],
                "confidence": "high",
            })
            return 0
        print_report({"class": "clean", "summary": "no errors or warnings detected", "confidence": "high"})
        return 0

    print_report(error)
    return 0


def find_first_error(lines: list[str]) -> dict | None:
    for i, raw in enumerate(lines):
        # `-file-line-error` style: "path:NNN: message"
        m = FILE_LINE_ERR.match(raw)
        if m and not raw.startswith("("):
            path, lineno, msg = m.group(1), int(m.group(2)), m.group(3).strip()
            cls, pkg = classify(msg, lines, i)
            return {
                "class": cls,
                "package": pkg,
                "file": path,
                "line": lineno,
                "verbatim": msg,
                "context": context(lines, i),
                "fix_hint": fix_hint(cls, msg, pkg),
                "confidence": "high",
            }

        # Classic style: "! ..." with a later "l.NNN ..."
        for cls, pat in ERROR_CLASSES:
            mm = pat.match(raw)
            if mm:
                pkg = mm.group(1) if cls == "package-error" and mm.lastindex else None
                # Walk forward to find l.NNN within next ~25 lines.
                lineno = None
                for j in range(i + 1, min(i + 25, len(lines))):
                    lh = LINE_HINT.match(lines[j])
                    if lh:
                        lineno = int(lh.group(1))
                        break
                return {
                    "class": cls,
                    "package": pkg,
                    "file": None,
                    "line": lineno,
                    "verbatim": raw,
                    "context": context(lines, i),
                    "fix_hint": fix_hint(cls, raw, pkg),
                    "confidence": "high" if lineno is not None else "medium",
                }
    return None


def classify(msg: str, lines: list[str], i: int) -> tuple[str, str | None]:
    for cls, pat in ERROR_CLASSES:
        if pat.search(msg) or pat.search(lines[i]):
            pkg = None
            if cls == "package-error":
                m = re.search(r"Package (\S+) Error:", msg + " " + lines[i])
                if m:
                    pkg = m.group(1)
            return cls, pkg
    return "generic-error", None


def context(lines: list[str], i: int, before: int = 1, after: int = 4) -> list[str]:
    lo = max(0, i - before)
    hi = min(len(lines), i + after + 1)
    return lines[lo:hi]


def collect_warnings(lines: list[str]) -> list[dict]:
    out: list[dict] = []
    for raw in lines:
        for cls, pat in WARN_PATTERNS:
            if pat.match(raw):
                out.append({"class": cls, "verbatim": raw.strip()})
                break
    return out


def fix_hint(cls: str, msg: str, pkg: str | None) -> str:
    if cls == "missing-file":
        m = re.search(r"`([^']+)'", msg)
        f = m.group(1) if m else "<file>"
        if f.endswith(".sty"):
            return f"Install package: `tlmgr install {Path(f).stem}` (TeX Live) or `mpm --install={Path(f).stem}` (MiKTeX)."
        return f"File `{f}` not found. Check path; use forward slashes; confirm working directory."
    if cls == "undefined-cs":
        return "Likely missing \\usepackage{...} for the command, OR wrong engine (fontspec needs xelatex/lualatex). Delegate to /academic-latex:docs-lookup if the package owner is unclear."
    if cls == "math-mode":
        return "Math character used in text mode, OR blank line inside math. Wrap in $...$, or escape _ as \\_, or remove the blank line."
    if cls == "runaway":
        return "Unmatched brace { or }. The cited line is where TeX gave up; scan upward for the unbalanced brace."
    if cls == "env-mismatch":
        return "\\begin{X}...\\end{Y} mismatch. Find the unmatched \\end and rename to match its \\begin."
    if cls == "package-error" and pkg:
        return f"Package `{pkg}` raised an error. Run `texdoc {pkg}` for documentation, or delegate to /academic-latex:docs-lookup with the verbatim error string."
    if cls == "class-error":
        return "Class-level error. Read the message; if unclear, delegate to /academic-latex:docs-lookup."
    if cls == "tex-capacity":
        return "Recursive macro or pathological input — often a missing } that causes TeX to read forever. Find the unmatched brace."
    if cls == "emergency-stop":
        return "An earlier error caused TeX to halt. Look upward in the log for the first ! line."
    return "See /academic-latex:debug for triage."


def print_report(d: dict) -> None:
    # Tab-separated, easy to read for both humans and parsers.
    print(f"class={d.get('class')}")
    if d.get("file"):
        print(f"file={d['file']}")
    if d.get("line") is not None:
        print(f"line={d['line']}")
    if d.get("package"):
        print(f"package={d['package']}")
    if d.get("verbatim"):
        print(f"verbatim={d['verbatim']}")
    if d.get("fix_hint"):
        print(f"fix_hint={d['fix_hint']}")
    if d.get("confidence"):
        print(f"confidence={d['confidence']}")
    if d.get("context"):
        print("context:")
        for c in d["context"]:
            print(f"  {c}")
    if d.get("warnings"):
        print("warnings:")
        for w in d["warnings"]:
            print(f"  [{w['class']}] {w['verbatim']}")
    if d.get("summary"):
        print(f"summary={d['summary']}")


if __name__ == "__main__":
    sys.exit(main(sys.argv))

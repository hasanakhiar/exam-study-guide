#!/usr/bin/env python3
"""Pre-flight validator for modular LaTeX study guide files.

Scans .tex files outside lstlisting environments for unescaped LaTeX special
characters (_, %, &, #) inside \\code{...} spans so compilation succeeds cleanly.
"""

import glob
import os
import re
import sys


def scan_path(target: str) -> int:
    paths = (
        sorted(glob.glob(os.path.join(target, "*.tex")))
        if os.path.isdir(target)
        else [target]
    )
    issues = 0
    for path in paths:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        clean = re.sub(
            r"\\begin\{lstlisting\}.*?\\end\{lstlisting\}",
            "",
            text,
            flags=re.DOTALL,
        )
        for match in re.finditer(r"\\code\{([^}]*)\}", clean):
            span = match.group(1)
            bad = re.findall(r"(?<!\\)[_%&#]", span)
            if bad:
                print(f"[UNESCAPED] {path}: \\code{{{span}}} -> {bad}")
                issues += 1
    if issues == 0:
        print(f"OK: Scanned {len(paths)} .tex file(s), 0 unescaped \\code{{}} specials.")
    return 1 if issues else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: check_latex_specials.py <parts-dir-or-tex-file>")
        sys.exit(2)
    sys.exit(scan_path(sys.argv[1]))

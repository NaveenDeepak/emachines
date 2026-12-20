"""
Notebook rule check for the nbdev docs build.

`nbdev-docs` executes every code cell that contains an import (anywhere in the cell), besides the exported
cells. A cell that mixes imports with other code therefore runs during the docs build, often without the
example cells it depends on, and breaks the deploy. Rule: a cell with an import holds only imports
(an optional `try: import x / except ImportError: x = None` fallback is allowed). Exported cells and cells
marked `#| eval: false` are exempt, since the docs build runs or skips them as a whole anyway.

Usage: python .github/scripts/check_notebooks.py [paths ...]   (default: nbs)
"""
import ast
import json
import sys
from pathlib import Path

EXEMPT = ("export", "exports", "exporti", "exec_doc")


def _directives(src: str) -> dict:
    out = {}
    for line in src.splitlines():
        s = line.strip()
        if not s.startswith("#|"):
            if s and not s.startswith("#"):
                break
            continue
        key, _, val = s[2:].strip().partition(":")
        out[key.strip()] = val.strip()
        for word in s[2:].split():
            out.setdefault(word.strip(), "")
    return out


def _import_only(stmt: ast.stmt) -> bool:
    if isinstance(stmt, (ast.Import, ast.ImportFrom)):
        return True
    if isinstance(stmt, ast.Try):           # try: import x  except ImportError: x = None
        body_ok = all(isinstance(s, (ast.Import, ast.ImportFrom)) for s in stmt.body)
        handlers_ok = all(isinstance(s, (ast.Import, ast.ImportFrom, ast.Assign, ast.Pass))
                          for h in stmt.handlers for s in h.body)
        return body_ok and handlers_ok and not stmt.orelse and not stmt.finalbody
    return False


def check_cell(src: str) -> bool:
    "True if the cell follows the rule."
    d = _directives(src)
    if d.keys() & set(EXEMPT) or d.get("eval", "").lower() == "false":
        return True
    code = "\n".join(l for l in src.splitlines() if not l.lstrip().startswith(("%", "!")))
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return True
    if not any(isinstance(n, (ast.Import, ast.ImportFrom)) for n in ast.walk(tree)):
        return True
    return all(_import_only(s) for s in tree.body)


def main(paths) -> int:
    bad = 0
    files = []
    for p in map(Path, paths or ["nbs"]):
        files += sorted(p.rglob("*.ipynb")) if p.is_dir() else [p]
    for f in files:
        if ".ipynb_checkpoints" in f.parts:
            continue
        for i, c in enumerate(json.loads(f.read_text(encoding="utf-8"))["cells"]):
            if c["cell_type"] != "code":
                continue
            src = "".join(c["source"])
            if not check_cell(src):
                bad += 1
                first = next((l for l in src.splitlines() if l.strip() and not l.startswith("#|")), "")
                print(f"{f}: cell {i}: imports mixed with other code -> put the imports in their own cell\n    {first[:100]}")
    print(f"{len(files)} notebooks checked, {bad} cell(s) break the import rule")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""
Run the notebook step of `nbdev-docs` on every notebook, without Quarto: each notebook goes through nbdev's
`FilterDefaults` processors, which execute the exported cells, the cells with imports and every `show_doc`.
This is the step that broke the docs deploy when a `show_doc` needed a name defined further down the notebook,
or a cell with an import used a name from an example cell. Run it on Python 3.10, as the deploy does.

Usage: python .github/scripts/check_docs_build.py [paths ...]   (default: nbs)
"""
import os
import sys
from pathlib import Path

from fastcore.nbio import read_nb
from nbdev.processors import FilterDefaults


def main(paths) -> int:
    os.environ["IN_TEST"] = "1"
    files = []
    for p in map(Path, paths or ["nbs"]):
        files += sorted(p.rglob("*.ipynb")) if p.is_dir() else [p]
    files = [f for f in files if ".ipynb_checkpoints" not in f.parts and not f.name.startswith("_")]
    fails = 0
    cwd = os.getcwd()
    for f in files:
        os.chdir(f.parent)                       # nbdev-docs runs each notebook from its own folder
        try:
            FilterDefaults()(read_nb(f.name))
            print("ok  ", f)
        except Exception as e:                   # noqa: BLE001 - report every notebook
            fails += 1
            print("FAIL", f, str(e).splitlines()[0][:200])
            c = e.__cause__
            while c is not None:
                print("     cause:", repr(c)[:300])
                c = c.__cause__
        finally:
            os.chdir(cwd)
    print(f"{len(files)} notebooks, {fails} failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

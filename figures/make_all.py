"""本書の追加図（figs/c109_*.pdf）18点をすべて作り直す。

使い方:  python figures/make_all.py
出力先:  figures/out/（PDF）、figures/out/png/（PNG, 400 dpi）
"""
import runpy, sys
from pathlib import Path
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
for f in sorted(here.glob("f0*.py")):
    print("running", f.name)
    runpy.run_path(str(f), run_name="__main__")
print("done ->", here / "out")

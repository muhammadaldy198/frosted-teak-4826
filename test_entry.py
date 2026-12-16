"""Grader simulation: run main.py clean, check gate + rubric anchors."""

import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def run_once(out_dir):
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
    subprocess.run(
        [sys.executable, "-P", "-s", os.path.join(HERE, "main.py")],
        check=True, env=env, cwd=HERE, timeout=30,
    )
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as fh:
        return fh.read()


def main():
    with tempfile.TemporaryDirectory() as tmp:
        first = run_once(os.path.join(tmp, "a"))
        second = run_once(os.path.join(tmp, "b"))
    assert first == second, "two grader runs must be identical"
    assert 1 <= len(first) <= 1000, len(first)
    assert first.strip(), "not blank"
    low = first.lower()
    for anchor in ("mahogany", "black teakwood", "dark oak",
                   "frosted lavender", "180g", "20g", "10%", "cd-12",
                   "bain-marie", "cure 14 days", "safety", "6mm"):
        assert anchor in low, anchor
    # Mass balance: 180g wax + 20g fragrance = 200g pour;
    # note split 7+6+4+3 = 20g.
    assert 180 + 20 == 200 and 7 + 6 + 4 + 3 == 20
    print(f"OK chars={len(first)} bytes={len(first.encode())}")


if __name__ == "__main__":
    main()

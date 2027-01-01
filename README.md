# foundations
Exploring mathematical foundations of quantum information

Research map: https://quantumresearch.center/foundations/

## Layout

The repository is arranged like [quantumexperiments](https://github.com/Quantum-Research-Center/quantumexperiments).

| Path | Contents |
| --- | --- |
| `index.html` | The map. Its data line is written by `build_problems.py`; the rest is edited by hand. |
| `claims.json` | The sources, and one claim or question per node: its branch, status, limits and sources |
| `results.json` | The problem statement and known results of each node |
| `directions.json` | Research directions for each node |
| `questions.md` | The probing questions that the nodes come from |
| `problems/<branch>/<node-id>.html` | One page per node, written by `build_problems.py` |
| `branches/` | Pages of work in progress, in one folder per git branch; `build_branches.py` writes the list |
| `assets/` | Logo, icon and font |

After editing a JSON file, run `python3 build_problems.py`. It rebuilds `problems/` from scratch, so do not edit the pages there.

## Questions to explore
* Characterize inner product, norm, and distance
* Which definitions give consistent formulation of quantum mechanics?

## Maths

Formulas and variables in the JSON files are TeX between `\\(` and `\\)` (the backslash is doubled in JSON), and MathJax sets them on every page. The build stops at maths outside TeX.

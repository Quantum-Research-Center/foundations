# foundations
Exploring mathematical foundations of quantum information

Research map: https://quantumresearch.center/foundations/

## Layout

The repository is arranged like [quantumexperiments](https://github.com/Quantum-Research-Center/quantumexperiments).

| Path | Contents |
| --- | --- |
| `index.html` | The map. `build_problems.py` writes its data line and `build_branches.py` writes the active branch links. |
| `claims.json` | The sources, and one claim or question per node: its branch, status, limits and sources |
| `results.json` | The problem statement and known results of each node |
| `directions.json` | Research directions for each node |
| `questions.md` | The probing questions that the nodes come from |
| `problems/<branch>/<node-id>.html` | One page per node, written by `build_problems.py` |
| `branches/` | The branch directory and local study previews, written by `build_branches.py` |
| `assets/` | Logo, icon and font |

The Pages workflow runs `python3 brand_pages.py _site` after collecting the branch studies and redirects. It adds the Quantum Research Center logo and browser icon wherever missing, and the shared site bar on non-redirect pages.

Live Server serves the map and study previews from the repository root on port 5501. Run `python3 build_branches.py` on `main` to refresh them. For each fetched study, it uses the landing page in the study's local worktree if available, otherwise the copy from `origin`. Run `git fetch --prune origin` first to update the branch list. Deployment includes the complete study folder.

After editing a JSON file, run `python3 build_problems.py`. It rebuilds `problems/` from scratch, so do not edit the pages there.

## Questions to explore
* Characterize inner product, norm, and distance
* Which definitions give consistent formulation of quantum mechanics?

## Maths

Formulas and variables in the JSON files are TeX between `\\(` and `\\)` (the backslash is doubled in JSON), and MathJax sets them on every page. The build stops at maths outside TeX.

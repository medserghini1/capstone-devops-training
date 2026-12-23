# Week 3 - CI with GitHub Actions

## Result
- Green CI run: <paste run link>
- Workflow files: `.github/workflows/ci.yml` and `.github/workflows/lint.yml`
- Required checks on main: `lint / ruff`, `test (3.11)`, `test (3.12)`

## Exercise 1 - Failing test
I changed the expected value in the health test, opened PR #5 and the `test` check turned red (see `run-red.png`). The merge was blocked by the required check. I reverted the break commit with `git revert`.
A second, real failure came from `ruff check .` (4 lint errors in the starter code). It was fixed in the commit `style: fix ruff lint errors` and the run turned green.

## Exercise 2 - Matrix
The `test` job runs on Python 3.11 and 3.12 (see `matrix-checks.png`). Artifact names include the Python version to stay unique. I updated the required checks to the two new job names.

## Exercise 3 - Cache
| Run | Duration |
|-----|----------|
| No cache | <X s> |
| Cache filling | <X s> |
| Cache hit | <X s> |

Conclusion: <one sentence on the gain, for example the pip install step>.

## Exercise 4 - Reusable workflow
`lint.yml` uses `workflow_call` with a `python-version` input. `ci.yml` calls it with `uses: ./.github/workflows/lint.yml` (see `lint-checks.png`).

## Exercise 5 - AI diagnosis
| Question | Evaluation |
|----------|------------|
| Was the cause correct? | <...> |
| Was the proposed fix correct? | <...> |
| Anything invented, unsafe or wrong? | <...> |
| What I changed before applying it | <...> |

## Reproduce
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt -r requirements-dev.txt
ruff check .
pytest -q
```
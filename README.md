# L04 — Git and regression testing

**Student:** Mohamed Nour Baina

[Open the completed Colab notebook](https://colab.research.google.com/drive/1oViK_p6xz-5JE_rQArU6aizwY4ZTocaC) · [See the results report](https://github.com/bainachatgpt-tech/L04-Submission/blob/homework/l04/reports/results.md)

This lab documents bugs, checks the original behavior with regression tests, applies fixes, and records the results. Each fix is committed on its own branch. The starter files are on `main`.

## Exercises and results

| Branch | What changed | Verification |
| --- | --- | --- |
| [fix/exercise1](https://github.com/bainachatgpt-tech/L04-Submission/tree/fix/exercise1) | Corrected even-number detection, rectangle area, and doubling. | 3 regressions failed before the fixes and passed afterward. |
| [fix/exercise2](https://github.com/bainachatgpt-tech/L04-Submission/tree/fix/exercise2) | Included the grade and password-length boundaries and corrected the upper clamp limit. | 3 regressions failed before the fixes and passed afterward. |
| [fix/exercise3](https://github.com/bainachatgpt-tech/L04-Submission/tree/fix/exercise3) | Handled an empty list, whitespace-only text, and a zero total. | 3 regressions failed before the fixes and passed afterward. |
| [fix/exercise4](https://github.com/bainachatgpt-tech/L04-Submission/tree/fix/exercise4) | Moved the admin credential to configuration and parameterized the SQLite username lookup. | 2 tests passed against the fixed implementation. |
| [homework/l04](https://github.com/bainachatgpt-tech/L04-Submission/tree/homework/l04) | Added five functions covering arithmetic, boundaries, text, lists, and sequence traversal. | 5 homework tests passed. |

**Colab result:** 16 tests passed. The notebook combines and tests the completed files in a temporary workspace. It uses its own regression checks and saves the branch verification output alongside the code.

## Where to find the work

- Each exercise branch includes the corrected `exerciseN.py`, a report in `reports/`, and a matching test file in `tests/`.
- The [homework branch](https://github.com/bainachatgpt-tech/L04-Submission/tree/homework/l04) includes [homework_l04.py](https://github.com/bainachatgpt-tech/L04-Submission/blob/homework/l04/homework_l04.py), its tests, and the results report.
- The [bug-finder](https://github.com/bainachatgpt-tech/L04-Submission/blob/homework/l04/skills/bug-finder/SKILL.md), [test-writer](https://github.com/bainachatgpt-tech/L04-Submission/blob/homework/l04/skills/test-writer/SKILL.md), and [bug-fixer](https://github.com/bainachatgpt-tech/L04-Submission/blob/homework/l04/skills/bug-fixer/SKILL.md) skill files are included on the submitted branches.

## Run one exercise locally

Clone the private repository using your authorized GitHub account, then check out an exercise branch. For example:

```bash
git clone https://github.com/bainachatgpt-tech/L04-Submission.git
cd L04-Submission
git switch fix/exercise1
python -m pip install pytest
python -m pytest -q tests/test_exercise1.py
```

The full run and its saved output are available in [Colab](https://colab.research.google.com/drive/1oViK_p6xz-5JE_rQArU6aizwY4ZTocaC). The final Colab cell uses `L04_GH_TOKEN` from Colab Secrets to verify the private GitHub branches.

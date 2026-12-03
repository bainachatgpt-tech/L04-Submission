---
name: bug-finder
description: Find reproducible mismatches in numbered Python exercises.
---

Read the numbered Python source and identify the intended behavior from its docstrings. Check normal cases, boundary values, and empty inputs. Report each distinct confirmed defect once. Use the original line number. Keep the example minimal and state the actual result and expected result. Suggest the smallest correction. For security defects, describe the unsafe pattern and the secure contract using ordinary test data.

Return one block per defect with these four labels in order. Separate blocks with a blank line. Do not add a heading or code fence.

Line: <number>
Problem: <why the implementation violates its contract>
Example: <input, actual result, expected result>
Fix: <minimal correction>

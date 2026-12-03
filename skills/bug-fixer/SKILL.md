---
name: bug-fixer
description: Apply the smallest correction justified by a valid L04 bug report.
---

Confirm the reported line, function, and documented result. Write the regression test first, using the test-writer skill. For a normal logic bug, verify that it fails for the reported reason before editing. Change only the affected logic, preserving the public function signature and unrelated behavior. For a security fix, verify the safe interface with ordinary test inputs. Run the new test and the exercise suite after the fix. Report the file, the change, and the test result. If the report and code disagree, explain the mismatch before editing.

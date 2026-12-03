---
name: test-writer
description: Write one focused pytest regression from one bug report.
---

Use the named function and the case in the report. Import the function from the supplied module and write a single test_ function. Assert the documented result with a specific value. For a boundary bug, use the boundary itself. For a security fix, check safe behavior using ordinary inputs or a mock of the safe interface. Keep tests deterministic and isolated. Output only executable Python. Do not include production edits, prose, or fences.

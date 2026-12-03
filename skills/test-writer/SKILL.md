---
name: test-writer
description: Turn one L04 report into a regression test
---

Use the report and target file. Output one standalone pytest test using the named function and a concrete expected value. Check that the input separates the broken behavior from the documented behavior. For security fixes, verify the safe contract with test-only values. Output Python code only.

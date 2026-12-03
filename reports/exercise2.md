Line: 3
Problem: Grade 5 was excluded.
Example: is_passing(5,) should return True.
Fix: grade >= 5

Line: 8
Problem: An eight-character password was excluded.
Example: is_valid_password('abcdefg1',) should return True.
Fix: len(password) >= 8

Line: 13
Problem: The upper bound was ignored.
Example: clamp(15, 2, 10) should return 10.
Fix: min(x, high)

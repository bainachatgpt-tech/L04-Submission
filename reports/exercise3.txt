Line: 3
Problem: Empty input raised ZeroDivisionError.
Example: average([],) should return 0.
Fix: sum(numbers) / len(numbers) if numbers else 0

Line: 8
Problem: Empty input raised IndexError.
Example: first_word('   ',) should return ''.
Fix: words = text.split()
    return words[0] if words else ""

Line: 13
Problem: Zero total raised ZeroDivisionError.
Example: percent(3, 0) should return 0.
Fix: part / total * 100 if total else 0

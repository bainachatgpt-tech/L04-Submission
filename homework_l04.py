def square(n):
    return n ** 2

def is_teen(age):
    return 13 <= age <= 19

def initials(name):
    return "".join(part[0].upper() for part in name.split())

def median(values):
    ordered = sorted(values)
    size = len(ordered)
    if not size:
        return None
    mid = size // 2
    return ordered[mid] if size % 2 else (ordered[mid - 1] + ordered[mid]) / 2

def longest_increasing_run(values):
    best = current = 0
    for index, value in enumerate(values):
        current = current + 1 if index and value > values[index - 1] else 1
        best = max(best, current)
    return best

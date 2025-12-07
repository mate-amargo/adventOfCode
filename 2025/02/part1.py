def has_twice_repeated_digits(x: int) -> bool:
    s = str(x)
    len_s = len(s)
    if len_s % 2 != 0:
        return False
    return s[:len_s//2] == s[len_s//2:]

with open("input", "r") as f:
    ranges = [tuple(map(int, r.split('-'))) for r in f.read().strip().split(',')]

invalid = 0
for start, end in ranges:
    for x in range(start, end+1):
        if has_twice_repeated_digits(x):
            invalid += x

print(f"The sum of all invalid IDs is {invalid}")

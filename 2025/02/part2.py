def has_n_repeated_digits(x: int) -> bool:
    s = str(x)
    len_s = len(s)
    for d in range(1, len_s):
        if len(set(s[n:n+d] for n in range(0,len_s,d))) == 1:
            return True
    return False

with open("input", "r") as f:
    ranges = [tuple(map(int, r.split('-'))) for r in f.read().strip().split(',')]

invalid = 0
for start, end in ranges:
    for x in range(start, end+1):
        if has_n_repeated_digits(x):
            invalid += x

print(f"The sum of all invalid IDs is {invalid}")

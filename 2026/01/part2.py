from collections import Counter
from functools import reduce

file = "input"
nums = Counter()
with open(file, "r") as f:
    for line in f:
        nums[int(line)] += 1

print(reduce(lambda a, n: a * n[0], nums.most_common()[:-4:-1], 1))

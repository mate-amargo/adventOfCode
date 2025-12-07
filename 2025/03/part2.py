DIGITS = 12

with open("example", "r") as f:
    banks = [ line.strip() for line in f ]

def max_joltage(bank: str) -> int:
    bank_len = len(bank)
    for i in range(bank_len - DIGITS):
        k = int(i)
        max_d = bank[k]

        for j in bank[k:DIGITS+k]:
            j = int(j)
            if bank[j] < max_d:
                break
            max_d = bank[j]
        print(bank[k:DIGITS+k], max_d)

    return 0

joltage = 0
for bank in banks:
    joltage += max_joltage(bank)

print(f"The total output joltage is {joltage}")

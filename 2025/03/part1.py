with open("input", "r") as f:
    banks = [ line.strip() for line in f ]

def max_joltage(bank: str) -> int:
    first = '0'
    second = '0'
    bank_len = len(bank)
    for index, bat in enumerate(bank[:bank_len-1]):
        if bat > first:
            first = bat
            first_index = index
    for bat in bank[first_index+1:bank_len]:
        if bat > second:
            second = bat
    return int(first + second)

joltage = 0
for bank in banks:
    joltage += max_joltage(bank)

print(f"The total output joltage is {joltage}")

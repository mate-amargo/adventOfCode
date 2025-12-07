with open("input", "r") as f:
    rotations = f.read().splitlines()

position = 50
password = 0
for rotation in rotations:
    if rotation[0] == "L":
        position = (position - int(rotation[1:])) % 100
    else: # R
        position = (position + int(rotation[1:])) % 100
    if position == 0:
        password += 1

print(f"The password is {password}")

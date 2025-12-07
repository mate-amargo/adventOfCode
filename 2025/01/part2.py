with open("input", "r") as f:
    rotations = f.read().splitlines()

position = 50
password = 0
for rotation in rotations:
    rot = int(rotation[1:])
    if rotation[0] == "L":
        password += abs((position - rot) // 100)
        position = (position - rot) % 100
    else: # R
        password += ((position + rot) // 100)
        position = (position + rot) % 100

print(f"The password is {password}")

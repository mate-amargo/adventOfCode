def solve(input_map: list[str]) -> int:
    trees = {
        (row, col)
        for row, line in enumerate(input_map)
        for col, c in enumerate(line)
        if c == "#"
    }
    return sum(
        (
            1
            for size in range(1, len(input_map))
            for row, col in trees
            if (row + size, col + size) in trees
            and (row + size, col) in trees
            and (row, col + size) in trees
        ),
    )


if __name__ == "__main__":
    with open("input", "r") as f:
        contents = [l.strip() for l in f]
    print(solve(contents))

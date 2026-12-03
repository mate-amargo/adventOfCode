def trees_form_square(
    trees: set[tuple[int, int]], row: int, col: int, size: int
) -> int:
    squares = 0
    for s in range(size):
        if (
            (row + s, col + size - s) in trees
            and (row + size, col + size - 2*s) in trees
            and (row + size - s, col - s) in trees
        ):
            squares += 1
    return squares


def solve(input_map: list[str]) -> int:
    trees = {
        (row, col)
        for row, line in enumerate(input_map)
        for col, c in enumerate(line)
        if c == "#"
    }
    return sum(
        (
            trees_form_square(trees, row, col, size)
            for size in range(1, len(input_map))
            for row, col in trees
        ),
    )


if __name__ == "__main__":
    with open("input", "r") as f:
        contents = [l.strip() for l in f]
    print(solve(contents))

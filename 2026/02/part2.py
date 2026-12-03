from collections import Counter

DISTANCE = {
    "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
    "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
    "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
    "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
    "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
    "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
}


def solve(program: str) -> int:
    counts: Counter = Counter(program)
    distance: int = 0
    current: str = "r"
    sorted_counts = sorted(counts.items(), key=lambda k: "rvbgyo".index(k[0]))
    for c, count in sorted_counts:
        distance += DISTANCE[current][c] + (count - 1) * 6
        current = c
    return distance


if __name__ == "__main__":
    with open("input", "r") as f:
        program = f.read().strip()
    print(solve(program))
